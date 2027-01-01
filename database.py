"""Where Recall Rush keeps its data.

On your laptop the app uses a small SQLite file, revision_tool.db, with nothing to set up.
When the DATABASE_URL setting is there (on Render), it uses a Postgres database at Neon
instead. Render's free server forgets its files when it goes to sleep; Neon keeps them.

The rest of the app talks to both in exactly the same way:

    db = get_db()
    row = db.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    new_id = db.insert("INSERT INTO notes (topic) VALUES (?)", ("Water cycle",))
    db.commit()
    db.close()

Rows work like dictionaries (row["topic"]) with either database.
"""
import os
import sqlite3
import threading

from flask import g, has_app_context

DATABASE = "revision_tool.db"                                  # the laptop's file
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()     # set on Render only

# ---------------------------------------------------------------- the tables
# {id} becomes the right "number every new row" column for each database.
TABLES = [
    "CREATE TABLE IF NOT EXISTS notes ("
    "id {id}, topic TEXT NOT NULL, original_text TEXT NOT NULL, "
    "revision_html TEXT NOT NULL, created_at TEXT NOT NULL)",

    "CREATE TABLE IF NOT EXISTS quiz_attempts ("
    "id {id}, topic TEXT NOT NULL, score INTEGER NOT NULL, total INTEGER NOT NULL, "
    "percentage REAL NOT NULL, taken_at TEXT NOT NULL)",

    "CREATE TABLE IF NOT EXISTS question_results ("
    "id {id}, attempt_id INTEGER NOT NULL, question TEXT NOT NULL, user_answer TEXT NOT NULL, "
    "correct_answer TEXT NOT NULL, is_correct INTEGER NOT NULL)",

    # Website picks, saved per set of notes and year group so they are only made once.
    "CREATE TABLE IF NOT EXISTS topic_links ("
    "id {id}, note_id INTEGER NOT NULL, level TEXT NOT NULL, topic TEXT NOT NULL, "
    "site_id TEXT NOT NULL, search_term TEXT NOT NULL)",

    # "How to do better" tips, saved with the attempt they were written for.
    "CREATE TABLE IF NOT EXISTS attempt_tips ("
    "id {id}, attempt_id INTEGER NOT NULL, topic TEXT NOT NULL, tip TEXT NOT NULL)",

    # Quizzes waiting to be answered. A 15-question quiz is too big for a cookie,
    # so it lives here until it is submitted.
    "CREATE TABLE IF NOT EXISTS quizzes ("
    "id {id}, note_id INTEGER NOT NULL, num_questions INTEGER NOT NULL, difficulty TEXT NOT NULL, "
    "questions_json TEXT NOT NULL, submitted INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)",

    # When each visitor last pressed "Erase progress": only quizzes after this count on Progress.
    "CREATE TABLE IF NOT EXISTS progress_resets (user_id TEXT PRIMARY KEY, reset_at TEXT NOT NULL)",

    # Accounts (Stage 2). No email or real name: a username, a year group and a scrambled
    # password. username_key is the name in lower case, so BraveOtter and braveotter clash.
    # data_uid is the private id the account's notes and quizzes are saved under.
    "CREATE TABLE IF NOT EXISTS accounts ("
    "id {id}, username TEXT NOT NULL, username_key TEXT NOT NULL UNIQUE, password_hash TEXT NOT NULL, "
    "recovery_hash TEXT NOT NULL, year_group TEXT, data_uid TEXT NOT NULL, "
    "created_at TEXT NOT NULL, last_signed_in TEXT)",

    # Sign-in tries in the last day, to lock a username after too many wrong passwords.
    # ip_key is a scrambled internet address, never the real one.
    "CREATE TABLE IF NOT EXISTS sign_in_attempts ("
    "id {id}, username_key TEXT NOT NULL, ip_key TEXT NOT NULL, ok INTEGER NOT NULL, at TEXT NOT NULL)",

    # When accounts were made, from which browser and (scrambled) connection: for daily limits.
    "CREATE TABLE IF NOT EXISTS signups (id {id}, ip_key TEXT NOT NULL, device TEXT NOT NULL, at TEXT NOT NULL)",

    # Points: one row for each finished quiz. Ranks, streaks and the leaderboard come from these.
    # day is the UK date (2026-12-26), so "today" doesn't depend on the server's clock.
    "CREATE TABLE IF NOT EXISTS point_events ("
    "id {id}, user_id TEXT NOT NULL, attempt_id INTEGER NOT NULL, points INTEGER NOT NULL, "
    "day TEXT NOT NULL, at TEXT NOT NULL)",

    # My plan page: minutes a day and the next exam date (the plan itself is worked out, not saved),
    # the memory tricks Ellie has made, and how many were made today.
    "CREATE TABLE IF NOT EXISTS plan_settings (user_id TEXT PRIMARY KEY, minutes INTEGER NOT NULL, exam_date TEXT)",
    "CREATE TABLE IF NOT EXISTS memory_tricks ("
    "id {id}, user_id TEXT NOT NULL, note_id INTEGER NOT NULL, topic TEXT NOT NULL, picture TEXT NOT NULL, "
    "means TEXT NOT NULL, phrase TEXT NOT NULL, items TEXT NOT NULL, created_at TEXT NOT NULL)",
    # Topics you've cleared from your plan, and when. Practising one again brings it back.
    "CREATE TABLE IF NOT EXISTS plan_cleared ("
    "id {id}, user_id TEXT NOT NULL, topic TEXT NOT NULL, cleared_at TEXT NOT NULL)",
    "CREATE TABLE IF NOT EXISTS trick_counts (user_id TEXT PRIMARY KEY, day TEXT NOT NULL, made INTEGER NOT NULL)",

    # Exam practice (see exam.py). state is writing, ready, marking or marked. part counts the parts
    # written so far, tries the marking goes that got nowhere, and working_until stops two tabs
    # doing the same piece of work at once.
    "CREATE TABLE IF NOT EXISTS exams ("
    "id {id}, user_id TEXT NOT NULL, note_id INTEGER NOT NULL, topic TEXT NOT NULL, focus TEXT, "
    "num_questions INTEGER NOT NULL, timed INTEGER NOT NULL DEFAULT 0, state TEXT NOT NULL, "
    "part INTEGER NOT NULL DEFAULT 0, tries INTEGER NOT NULL DEFAULT 0, working_until TEXT, "
    "questions_json TEXT, answers_json TEXT, marks_json TEXT, attempt_id INTEGER, created_at TEXT NOT NULL)",
]

# Columns added as the app grew. Older databases get them here; old data is kept.
ADDED_COLUMNS = [
    ("notes", "user_id", "TEXT"),
    ("quiz_attempts", "note_id", "INTEGER"),
    ("quiz_attempts", "user_id", "TEXT"),
    ("quiz_attempts", "difficulty", "TEXT"),
    ("quiz_attempts", "quiz_id", "INTEGER"),
    ("quiz_attempts", "exam_id", "INTEGER"),   # set if it was exam practice, not a quiz
    ("exams", "subject", "TEXT"),              # a whole-subject paper, like maths-foundation, with no notes (note_id is 0)
    ("exams", "choice", "TEXT"),               # for those: which paper, topic or book, like yes (calculator) or macbeth
    ("exams", "minutes", "INTEGER"),           # your own time limit; empty means exam time
    ("question_results", "options", "TEXT"),
    ("question_results", "explanation", "TEXT"),
    ("question_results", "topic", "TEXT"),
    ("topic_links", "url", "TEXT"),
    ("topic_links", "kind", "TEXT"),
    ("topic_links", "version", "INTEGER"),
    ("topic_links", "title", "TEXT"),
    ("quizzes", "user_id", "TEXT"),
    ("quizzes", "focus", "TEXT"),     # the one topic it was about, if it came from "Quiz me" on the My plan page
    # The leaderboard: on_board is 1 only if you chose to join; board_blocked is set by the admin
    ("accounts", "on_board", "INTEGER"),
    ("accounts", "board_blocked", "INTEGER"),
    ("accounts", "last_seen", "TEXT"),
    # The AI safety check on usernames: ok, pending (not asked yet) or blocked
    ("accounts", "name_status", "TEXT"),
    ("accounts", "name_checked_at", "TEXT"),
    ("accounts", "name_flag", "TEXT"),
    # Goes up by one when the password changes, which signs out every other device
    ("accounts", "session_gen", "INTEGER"),
    # Accessibility choices (colours, text size, motion, font), so they follow you between devices
    ("accounts", "access", "TEXT"),
]

# Lookups the app does on every page, so Postgres doesn't read whole tables.
INDEXES = [
    "CREATE INDEX IF NOT EXISTS notes_user ON notes (user_id)",
    "CREATE INDEX IF NOT EXISTS attempts_user ON quiz_attempts (user_id)",
    "CREATE INDEX IF NOT EXISTS results_attempt ON question_results (attempt_id)",
    "CREATE INDEX IF NOT EXISTS tips_attempt ON attempt_tips (attempt_id)",
    "CREATE INDEX IF NOT EXISTS links_note ON topic_links (note_id, level)",
    "CREATE INDEX IF NOT EXISTS quizzes_user ON quizzes (user_id)",
    "CREATE INDEX IF NOT EXISTS tries_name ON sign_in_attempts (username_key, at)",
    "CREATE INDEX IF NOT EXISTS tries_ip ON sign_in_attempts (ip_key, at)",
    "CREATE INDEX IF NOT EXISTS signups_device ON signups (device, at)",
    "CREATE INDEX IF NOT EXISTS signups_ip ON signups (ip_key, at)",
    "CREATE UNIQUE INDEX IF NOT EXISTS points_attempt ON point_events (attempt_id)",
    "CREATE INDEX IF NOT EXISTS points_user ON point_events (user_id, day)",
    "CREATE INDEX IF NOT EXISTS points_day ON point_events (day)",
    "CREATE INDEX IF NOT EXISTS tricks_user ON memory_tricks (user_id)",
    "CREATE INDEX IF NOT EXISTS cleared_user ON plan_cleared (user_id)",
    "CREATE INDEX IF NOT EXISTS exams_user ON exams (user_id, created_at)",
]


def using_postgres():
    return bool(DATABASE_URL)


# ---------------------------------------------------------------- one connection

class Database:
    """One connection to whichever database is in use."""

    def __init__(self, conn, postgres):
        self.conn = conn
        self.postgres = postgres
        self.closed = False
        if has_app_context():
            # Anything a page forgets to close is closed when the page is finished
            g.setdefault("open_dbs", []).append(self)

    def execute(self, sql, params=()):
        if self.postgres:
            sql = sql.replace("?", "%s")   # Postgres writes its blanks as %s
        return self.conn.execute(sql, params)

    def insert(self, sql, params=()):
        """Run an INSERT and give back the new row's id."""
        if self.postgres:
            return self.execute(sql + " RETURNING id", params).fetchone()["id"]
        return self.conn.execute(sql, params).lastrowid

    def commit(self):
        self.conn.commit()

    def rollback(self):
        """Undo everything since the last commit (for example after a clash on a unique name)."""
        self.conn.rollback()

    def close(self):
        if self.closed:
            return
        self.closed = True
        if self.postgres:
            try:
                if self.conn.info.transaction_status != 0:   # anything not committed is undone
                    self.conn.rollback()
            except Exception:
                pass    # the connection was already lost: the pool throws it away below
            finally:    # always hand it back, or the pool would slowly run out
                _postgres_pool().putconn(self.conn)
        else:
            self.conn.close()


def get_db():
    """Open a connection. Close it with db.close() when you're done."""
    if using_postgres():
        return Database(_postgres_pool().getconn(), postgres=True)
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    _create_tables(conn, postgres=False)   # cheap on a local file, and survives it being deleted
    return Database(conn, postgres=False)


def close_open_dbs(_error=None):
    """Called by Flask at the end of every page."""
    for db in g.pop("open_dbs", []):
        db.close()


# ---------------------------------------------------------------- setting up

def _create_tables(conn, postgres):
    run = conn.execute
    for sql in TABLES:
        run(sql.format(id="SERIAL PRIMARY KEY" if postgres else "INTEGER PRIMARY KEY AUTOINCREMENT"))
    for table, column, kind in ADDED_COLUMNS:
        if postgres:
            run(f"ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {column} {kind}")
        elif column not in [r["name"] for r in run(f"PRAGMA table_info({table})")]:
            run(f"ALTER TABLE {table} ADD COLUMN {column} {kind}")
    for sql in INDEXES:
        run(sql)
    conn.commit()


_pool = None
_pool_lock = threading.Lock()


def close_pool():
    """Close every shared connection. The next page that needs one opens a fresh pool."""
    global _pool
    with _pool_lock:
        old, _pool = _pool, None
    if old:
        old.close()


def _forget_pool():
    """Render starts the app once and then copies it (gunicorn --preload). A copy gets the pool
    but not the background threads that open new connections, so it would hang as soon as it
    needed one. The copy forgets the pool it was given and opens its own."""
    global _pool, _pool_lock
    _pool, _pool_lock = None, threading.Lock()


if hasattr(os, "register_at_fork"):    # Windows doesn't copy programs this way
    os.register_at_fork(after_in_child=_forget_pool)


def _postgres_pool():
    """A few connections kept open and shared, so each page doesn't wait to connect to Neon."""
    global _pool
    if _pool is None:
        with _pool_lock:
            if _pool is None:
                from psycopg.rows import dict_row
                from psycopg_pool import ConnectionPool
                pool = ConnectionPool(
                    DATABASE_URL,
                    min_size=0,                      # keep none open when nobody's using the site,
                    max_idle=60,                     # so Neon can go to sleep and save free hours
                    max_size=8,                      # one for each of gunicorn's 8 threads
                    timeout=10,                      # give up after 10 seconds, not 30
                    check=ConnectionPool.check_connection,   # make sure a connection still works first
                    kwargs={"row_factory": dict_row, "prepare_threshold": None},
                    open=True,
                )
                with pool.connection() as conn:
                    # Only one server at a time sets up the tables
                    conn.execute("SELECT pg_advisory_xact_lock(7316)")
                    _create_tables(conn, postgres=True)
                _pool = pool
    return _pool
