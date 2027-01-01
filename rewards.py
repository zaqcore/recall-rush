"""Points, ranks, streaks and the weekly leaderboard.

How it fits together:
- Finishing a quiz writes one row in point_events: how many points, and on which day. Everything
  else (your total, your rank, your streak, the leaderboard) is worked out from those rows, so
  the numbers can never disagree with each other.
- Ranks come from your all-time points and never go down. There are 8 ranks with 3 steps each
  (the last has one), so the next step is always close.
- A streak is days in a row with a finished quiz, with one free rest day each week (Monday to
  Sunday), so a day off doesn't throw it away.
- The leaderboard counts this week's points and starts again on Monday. Nobody is on it unless
  they switch it on (the UK Children's Code asks for private by default), and it takes 3 quizzes
  on 2 different days to appear, so throwaway accounts can't fill it.
- Points stop at DAILY_CAP a day. The cap is applied again when totals are added up, so earning
  as several guests and signing in afterwards doesn't get round it.

Days are UK days, so "today" is right in summer too, even though the server's clock is UTC.
"""
import os
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from flask import Blueprint, abort, current_app, redirect, render_template, request, session

import usernames
from database import close_pool, get_db

bp = Blueprint("rewards", __name__)

POINTS_EACH = {"easy": 5, "medium": 10, "hard": 15}   # for each right answer
PERFECT_BONUS = 20
STREAK_BONUS = 5          # first quiz of the day: 5 points for each day of the streak...
STREAK_BONUS_DAYS = 5     # ...up to 25
DAILY_CAP = 500

BOARD_QUIZZES = 3         # to appear on the leaderboard: this many quizzes...
BOARD_DAYS = 2            # ...on this many different days
BOARD_TOP = 10            # places shown; further down you see only yourself and your neighbours
EMPTY_ACCOUNT_DAYS = 30   # unused accounts with nothing in them are deleted after this long

# The ranks, lowest first: a short id (for its colours), its name, and the points in each step
TIERS = [
    ("spark", "Spark", 50),
    ("flicker", "Flicker", 100),
    ("flash", "Flash", 150),
    ("bolt", "Bolt", 250),
    ("surge", "Surge", 400),
    ("storm", "Storm", 600),
    ("thunder", "Thunder", 850),
    ("unforgettable", "Unforgettable", 0),   # the top: elephants never forget
]


def _ladder():
    steps, start = [], 0
    for number, (key, name, size) in enumerate(TIERS):
        for part in ((1, 2, 3) if size else (0,)):
            steps.append({"index": len(steps), "tier": number, "key": key, "part": part, "start": start,
                          "name": f"{name} {'I' * part}".strip()})
            start += size
    return steps


LADDER = _ladder()   # 22 steps, from Spark I at 0 points


def rank_for(points):
    """The rank for this many points, and how far along the next one is."""
    here = [step for step in LADDER if step["start"] <= points][-1]
    if here is LADDER[-1]:
        return {**here, "points": points, "next": None, "to_go": 0, "percent": 100}
    after = LADDER[here["index"] + 1]
    return {**here, "points": points, "next": after["name"], "to_go": after["start"] - points,
            "percent": (points - here["start"]) * 100 // (after["start"] - here["start"])}


# ---------------------------------------------------------------- days

try:
    UK = ZoneInfo("Europe/London")
except Exception:      # no time zone list on this computer: use its own clock
    UK = None


def today():
    return datetime.now(UK).date()


def monday(day):
    return day - timedelta(days=day.weekday())


def streak_for(days, now_day):
    """Work out the streak from the days with a finished quiz (a set of dates), oldest first.

    A missed day is forgiven if that week's rest day hasn't been used; otherwise the streak
    starts again. Today never counts as missed: it isn't over yet."""
    count, best, rests, used, before = 0, 0, [], set(), None

    def forgiven(day_after, until):
        """Try to cover every missed day from day_after up to (not including) until."""
        missed = [day_after + timedelta(days=i) for i in range((until - day_after).days)]
        weeks = [monday(d) for d in missed]
        if len(set(weeks)) < len(weeks) or used & set(weeks):
            return False
        used.update(weeks)
        rests.extend(missed)
        return True

    for day in sorted(d for d in days if d <= now_day):
        if before and forgiven(before + timedelta(days=1), day):
            count += 1
        else:
            count, rests = 1, []
        best, before = max(best, count), day
    if before and before < now_day and not forgiven(before + timedelta(days=1), now_day):
        count, rests = 0, []
    return {"count": count, "best": best, "rests": rests, "done_today": now_day in days,
            "rest_used": monday(now_day) in used}


# ---------------------------------------------------------------- your points

# Each person's points per day, never more than the daily cap
DAILY = ("SELECT user_id, day, CASE WHEN SUM(points) > {cap} THEN {cap} ELSE SUM(points) END AS points "
         "FROM point_events {{where}} GROUP BY user_id, day").format(cap=DAILY_CAP)


def points_by_day(db, user):
    rows = db.execute(DAILY.format(where="WHERE user_id = ?"), (user,)).fetchall()
    return {date.fromisoformat(r["day"]): int(r["points"]) for r in rows}


def summary(db, user):
    """Everything the pages show about one person's points."""
    by_day = points_by_day(db, user)
    now_day = today()
    start = monday(now_day)
    total = sum(by_day.values())
    streak = streak_for(set(by_day), now_day)
    week = []
    for i in range(7):
        day = start + timedelta(days=i)
        state = ("done" if day in by_day else "rest" if day in streak["rests"]
                 else "today" if day == now_day else "later" if day > now_day else "missed")
        week.append({"letter": "MTWTFSS"[i], "name": f"{day:%A}", "state": state, "today": day == now_day})
    this_week = sum(p for d, p in by_day.items() if d >= start)
    last_week = sum(p for d, p in by_day.items() if start - timedelta(days=7) <= d < start)
    if session.get("points") != total:
        session["points"] = total     # for the profile menu, so it doesn't need the database on every page
    return {"total": total, "rank": rank_for(total), "streak": streak, "best_streak": streak["best"],
            "week": week, "this_week": this_week, "last_week": last_week, "today": by_day.get(now_day, 0)}


def base_points(score, total, difficulty):
    right = score * POINTS_EACH.get(difficulty, POINTS_EACH["medium"])
    return right, (PERFECT_BONUS if total and score == total else 0)


def award(db, user, attempt_id, score, total, difficulty, answered):
    """Give the points for a finished quiz. Returns what the score page shows, or None if nothing
    was answered. Saved together with the attempt (the caller commits), so neither can be lost."""
    if not answered:
        return None
    before = points_by_day(db, user)
    now_day = today()
    first_today = now_day not in before
    streak = streak_for(set(before) | {now_day}, now_day)
    right, perfect = base_points(score, total, difficulty)
    bonus = STREAK_BONUS * min(streak["count"], STREAK_BONUS_DAYS) if first_today else 0
    earned = right + perfect + bonus
    given = max(0, min(earned, DAILY_CAP - before.get(now_day, 0)))
    db.execute("INSERT INTO point_events (user_id, attempt_id, points, day, at) VALUES (?, ?, ?, ?, ?)",
               (user, attempt_id, given, now_day.isoformat(), datetime.now().isoformat()))
    old_total = sum(before.values())
    old, new = rank_for(old_total), rank_for(old_total + given)
    session["points"] = old_total + given
    return {"given": given, "right": right, "perfect": perfect, "bonus": bonus, "capped": given < earned,
            "rank": new, "ranked_up": new["index"] > old["index"], "new_tier": new["tier"] > old["tier"],
            "streak": streak, "first_today": first_today}


def start_up():
    """Runs once when the app starts. If the database can't be reached just then, the site still
    opens, and this happens at the next start instead."""
    try:
        _start_up()
    except Exception as err:
        print(f"Start-up jobs skipped: {type(err).__name__}: {err}", flush=True)
    close_pool()      # leave no connection open from starting up (see _forget_pool in database.py)


def _start_up():
    """Gives points for quizzes taken before points existed
    (safe to repeat: each quiz can only have one row), then tidies away unused accounts."""
    db = get_db()
    old = db.execute("SELECT id, user_id, score, total, difficulty, taken_at FROM quiz_attempts "
                     "WHERE user_id IS NOT NULL AND exam_id IS NULL "      # exam practice gives no points
                     "AND id NOT IN (SELECT attempt_id FROM point_events)").fetchall()
    for a in old:
        db.execute("INSERT INTO point_events (user_id, attempt_id, points, day, at) VALUES (?, ?, ?, ?, ?) "
                   "ON CONFLICT (attempt_id) DO NOTHING",
                   (a["user_id"], a["id"], min(DAILY_CAP, sum(base_points(a["score"], a["total"], a["difficulty"]))),
                    a["taken_at"][:10], a["taken_at"]))
    remove_empty_accounts(db)
    db.commit()
    db.close()


def remove_empty_accounts(db):
    """Delete accounts with nothing in them that nobody has used for EMPTY_ACCOUNT_DAYS."""
    since = (datetime.now() - timedelta(days=EMPTY_ACCOUNT_DAYS)).isoformat()
    keep = " AND ".join(f"NOT EXISTS (SELECT 1 FROM {table} t WHERE t.user_id = accounts.data_uid)"
                        for table in ("notes", "quizzes", "quiz_attempts", "point_events"))
    db.execute(f"DELETE FROM accounts WHERE created_at < ? AND COALESCE(last_signed_in, '') < ? "
               f"AND COALESCE(last_seen, '') < ? AND username_key != ? AND {keep}",
               (since, since, since, admin_key()))


# ---------------------------------------------------------------- the leaderboard

def me(db):
    if not session.get("account_id"):
        return None
    return db.execute("SELECT * FROM accounts WHERE id = ?", (session["account_id"],)).fetchone()


def standings(db, start, year=None):
    """Everyone on the leaderboard for the week starting on this Monday, highest first.
    Equal points share a place."""
    # Fill in the blanks by hand here: the dates come from us, never from a visitor
    end = start + timedelta(days=7)
    week = DAILY.format(where="WHERE day >= ? AND day < ?")
    rows = db.execute(
        f"SELECT a.id, a.username, a.data_uid, SUM(w.points) AS points FROM accounts a JOIN ({week}) w ON w.user_id = a.data_uid "
        "WHERE a.on_board = 1 AND COALESCE(a.board_blocked, 0) = 0 AND a.name_status = 'ok' "
        + ("AND a.year_group = ? " if year else "") +
        "AND (SELECT COUNT(*) FROM point_events e WHERE e.user_id = a.data_uid) >= ? "
        "AND (SELECT COUNT(DISTINCT e.day) FROM point_events e WHERE e.user_id = a.data_uid) >= ? "
        "GROUP BY a.id, a.username, a.data_uid HAVING SUM(w.points) > 0 ORDER BY SUM(w.points) DESC, a.username_key",
        (start.isoformat(), end.isoformat(), *([year] if year else []), BOARD_QUIZZES, BOARD_DAYS)).fetchall()
    people = []
    for r in rows:
        if usernames.check(r["username"]):    # a name today's word list wouldn't allow
            continue
        points = int(r["points"])
        place = people[-1]["place"] if people and people[-1]["points"] == points else len(people) + 1
        people.append({"id": r["id"], "username": r["username"], "uid": r["data_uid"], "points": points, "place": place})
    return people


def with_ranks(db, people):
    for p in people:
        p["rank"] = rank_for(sum(points_by_day(db, p["uid"]).values()))
    return people


def board_view(db, people, my_id):
    """The top places, plus (further down) you and the person either side. Nobody is shown who
    came last, or how many people are below you."""
    top = people[:BOARD_TOP]
    mine = next((i for i, p in enumerate(people) if p["id"] == my_id), None)
    near = people[max(BOARD_TOP, mine - 1):mine + 2] if mine is not None and mine >= BOARD_TOP else []
    ahead = people[mine - 1] if mine else None
    gap = ahead["points"] - people[mine]["points"] if ahead else 0
    return {"top": with_ranks(db, top), "near": with_ranks(db, near), "place": people[mine]["place"] if mine is not None else None,
            "gap": gap, "gap_place": ahead["place"] if ahead else None}


def still_needed(db, user):
    """What's left to do before you can appear: (quizzes, days), or None when you're ready."""
    row = db.execute("SELECT COUNT(*) AS quizzes, COUNT(DISTINCT day) AS days FROM point_events WHERE user_id = ?", (user,)).fetchone()
    quizzes, days = max(0, BOARD_QUIZZES - row["quizzes"]), max(0, BOARD_DAYS - row["days"])
    return {"quizzes": quizzes, "days": days} if quizzes or days else None


@bp.route("/leaderboard")
def leaderboard():
    levels = current_app.config["LEVELS"]
    db = get_db()
    account = me(db)
    start = monday(today())
    page = {"signed_in": bool(account), "reset_day": start + timedelta(days=7), "done": request.args.get("done"),
            "my_points": summary(db, session.get("uid"))}
    if account:
        year = account["year_group"] if account["year_group"] in levels else None
        group = "everyone" if request.args.get("group") == "everyone" or not year else "year"
        page.update(
            group=group, year_label=levels.get(year), joined=bool(account["on_board"]), removed=bool(account["board_blocked"]),
            waiting=account["name_status"] != "ok", needed=still_needed(db, account["data_uid"]), my_id=account["id"],
            board=board_view(db, standings(db, start, year if group == "year" else None), account["id"]),
            last=with_ranks(db, [p for p in standings(db, start - timedelta(days=7), year if group == "year" else None) if p["place"] <= 3][:3]))
    db.close()
    return render_template("leaderboard.html", **page)


@bp.route("/leaderboard/join", methods=["POST"])
def join():
    """Switch the leaderboard on or off for yourself. It's off until you press Join."""
    if not session.get("account_id"):
        return redirect("/signin")
    on = 1 if request.form.get("on") == "yes" else 0
    db = get_db()
    db.execute("UPDATE accounts SET on_board = ? WHERE id = ?", (on, session["account_id"]))
    db.commit()
    db.close()
    return redirect("/leaderboard?done=" + ("joined" if on else "left"))


# ---------------------------------------------------------------- admin

def admin_key():
    """The one username that can open /admin, from ADMIN_USERNAME. Nobody can when it isn't set."""
    return usernames.key(os.getenv("ADMIN_USERNAME", "").strip())


def is_admin(account):
    return bool(account and admin_key() and account["username_key"] == admin_key())


@bp.route("/admin", methods=["GET", "POST"])
def admin():
    """Take a name off the leaderboard, put it back, or ask for a new name. Everyone else sees
    the ordinary "not found" page, so it doesn't even say that it exists."""
    db = get_db()
    account = me(db)
    if not is_admin(account):
        db.close()
        abort(404)
    if request.method == "POST":
        who, what = request.form.get("id", type=int), request.form.get("what")
        if what in ("remove", "restore"):
            db.execute("UPDATE accounts SET board_blocked = ? WHERE id = ?", (1 if what == "remove" else 0, who))
        elif what == "rename" and who != account["id"]:   # they must pick a new name on their next visit
            db.execute("UPDATE accounts SET name_status = 'blocked', name_flag = 'admin' WHERE id = ?", (who,))
        db.commit()
        db.close()
        return redirect("/admin?done=1")
    find = request.args.get("find", "").strip()[:16]
    columns = "SELECT id, username, name_status, on_board, board_blocked, created_at FROM accounts "
    if find:
        safe = usernames.key(find).replace("!", "!!").replace("%", "!%").replace("_", "!_")
        people = db.execute(columns + "WHERE username_key LIKE ? ESCAPE '!' ORDER BY username_key LIMIT 50", (f"%{safe}%",)).fetchall()
    else:
        people = db.execute(columns + "WHERE on_board = 1 OR board_blocked = 1 ORDER BY username_key LIMIT 200").fetchall()
    count = db.execute("SELECT COUNT(*) AS n FROM accounts").fetchone()["n"]
    db.close()
    return render_template("admin.html", people=people, find=find, count=count, my_id=account["id"], done=request.args.get("done"))


@bp.app_template_filter("ordinal")
def ordinal(n):
    """1 -> 1st, 12 -> 12th, 23 -> 23rd"""
    ending = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{ending}"


@bp.app_context_processor
def template_values():
    points = session.get("points")
    return {"menu_rank": rank_for(points) if points else None}
