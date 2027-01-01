"""Accounts: create an account, sign in, sign out, and get back in with a recovery code.

No email or real name is needed. An account is a username, a year group and a password,
plus a one-time recovery code for when the password is forgotten.

How your data follows you: every browser has a private id (session "uid"), and notes and
quizzes are saved under it. An account remembers one of these ids. Creating an account keeps
the id you already have, so everything you did as a guest is yours straight away. Signing in
on another device switches that browser to your account's id, and moves anything it did as a
guest into your account.

Safety:
- passwords and recovery codes are stored scrambled (hashed), never as they were typed
- 5 wrong tries on a username lock it for 15 minutes; many from one connection lock that too
- sign-in errors never say whether a username exists
- new accounts are limited per device and per internet connection each day
- a bot check (Cloudflare Turnstile) runs when the keys are set; tests and laptops skip it

Usernames get two checks: the word list in usernames.py (instant, as you type) and an AI
safety model in moderation.py (when you press Create account). If the AI can't be asked,
the name waits ("pending") and is checked again on a later visit. A name that fails, even
one made before the rules got stricter, has to be changed before the account carries on.
"""
import hashlib
import os
import secrets
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

import requests
from flask import Blueprint, abort, current_app, jsonify, make_response, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

import accessibility
import moderation
import passwords
import usernames
from database import get_db

bp = Blueprint("accounts", __name__)

LOCK_AFTER = 5                 # wrong tries on one username...
LOCK_MINUTES = 15              # ...lock it for this long
CONNECTION_LIMIT = 20          # wrong tries from one internet connection in 15 minutes
SIGNUPS_PER_DEVICE = 3         # new accounts per browser per day
SIGNUPS_PER_CONNECTION = 20    # per internet connection per day (a school shares one)
GUEST_HOURS = 12               # "Try without an account" lasts this long, then we ask again
CODE_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"   # no 0/O or 1/I to mix up

TURNSTILE_URL = "https://challenges.cloudflare.com/turnstile/v0/siteverify"
TURNSTILE_SITE_KEY = os.getenv("TURNSTILE_SITE_KEY", "")
TURNSTILE_SECRET_KEY = os.getenv("TURNSTILE_SECRET_KEY", "")

# Everything a visitor owns, so a guest's work can move into their account
OWNED_TABLES = ("notes", "quiz_attempts", "quizzes", "point_events", "memory_tricks", "exams", "plan_cleared")

NAME_TRIES = 5            # AI-checked usernames per browser...
NAME_TRY_MINUTES = 10     # ...in this many minutes, so nobody can use up the AI's small limit
# Pages a signed-in user can still open while their name must change
OPEN_PATHS = ("/accessibility", "/choose-username", "/signout", "/privacy", "/username-check", "/username-ideas", "/favicon", "/static")
# Names still waiting for the AI are checked again in the background, one at a time
RECHECKS = ThreadPoolExecutor(max_workers=1)


def now():
    return datetime.now().isoformat()


def ago(**amount):
    return (datetime.now() - timedelta(**amount)).isoformat()


# ---------------------------------------------------------------- who is here

def signed_in():
    return bool(session.get("account_id"))


def guest_chosen():
    return session.get("guest_until", "") > now()


def locked_out():
    """Not signed in, and hasn't picked "Try without an account" yet: only the welcome screen is open."""
    return not signed_in() and not guest_chosen()


def needs_welcome():
    """The home page asks visitors to sign in, make an account or try it without one.

    Anyone not signed in is asked every time they open the site: typed in, from a bookmark or
    from another website. Clicking Home or refreshing while they revise doesn't ask again.
    The browser says which it was in Sec-Fetch-Site ("same-origin" = from one of our own pages);
    very old browsers don't send it, so there the choice simply lasts GUEST_HOURS.
    """
    if signed_in():
        return False
    if request.headers.get("Sec-Fetch-Site", "same-origin") != "same-origin":
        session.pop("guest_until", None)      # just arrived: ask again (their notes and scores stay)
    return not guest_chosen()


def template_values():
    if signed_in():
        name = session.get("username", "")
        if session.get("name_status") == "blocked":   # don't keep showing a name that broke the rules
            return {"account": {"username": "New name needed", "initial": "?"}, "turnstile_site_key": TURNSTILE_SITE_KEY}
        return {"account": {"username": name, "initial": name[:1].upper()}, "turnstile_site_key": TURNSTILE_SITE_KEY}
    return {"account": None, "turnstile_site_key": TURNSTILE_SITE_KEY}


def client_ip():
    """The visitor's internet address. Online, Render's front door (Cloudflare) puts the real
    address in CF-Connecting-IP and replaces any copy a visitor sends, so that comes first.
    Render adds X-Forwarded-For too, but keeps whatever a visitor put in it, so its first entry
    is only a fallback. On a laptop there's no front door: the connection's own address is right."""
    for header in ("CF-Connecting-IP", "True-Client-IP"):
        if request.headers.get(header):
            return _note_source(header, request.headers[header].strip())
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return _note_source("X-Forwarded-For", forwarded.split(",")[0].strip())
    return _note_source("the connection", request.remote_addr or "unknown")


_sources_seen = set()


def _note_source(where, ip):
    """Say once in the log where addresses come from (never the address itself), so we can check it."""
    if where not in _sources_seen:
        _sources_seen.add(where)
        print(f"Recall Rush reads visitors' addresses from {where}", flush=True)
    return ip


def device_id():
    """A private id for this browser that stays when you sign out, so the daily limit on new
    accounts can't be dodged just by signing out. (Your notes use a different id.)"""
    if "device" not in session:
        session["device"] = secrets.token_hex(16)
    return session["device"]


def connection_key():
    """A scrambled version of the visitor's internet address: enough to count tries, without
    keeping anyone's real address."""
    return hashlib.sha256(f"{current_app.secret_key}|{client_ip()}".encode()).hexdigest()[:32]


# ---------------------------------------------------------------- codes and passwords

def new_recovery_code():
    raw = "".join(secrets.choice(CODE_LETTERS) for _ in range(12))
    return f"{raw[:4]}-{raw[4:8]}-{raw[8:]}"


def tidy_code(code):
    return "".join(ch for ch in (code or "").upper() if ch.isalnum())


def password_problem(password, confirm, username):
    """The rules are in passwords.py. Only new passwords are checked, so old ones still sign in."""
    return passwords.problem(password, username) or (None if password == confirm else "The two passwords don't match.")


def human_check_passed():
    """Ask Cloudflare whether the sign-up form was filled in by a person. Skipped when no keys
    are set (laptops and tests). If Cloudflare can't be reached, say no, to be safe."""
    if not TURNSTILE_SECRET_KEY:
        return True
    token = request.form.get("cf-turnstile-response", "")
    if not token:
        return False
    try:
        answer = requests.post(TURNSTILE_URL, timeout=8, data={
            "secret": TURNSTILE_SECRET_KEY, "response": token, "remoteip": client_ip()})
        return bool(answer.json().get("success"))
    except Exception:
        return False


# ---------------------------------------------------------------- database helpers

def find_account(db, name):
    return db.execute("SELECT * FROM accounts WHERE username_key = ?", (usernames.key(name),)).fetchone()


def too_many_tries(db, name):
    since = ago(minutes=LOCK_MINUTES)
    by_name = db.execute(
        "SELECT COUNT(*) AS n FROM sign_in_attempts WHERE username_key = ? AND ok = 0 AND at > ?",
        (usernames.key(name), since)).fetchone()["n"]
    by_connection = db.execute(
        "SELECT COUNT(*) AS n FROM sign_in_attempts WHERE ip_key = ? AND ok = 0 AND at > ?",
        (connection_key(), since)).fetchone()["n"]
    return by_name >= LOCK_AFTER or by_connection >= CONNECTION_LIMIT


def note_try(db, name, ok):
    db.execute("INSERT INTO sign_in_attempts (username_key, ip_key, ok, at) VALUES (?, ?, ?, ?)",
               (usernames.key(name), connection_key(), 1 if ok else 0, now()))
    if ok:   # a good sign-in clears the wrong tries on that name
        db.execute("DELETE FROM sign_in_attempts WHERE username_key = ? AND ok = 0", (usernames.key(name),))
    db.execute("DELETE FROM sign_in_attempts WHERE at < ?", (ago(days=1),))   # old tries aren't needed


def move_guest_data(db, from_uid, to_uid):
    """Give a guest's notes and quizzes to the account they've just signed in to."""
    if not from_uid or from_uid == to_uid:
        return
    for table in OWNED_TABLES:
        db.execute(f"UPDATE {table} SET user_id = ? WHERE user_id = ?", (to_uid, from_uid))
    db.execute("DELETE FROM progress_resets WHERE user_id = ?", (from_uid,))
    # Minutes a day and exam date: the account's own choices win; a guest's are used if it has none
    db.execute("UPDATE plan_settings SET user_id = ? WHERE user_id = ? "
               "AND NOT EXISTS (SELECT 1 FROM plan_settings p WHERE p.user_id = ?)", (to_uid, from_uid, to_uid))
    db.execute("DELETE FROM plan_settings WHERE user_id = ?", (from_uid,))


def ai_check_allowed():
    """At most NAME_TRIES AI-checked names per browser every NAME_TRY_MINUTES."""
    recent = [t for t in session.get("name_tries", []) if t > ago(minutes=NAME_TRY_MINUTES)]
    if len(recent) >= NAME_TRIES:
        session["name_tries"] = recent
        return False
    session["name_tries"] = recent + [now()]
    return True


def ai_name_status(name):
    """Ask the AI safety model about a name: ok, blocked, or pending if it couldn't be asked."""
    result, flag = moderation.check_name(name)
    return {"ok": ("ok", ""), "blocked": ("blocked", flag)}.get(result, ("pending", ""))


def recheck_name(account_id, name):
    """Runs in the background for a name that's still waiting for the AI."""
    result, flag = moderation.check_name(name)
    if result not in ("ok", "blocked"):
        return
    db = get_db()
    try:
        db.execute("UPDATE accounts SET name_status = ?, name_flag = ? WHERE id = ? AND username = ?",
                   (result, flag, account_id, name))
        db.commit()
    finally:
        db.close()   # nothing tidies up after a background job, so always do it here


def sign_out_here():
    """Forget the account in this browser. The next page gives it a fresh, empty guest id."""
    keep = {k: session[k] for k in ("style", "device") if k in session}
    session.clear()
    session.update(keep)


def refresh_account():
    """Look the account up again, at most every 2 minutes, because it may have changed on
    another device: deleted, password changed (which signs other devices out), or a name
    that was waiting for the AI has now been checked. Waiting names are sent to the AI
    again at most every 10 minutes."""
    if session.get("account_seen_at", "") > ago(minutes=2):
        return session.get("name_status") or "pending"
    session["account_seen_at"] = now()
    db = get_db()
    row = db.execute("SELECT username, name_status, name_checked_at, session_gen, access, last_seen FROM accounts WHERE id = ?",
                     (session["account_id"],)).fetchone()
    if not row or (row["session_gen"] or 0) != session.get("gen", 0):
        db.close()   # removed, or its password changed somewhere else: carry on as a guest
        sign_out_here()
        return None
    saved = accessibility.from_text(row["access"])
    if saved is not None:
        session["access"] = saved   # changed on another device
    if (row["last_seen"] or "")[:10] != now()[:10]:   # once a day: this account is in use
        db.execute("UPDATE accounts SET last_seen = ? WHERE id = ?", (now(), session["account_id"]))
        db.commit()
    status = row["name_status"] or "pending"
    if status == "pending" and (row["name_checked_at"] or "") < ago(minutes=10):
        db.execute("UPDATE accounts SET name_checked_at = ? WHERE id = ?", (now(), session["account_id"]))
        db.commit()
        RECHECKS.submit(recheck_name, session["account_id"], row["username"])
    db.close()
    session["name_status"] = status
    return status


@bp.before_app_request
def account_guard():
    """Runs before every page for signed-in users: keeps the account up to date, and makes
    anyone whose username breaks the rules pick a new one first."""
    if not signed_in():
        return None
    status = refresh_account()
    if status is None or request.path.startswith(OPEN_PATHS):
        return None
    if status != "blocked" and usernames.check(session.get("username", "")):
        status = "blocked"   # caught by a newer, stricter word list
        db = get_db()
        db.execute("UPDATE accounts SET name_status = 'blocked', name_flag = 'word list' WHERE id = ?", (session["account_id"],))
        db.commit()
        db.close()
    if status == "blocked":
        session["name_status"] = "blocked"
        return redirect("/choose-username")
    return None


def start_session(account):
    """Remember who's signed in. The session is started fresh so no old guest state leaks in."""
    keep = {k: session[k] for k in ("style", "device") if k in session}
    guest_choices = session.get("access")
    session.clear()
    session.update(keep)
    session.permanent = True
    session["uid"] = account["data_uid"]
    session["account_id"] = account["id"]
    session["username"] = account["username"]
    session["name_status"] = account["name_status"] or "pending"
    session["gen"] = account["session_gen"] or 0        # goes up when the password changes
    session["account_seen_at"] = now()
    session.pop("points", None)       # the profile menu's rank: worked out again for this account
    if account["year_group"]:
        session["level"] = account["year_group"]
    accessibility.on_sign_in(account, guest_choices)


# ---------------------------------------------------------------- pages

@bp.route("/guest", methods=["POST"])
def try_as_guest():
    session["guest_until"] = (datetime.now() + timedelta(hours=GUEST_HOURS)).isoformat()
    return redirect("/")


@bp.route("/username-ideas")
def username_ideas():
    db = get_db()
    free = [n for n in usernames.ideas(6) if not find_account(db, n)][:3]
    db.close()
    return jsonify(free)


@bp.route("/username-check")
def username_check():
    """Tells the sign-up page, as you type, whether a username can be used."""
    name = request.args.get("name", "").strip()
    problem = usernames.check(name)
    if not problem:
        db = get_db()
        if find_account(db, name):
            problem = "That username is taken. Try another, or tap Suggest one."
        db.close()
    return jsonify({"ok": problem is None, "message": problem or f"{name} is free!"})


def private_page(html):
    """Pages that show a recovery code mustn't be kept by the browser or anything in between."""
    response = make_response(html)
    response.headers["Cache-Control"] = "no-store"
    return response


@bp.route("/signup", methods=["GET", "POST"])
def signup():
    if signed_in():
        return redirect("/")
    form = {"username": "", "year_group": session.get("level", "")}
    if request.method == "GET":
        return render_template("signup.html", form=form, error=None)

    name = request.form.get("username", "").strip()
    year = request.form.get("year_group", "")
    password = request.form.get("password", "")
    form = {"username": name, "year_group": year}

    def again(message):
        return render_template("signup.html", form=form, error=message), 400

    if year not in current_app.config["YEAR_GROUPS"]:
        return again("Choose your year group.")
    problem = usernames.check(name) or password_problem(password, request.form.get("confirm", ""), name)
    if problem:
        return again(problem)
    if not human_check_passed():
        return again("We couldn't check that you're a person. Please tick the box and try again.")

    db = get_db()
    device = device_id()
    day = ago(days=1)
    db.execute("DELETE FROM signups WHERE at < ?", (ago(days=2),))   # older ones aren't needed
    from_device = db.execute("SELECT COUNT(*) AS n FROM signups WHERE device = ? AND at > ?", (device, day)).fetchone()["n"]
    from_connection = db.execute("SELECT COUNT(*) AS n FROM signups WHERE ip_key = ? AND at > ?", (connection_key(), day)).fetchone()["n"]
    if from_device >= SIGNUPS_PER_DEVICE or from_connection >= SIGNUPS_PER_CONNECTION:
        db.close()
        return again("Lots of accounts have been made here today. Please try again tomorrow.")
    if find_account(db, name):
        db.close()
        return again("That username is taken. Try another, or tap Suggest one.")
    if not ai_check_allowed():
        db.close()
        return again(f"That's a lot of tries. Please wait {NAME_TRY_MINUTES} minutes, then try again.")
    name_status, name_flag = ai_name_status(name)
    if name_status == "blocked":
        db.close()
        return again("Please pick a kinder username.")

    code = new_recovery_code()
    try:
        account_id = db.insert(
            "INSERT INTO accounts (username, username_key, password_hash, recovery_hash, year_group, data_uid, "
            "created_at, last_signed_in, name_status, name_checked_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (name, usernames.key(name), generate_password_hash(password), generate_password_hash(tidy_code(code)),
             year, session["uid"], now(), now(), name_status, now()))
        db.execute("INSERT INTO signups (ip_key, device, at) VALUES (?, ?, ?)", (connection_key(), device, now()))
        db.commit()
    except Exception:   # someone took the name a moment ago
        db.rollback()
        db.close()
        return again("That username is taken. Try another, or tap Suggest one.")
    account = db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
    db.close()
    start_session(account)
    return private_page(render_template("recovery_code.html", code=code, reason="new"))


@bp.route("/signin", methods=["GET", "POST"])
def signin():
    if signed_in():
        return redirect("/")
    if request.method == "GET":
        return render_template("signin.html", username="", error=None)
    name = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    db = get_db()
    if too_many_tries(db, name):
        db.close()
        return render_template("signin.html", username=name, locked=True,
                               error=f"Too many tries. For safety, please wait {LOCK_MINUTES} minutes and try again."), 429
    account = find_account(db, name)
    good = bool(account) and check_password_hash(account["password_hash"], password)
    note_try(db, name, good)
    if not good:
        db.commit()
        db.close()
        return render_template("signin.html", username=name,
                               error="That username and password don't match. Check them and try again."), 401
    move_guest_data(db, session.get("uid"), account["data_uid"])
    db.execute("UPDATE accounts SET last_signed_in = ? WHERE id = ?", (now(), account["id"]))
    db.commit()
    db.close()
    start_session(account)
    return redirect("/")


@bp.route("/signout", methods=["POST"])
def signout():
    sign_out_here()
    return redirect("/")


@bp.route("/forgot", methods=["GET", "POST"])
def forgot():
    if request.method == "GET":
        return render_template("forgot.html", username="", error=None)
    name = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    db = get_db()
    if too_many_tries(db, name):
        db.close()
        return render_template("forgot.html", username=name,
                               error=f"Too many tries. For safety, please wait {LOCK_MINUTES} minutes and try again."), 429
    account = find_account(db, name)
    good = bool(account) and check_password_hash(account["recovery_hash"], tidy_code(request.form.get("code", "")))
    if not good:
        note_try(db, name, False)
        db.commit()
        db.close()
        return render_template("forgot.html", username=name,
                               error="That username and recovery code don't match."), 401
    problem = password_problem(password, request.form.get("confirm", ""), account["username"])
    if problem:
        db.close()
        return render_template("forgot.html", username=name, error=problem), 400
    code = new_recovery_code()   # each code works once
    # A new password signs out every other device (session_gen goes up)
    db.execute("UPDATE accounts SET password_hash = ?, recovery_hash = ?, last_signed_in = ?, "
               "session_gen = COALESCE(session_gen, 0) + 1 WHERE id = ?",
               (generate_password_hash(password), generate_password_hash(tidy_code(code)), now(), account["id"]))
    note_try(db, name, True)
    move_guest_data(db, session.get("uid"), account["data_uid"])
    db.commit()
    account = db.execute("SELECT * FROM accounts WHERE id = ?", (account["id"],)).fetchone()   # with its new session_gen
    db.close()
    start_session(account)
    return private_page(render_template("recovery_code.html", code=code, reason="password"))


@bp.route("/choose-username", methods=["GET", "POST"])
def choose_username():
    """For an account whose username broke the rules: pick a new one. Notes and scores stay."""
    if not signed_in():
        return redirect("/signin")
    if session.get("name_status") != "blocked":
        return redirect("/")
    if request.method == "GET":
        return render_template("choose_username.html", name="", error=None)
    name = request.form.get("username", "").strip()

    def again(message):
        return render_template("choose_username.html", name=name, error=message), 400

    problem = usernames.check(name)
    if problem:
        return again(problem)
    db = get_db()
    if find_account(db, name):
        db.close()
        return again("That username is taken. Try another, or tap Suggest one.")
    if not ai_check_allowed():
        db.close()
        return again(f"That's a lot of tries. Please wait {NAME_TRY_MINUTES} minutes, then try again.")
    name_status, name_flag = ai_name_status(name)
    if name_status == "blocked":
        db.close()
        return again("Please pick a kinder username.")
    try:
        db.execute("UPDATE accounts SET username = ?, username_key = ?, name_status = ?, name_flag = ?, name_checked_at = ? WHERE id = ?",
                   (name, usernames.key(name), name_status, name_flag, now(), session["account_id"]))
        db.commit()
    except Exception:   # someone took the name a moment ago
        db.rollback()
        db.close()
        return again("That username is taken. Try another, or tap Suggest one.")
    db.close()
    session["username"] = name
    session["name_status"] = name_status
    return redirect("/?renamed=1")


# ---------------------------------------------------------------- settings (Stage 4)

SETTINGS_DONE = {
    "password": "Password changed. Any other phone or computer signed in to your account will be signed out.",
    "saved": "Saved.",
}


def my_account(db):
    return db.execute("SELECT * FROM accounts WHERE id = ?", (session["account_id"],)).fetchone()


def password_ok(db, account, password):
    """Check the password of the signed-in account. Wrong tries count towards the lock."""
    if not account:      # deleted a moment ago on another device
        sign_out_here()
        abort(redirect("/"))
    if too_many_tries(db, account["username"]):
        return False, f"Too many tries. For safety, please wait {LOCK_MINUTES} minutes and try again."
    if check_password_hash(account["password_hash"], password):
        return True, None
    note_try(db, account["username"], False)
    db.commit()
    return False, "That password isn't right."


def settings_page(errors=None, status=200):
    db = get_db()
    me = my_account(db)
    db.close()
    made = ""
    if me:
        joined = datetime.fromisoformat(me["created_at"])
        made = f"{joined.day} {joined:%b %Y}"   # "%-d" would crash on Windows
    return render_template("settings.html", errors=errors or {}, made=made, back="settings",
                           done=SETTINGS_DONE.get(request.args.get("done", ""))), status


@bp.route("/settings", methods=["GET"])
def settings():
    """Your account: about you, change password, a new recovery code, delete account."""
    if not signed_in():
        return redirect("/signin")
    return settings_page()


@bp.route("/settings/password", methods=["POST"])
def change_password():
    if not signed_in():
        return redirect("/signin")
    db = get_db()
    account = my_account(db)
    good, problem = password_ok(db, account, request.form.get("current", ""))
    if good:
        problem = password_problem(request.form.get("password", ""), request.form.get("confirm", ""), account["username"])
    if problem:
        db.close()
        return settings_page({"password": problem}, 400)
    db.execute("UPDATE accounts SET password_hash = ?, session_gen = COALESCE(session_gen, 0) + 1 WHERE id = ?",
               (generate_password_hash(request.form["password"]), account["id"]))
    db.commit()
    session["gen"] = (account["session_gen"] or 0) + 1   # this browser stays signed in; others don't
    db.close()
    return redirect("/settings?done=password#password")


@bp.route("/settings/recovery-code", methods=["POST"])
def new_code():
    if not signed_in():
        return redirect("/signin")
    db = get_db()
    account = my_account(db)
    good, problem = password_ok(db, account, request.form.get("current", ""))
    if not good:
        db.close()
        return settings_page({"code": problem}, 400)
    code = new_recovery_code()
    db.execute("UPDATE accounts SET recovery_hash = ? WHERE id = ?", (generate_password_hash(tidy_code(code)), account["id"]))
    db.commit()
    db.close()
    return private_page(render_template("recovery_code.html", code=code, reason="code"))


def delete_everything(db, account):
    """Delete the account and everything saved under it, for good."""
    uid = account["data_uid"]
    attempts = "SELECT id FROM quiz_attempts WHERE user_id = ?"
    notes = "SELECT id FROM notes WHERE user_id = ?"
    db.execute(f"DELETE FROM question_results WHERE attempt_id IN ({attempts})", (uid,))
    db.execute(f"DELETE FROM attempt_tips WHERE attempt_id IN ({attempts})", (uid,))
    db.execute(f"DELETE FROM topic_links WHERE note_id IN ({notes})", (uid,))
    for table in ("quiz_attempts", "quizzes", "notes", "progress_resets", "point_events",
                  "plan_settings", "plan_cleared", "memory_tricks", "trick_counts", "exams"):
        db.execute(f"DELETE FROM {table} WHERE user_id = ?", (uid,))
    db.execute("DELETE FROM sign_in_attempts WHERE username_key = ?", (account["username_key"],))
    db.execute("DELETE FROM accounts WHERE id = ?", (account["id"],))
    db.commit()


@bp.route("/settings/delete", methods=["POST"])
def delete_account():
    """With JavaScript, an "Are you sure?" pop-up comes first and sends confirm=yes.
    Without it, the same question opens as a page."""
    if not signed_in():
        return redirect("/signin")
    if request.form.get("confirm") != "yes":
        return render_template("delete_account.html", error=None)
    db = get_db()
    account = my_account(db)
    good, problem = password_ok(db, account, request.form.get("current", ""))
    if not good:
        db.close()
        if request.form.get("from") == "page":
            return render_template("delete_account.html", error=problem), 400
        return settings_page({"delete": problem}, 400)
    delete_everything(db, account)
    db.close()
    sign_out_here()
    return redirect("/?deleted=1")


@bp.route("/privacy")
def privacy():
    return render_template("privacy.html")
