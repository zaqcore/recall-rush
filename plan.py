"""Ellie's revision help: today's plan, when to come back to each topic, and how to revise.

How it fits together:
- Nothing about the plan itself is saved. Like ranks and streaks, it's worked out from the quizzes
  you've taken, so it can never disagree with your scores. Only your choices are saved: how many
  minutes a day you have, the date of your next exam (if you want), and any topics you've cleared.
- Clearing a topic only hides it from the plan. It comes back, starting fresh, if you're tested on it
  again or add new notes on it. Your notes, scores and points aren't touched.
- Coming back: a topic returns 1 day after its first quiz, then after 3 days, then 7, 14 and 30.
  Scoring under 60% puts it back to 1 day. Practising early is fine but doesn't skip a step.
- With an exam date, a gap is never longer than a third of the days left, so topics come round
  again before the exam. Studies of spacing find the best gap grows with the time until the test.
- Today's plan is worked out as things stood this morning, so topics don't vanish or swap places
  while you work through it: they get ticked off instead.

Days are UK days, the same ones streaks use (rewards.today).
"""
from datetime import date, datetime, timedelta

import rewards

GAPS = (1, 3, 7, 14, 30)      # days until a topic comes back
PASS = 60                     # below this a topic starts again at 1 day (the same line as "To revise")
MIN_ANSWERS = 2               # answers needed before a topic is called weak
MINUTES = (15, 30, 45, 60)    # choices for time a day
DEFAULT_MINUTES = 30
MAX_TOPICS = 6                # in one day
NOTES_LOOKED_AT = 12          # the newest notes are searched for topics not tested yet
# Minutes for each kind of topic: the least that's useful, and the most before it's better to move on
TIME = {"weak": (15, 20), "new": (10, 15), "strong": (5, 10)}
EXAM_YEARS = 3                # the furthest away an exam date can be


# ---------------------------------------------------------------- when to come back

def next_time(step, day, exam=None):
    """The day a topic comes back, after being practised on this day."""
    gap = GAPS[min(step, len(GAPS) - 1)]
    if exam and exam > day:
        gap = min(gap, max(1, (exam - day).days // 3))
    return day + timedelta(days=gap)


def come_back(days, exam=None):
    """days: {date: (right, total)} for one topic. Returns the date it's next due."""
    step, due = 0, None
    for day in sorted(days):
        right, total = days[day]
        if due is None or right * 100 < PASS * total:
            step = 0
        elif day >= due:
            step += 1
        due = next_time(step, day, exam)
    return due


def day_name(day, now_day):
    """Tomorrow, Wednesday, or 14 January."""
    away = (day - now_day).days
    if away <= 0:
        return "Today"
    if away == 1:
        return "Tomorrow"
    return f"{day:%A}" if away < 7 else f"{day.day} {day:%B}"


# ---------------------------------------------------------------- your choices

def choices(db, user):
    """Minutes a day and the next exam. A date that has gone by is reported as past, not used."""
    row = db.execute("SELECT minutes, exam_date FROM plan_settings WHERE user_id = ?", (user,)).fetchone()
    minutes = row["minutes"] if row and row["minutes"] in MINUTES else DEFAULT_MINUTES
    exam = date.fromisoformat(row["exam_date"]) if row and row["exam_date"] else None
    left = (exam - rewards.today()).days if exam else None
    return {"minutes": minutes, "exam": exam if exam and left >= 0 else None, "days_left": left if exam and left >= 0 else None,
            "exam_past": bool(exam and left < 0), "exam_text": f"{exam:%A} {exam.day} {exam:%B %Y}" if exam else "", "exam_short": f"{exam.day} {exam:%B}" if exam else ""}


def save_choices(db, user, minutes, exam_text):
    """Returns a message if something's wrong with them, or None once they're saved."""
    exam = None
    if exam_text:
        try:
            exam = date.fromisoformat(exam_text)
        except ValueError:
            return "That date doesn't look right. Pick it from the calendar, or leave it empty."
        if exam < rewards.today():
            return "That date has already gone. Pick your next exam, or leave it empty."
        if exam > rewards.today() + timedelta(days=366 * EXAM_YEARS):
            return "That date is too far away. Pick your next exam, or leave it empty."
    if minutes not in MINUTES:
        minutes = DEFAULT_MINUTES
    db.execute("INSERT INTO plan_settings (user_id, minutes, exam_date) VALUES (?, ?, ?) "
               "ON CONFLICT (user_id) DO UPDATE SET minutes = excluded.minutes, exam_date = excluded.exam_date",
               (user, minutes, exam.isoformat() if exam else None))
    db.commit()
    return None


# ---------------------------------------------------------------- your topics

def uk_day(stamp):
    """The UK date of a saved time (saved in the server's own time, which is UTC online)."""
    moment = datetime.fromisoformat(stamp)
    return (moment.astimezone(rewards.UK) if rewards.UK else moment).date()


def cleared(db, user):
    """{topic in lower case: when it was last cleared from the plan}."""
    return {r["topic"]: r["at"] for r in db.execute(
        "SELECT topic, MAX(cleared_at) AS at FROM plan_cleared WHERE user_id = ? GROUP BY topic", (user,)).fetchall()}


def clear_topics(db, user, names):
    """Take these topics out of the plan. Returns how many."""
    names, now = {name.lower() for name in names}, datetime.now().isoformat()
    for name in names:
        db.execute("DELETE FROM plan_cleared WHERE user_id = ? AND topic = ?", (user, name))
        db.execute("INSERT INTO plan_cleared (user_id, topic, cleared_at) VALUES (?, ?, ?)", (user, name, now))
    db.commit()
    return len(names)


def practised(db, user):
    """{topic: {"days": {date: (right, total)}, "note_id": newest notes it came from}}, since any
    "Erase progress", and since the topic was cleared from the plan."""
    gone = cleared(db, user)
    rows = db.execute(
        "SELECT qr.topic AS topic, qa.taken_at AS taken_at, qa.note_id AS note_id, "
        "SUM(qr.is_correct) AS correct, COUNT(*) AS total "
        "FROM question_results qr JOIN quiz_attempts qa ON qa.id = qr.attempt_id "
        "WHERE qa.user_id = ? AND qr.topic IS NOT NULL AND qr.topic != '' "
        "AND qa.taken_at > COALESCE((SELECT reset_at FROM progress_resets WHERE user_id = qa.user_id), '') "
        "GROUP BY qa.id, qr.topic, qa.taken_at, qa.note_id ORDER BY qa.taken_at", (user,)).fetchall()
    topics = {}
    for r in rows:
        if r["taken_at"] <= gone.get(r["topic"].lower(), ""):
            continue
        t = topics.setdefault(r["topic"], {"days": {}, "note_id": None})
        t["note_id"] = r["note_id"] or t["note_id"]
        day = uk_day(r["taken_at"])
        right, total = t["days"].get(day, (0, 0))
        t["days"][day] = (right + int(r["correct"]), total + int(r["total"]))
    return topics


def percent(days):
    total = sum(t for _, t in days.values())
    return round(sum(r for r, _ in days.values()) * 100 / total) if total else None


def is_weak(days):
    return sum(t for _, t in days.values()) >= MIN_ANSWERS and percent(days) < PASS


def quiz_level(score):
    """How hard "Quiz me" should be, from how you've done on the topic so far."""
    return "medium" if score is None or 40 <= score < 85 else "easy" if score < 40 else "hard"


def share_time(topics, minutes):
    """Pick the topics that fit in the time, most important first, then share out what's left in
    5-minute pieces, weak topics first."""
    chosen, left = [], minutes
    for t in topics:
        least = TIME[t["kind"]][0]
        if least <= left and len(chosen) < MAX_TOPICS:
            chosen.append({**t, "minutes": least})
            left -= least
    while left >= 5:
        given = False
        for kind in ("weak", "new", "strong"):
            for t in chosen:
                if t["kind"] == kind and left >= 5 and t["minutes"] < TIME[kind][1]:
                    t["minutes"] += 5
                    left -= 5
                    given = True
        if not given:      # everything has as long as is useful: finish early
            break
    return chosen


def make_plan(db, user, topics_in):
    """Everything the My plan page shows. topics_in(html) lists the topic names in a set of notes."""
    now_day = rewards.today()
    mine = choices(db, user)
    exam = mine["exam"]
    done = practised(db, user)
    known = {name.lower() for name in done}
    gone = cleared(db, user)

    waiting = []        # topics to practise today, as things stood this morning
    for name, t in done.items():
        if not t["note_id"]:      # very old quizzes didn't keep their notes, so there's nothing to quiz from
            continue
        before = {d: s for d, s in t["days"].items() if d < now_day}
        today = t["days"].get(now_day)
        topic = {"topic": name, "note_id": t["note_id"], "done": bool(today), "percent": percent(t["days"]),
                 "today": f"{today[0]}/{today[1]}" if today else ""}
        if not before:            # first tested today
            waiting.append({**topic, "kind": "new", "late": 0, "was": None})
            continue
        due = come_back(before, exam)
        if due <= now_day:
            waiting.append({**topic, "kind": "weak" if is_weak(before) else "strong",
                            "late": (now_day - due).days, "was": percent(before)})
    notes = db.execute("SELECT id, revision_html, created_at FROM notes WHERE user_id = ? ORDER BY id DESC LIMIT ?",
                       (user, NOTES_LOOKED_AT)).fetchall()
    for note in notes:
        for name in topics_in(note["revision_html"]):
            if name.lower() not in known and note["created_at"] > gone.get(name.lower(), ""):
                known.add(name.lower())
                waiting.append({"topic": name, "note_id": note["id"], "done": False, "percent": None, "today": "",
                                "kind": "new", "late": 0, "was": None})
    # Weak topics, then ones that are due, then new ones (newest notes first)
    order = {"weak": 0, "strong": 1, "new": 2}
    waiting.sort(key=lambda t: (order[t["kind"]], -t["late"], t["was"] or 0) if t["kind"] != "new"
                 else (2, not t["done"], -t["note_id"]))
    for t in waiting:
        t["level"] = quiz_level(t["percent"])
    today = share_time(waiting, mine["minutes"])
    picked = {t["topic"] for t in today}
    extra = [t for t in waiting if t["topic"] not in picked and not t["done"]]
    # Anything else practised today gets its credit too, even if it wasn't in the plan
    also = [f'{name} ({t["days"][now_day][0]}/{t["days"][now_day][1]})' for name, t in done.items()
            if now_day in t["days"] and name not in picked]

    later = {}
    for name, t in done.items():
        due = come_back(t["days"], exam)
        if t["note_id"] and due > now_day:
            later.setdefault(due, []).append(name)
    coming = [{"when": day_name(day, now_day), "topics": sorted(later[day])} for day in sorted(later)]
    finished = sum(1 for t in today if t["done"])
    all_done = bool(today) and finished == len(today)
    bonus = [{**t, "minutes": TIME[t["kind"]][0]} for t in extra[:2]] if all_done else []    # for anyone who wants to carry on
    first = next((t["topic"] for t in [*today, *bonus] if not t["done"]), None)      # the one to start with
    return {**mine, "today": today, "finished": finished, "all_done": all_done, "bonus": bonus, "also": also, "first": first, "left": len(today) - finished,
            "total_minutes": sum(t["minutes"] for t in today), "minutes_left": sum(t["minutes"] for t in today if not t["done"]),
            "extra": [t["topic"] for t in extra], "coming": coming, "has_notes": bool(notes), "cleared": bool(gone), "practised": sorted(n for n, t in done.items() if t["note_id"]),
            "all_topics": sorted({t["topic"] for t in waiting} | {n for n, t in done.items() if t["note_id"]}, key=str.lower)}


def comes_back(db, user, names):
    """For the score page: [(day, [topics])] saying when these topics come round again."""
    now_day, exam, done = rewards.today(), choices(db, user)["exam"], practised(db, user)
    when = {}
    for name in names:
        if name in done and done[name]["note_id"]:
            when.setdefault(come_back(done[name]["days"], exam), []).append(name)
    return [(day_name(day, now_day), when[day]) for day in sorted(when)]


# ---------------------------------------------------------------- how to revise

# The advice follows three recent reviews: testing yourself, spreading out and mixing topics in real
# classrooms (Ruitenburg and others, 2026), spreading out (Mawson and Kang, 2025), and ten ways to
# study (Donoghue and Hattie, 2021).
# (icon, title, why, how to do it here)
GUIDE = [
    ("target", "Test yourself", "Pulling an answer out of your head makes it stick far better than reading it again.",
     "Press Quiz me before you feel ready. Getting some wrong is how you find out what to work on."),
    ("calendar", "Spread it out", "Four short goes on different days beat one long one the night before.",
     "Just do today's plan. Ellie works out when each topic should come back."),
    ("shuffle", "Mix your topics", "Switching between topics feels harder, but it helps you tell similar ideas apart.",
     "Do two or three topics in one go instead of the same one all evening."),
    ("messages", "Explain it out loud", "If you can say why something is true in your own words, you understand it.",
     "Close your notes and teach it to a friend, a pet or a wall. Then check what you missed."),
    ("timer", "Keep it short", "It's easier to start, and to stay focused, when the end is in sight.",
     "Try 25 minutes with your phone in another room, then take a 5 minute break."),
]
SKIP = ("Reading your notes over and over, and highlighting, feel useful but don't help much on their own. "
        "Read a topic once, then test yourself on it.")

TIPS = [
    "Start with the topic you like least. Everything after it feels easier.",
    "Can't remember something? Try for ten more seconds before you look. The effort helps it stick.",
    "Put your phone in another room, not just face down.",
    "Write everything you know about a topic on a blank page, then check your notes for the gaps.",
    "Teach a topic to someone at home. The bits you stumble on are the bits to revise.",
    "Getting a question wrong today is better than getting it wrong in the exam.",
    "Three short sessions this week beat one long one on Sunday.",
    "Say the answer out loud before you look at the options.",
    "Stuck on getting started? Do just five minutes. You'll often carry on.",
    "Sleep helps your brain keep what you learned, so don't swap it for late-night cramming.",
    "Turn your headings into questions, then answer them without looking.",
    "Mix two subjects in one session. It feels harder, and that's a good sign.",
    "Read the question twice. Look for words like \"not\", \"most\" and \"explain\".",
    "When you get one wrong, write one sentence saying why the right answer is right.",
    "Stop while it's still going well. It's easier to come back tomorrow.",
    "Draw it. A quick, messy diagram from memory shows you what you really know.",
    "Pick your revision time the night before, so you don't have to decide on the day.",
    "Link new facts to something you already know well.",
    "Already good at a topic? Give it five minutes, then move on to one that needs you.",
    "Past papers show you how questions are really asked. Save some for the last few weeks.",
    "Take a proper break: stand up, get a drink, look out of a window.",
]


def tip_of_the_day():
    """The same tip for everyone all day, a new one tomorrow, and three weeks before any repeats."""
    return TIPS[rewards.today().toordinal() % len(TIPS)]


# ---------------------------------------------------------------- memory tricks

TRICKS_A_DAY = 10       # for each person, so one can't use up the AI everyone shares
SMALL_WORDS = {"a", "an", "the", "of", "and"}


def trick_prompt(topic, notes):
    return ("You help students remember things. You never invent facts.",
            "Make a memory trick for one topic, using ONLY facts from the notes below.\n\n"
            "1. PICTURE: a short, silly, easy-to-imagine scene that links the most important facts together. "
            "Two or three short sentences, under 50 words. Suitable for an 11-year-old.\n"
            "2. MEANS: one sentence saying which part of the scene stands for which fact.\n"
            "3. If the notes contain a list of three to seven things worth learning in order or as a set, also give:\n"
            "ITEMS: the things, separated by semicolons\n"
            "PHRASE: a funny sentence with exactly one word for each thing, in the same order, each word starting with "
            "the same letter as its thing\n"
            "If there is no such list, leave ITEMS and PHRASE out.\n\n"
            "Reply using EXACTLY these labels, one per line, with no other text:\n"
            "PICTURE: ...\nMEANS: ...\nITEMS: ...\nPHRASE: ...\n\n"
            f"Topic: {topic}\n\nNotes:\n{notes}")


def read_trick(raw):
    """Take the AI's answer apart. AI often gets first-letter phrases wrong, so the letters are
    checked here, and a phrase that doesn't match its list is thrown away."""
    found = {}
    for line in raw.splitlines():
        label, _, text = line.strip().lstrip("*-# ").partition(":")
        label, text = label.strip(" *").upper(), text.strip().strip("*").strip()
        if label in ("PICTURE", "MEANS", "ITEMS", "PHRASE") and text and label not in found:
            found[label] = text[:400]
    if not found.get("PICTURE"):
        return None
    items = [i.strip(" .*") for i in found.get("ITEMS", "").split(";") if i.strip(" .*")]
    words = [w.strip(".,!?\"'*") for w in found.get("PHRASE", "").split()]
    words = [w for w in words if w]

    def first(text):
        parts = [p for p in text.lower().split() if p not in SMALL_WORDS] or text.lower().split()
        return parts[0][0]

    fits = 3 <= len(items) <= 7 and len(items) == len(words) and all(first(i) == w[0].lower() for i, w in zip(items, words))
    return {"picture": found["PICTURE"], "means": found.get("MEANS", ""),
            "phrase": found["PHRASE"] if fits else "", "items": "; ".join(items) if fits else ""}


def tricks_for(db, user):
    """Saved tricks, newest first: at most one for each topic."""
    return [dict(r) for r in db.execute("SELECT * FROM memory_tricks WHERE user_id = ? ORDER BY id DESC", (user,)).fetchall()]


def tricks_left(db, user):
    """How many more this person can make today. Counted by day, so removing one doesn't give it back."""
    row = db.execute("SELECT day, made FROM trick_counts WHERE user_id = ?", (user,)).fetchone()
    return TRICKS_A_DAY - (row["made"] if row and row["day"] == rewards.today().isoformat() else 0)


def count_trick(db, user):
    day = rewards.today().isoformat()
    db.execute("INSERT INTO trick_counts (user_id, day, made) VALUES (?, ?, 1) ON CONFLICT (user_id) DO UPDATE SET "
               "made = CASE WHEN trick_counts.day = excluded.day THEN trick_counts.made + 1 ELSE 1 END, day = excluded.day", (user, day))


def save_trick(db, user, note_id, topic, trick):
    db.execute("DELETE FROM memory_tricks WHERE user_id = ? AND topic = ?", (user, topic))
    trick_id = db.insert("INSERT INTO memory_tricks (user_id, note_id, topic, picture, means, phrase, items, created_at) "
                         "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                         (user, note_id, topic, trick["picture"], trick["means"], trick["phrase"], trick["items"], datetime.now().isoformat()))
    db.commit()
    return trick_id
