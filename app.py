import html
import json
import os
import re
import secrets
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from html.parser import HTMLParser
from urllib.parse import quote_plus, urlparse

import docx
import markdown
import pdfplumber
import requests
from dotenv import load_dotenv
from flask import Flask, abort, make_response, redirect, render_template, request, session
from markupsafe import Markup, escape

from database import DATABASE, close_open_dbs, get_db, using_postgres
from pptx import Presentation

load_dotenv()
import accessibility
import exam
import subjects
from subjects import SUBJECTS
import pictures
import plan
import rewards
import accounts   # after load_dotenv, so it can read the bot-check keys from .env

ONLINE = os.getenv("RENDER") == "true"   # Render sets this on its servers

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "")
if not app.secret_key:
    if ONLINE:
        # Without a secret, anyone could fake a sign-in cookie. A random one is safe:
        # everyone is just signed out when the server restarts.
        print("WARNING: SECRET_KEY is not set, so sign-ins only last until the server restarts", flush=True)
        app.secret_key = secrets.token_hex(32)
    else:
        app.secret_key = "fallback-dev-key"   # fine on your own laptop
app.permanent_session_lifetime = timedelta(days=365)  # remember the visitor for a year
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,     # page scripts can't read the sign-in cookie
    SESSION_COOKIE_SAMESITE="Lax",    # other websites can't send forms with it
    SESSION_COOKIE_SECURE=ONLINE,     # online it only travels over https
    # Only send the cookie when something in it changed. Otherwise a slow answer from an older
    # page could arrive late and put back the old cookie, signing you out.
    SESSION_REFRESH_EACH_REQUEST=False,
    MAX_CONTENT_LENGTH=20 * 1024 * 1024,        # uploads up to 20 MB, so one file can't use up the server
    MAX_FORM_MEMORY_SIZE=5 * 1024 * 1024,       # pasted text
)
app.register_blueprint(accounts.bp)
app.register_blueprint(accessibility.bp)
app.register_blueprint(rewards.bp)

API_KEY = os.getenv("GROQ_API_KEY")
API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-20b"           # main model: revision notes and quizzes
HELPER_MODEL = "openai/gpt-oss-120b"  # second model with its own daily limit: tips and links
SEARCH_KEY = os.getenv("TAVILY_API_KEY")  # free web search (app.tavily.com), finds real pages
SEARCH_URL = "https://api.tavily.com/search"
OEMBED_URL = "https://www.youtube.com/oembed"  # free, no key: tells us a video's title and channel
MAX_CHARS = 12000
WEAK_THRESHOLD = 60  # a topic below this percentage counts as weak
MIN_ANSWERS = 2      # answers needed on a topic before we judge it
LEVEL_UP_STREAK = 3  # perfect scores in a row before we suggest a harder level

QUESTION_COUNTS = (5, 10, 15)
DIFFICULTIES = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}
NEXT_DIFFICULTY = {"easy": "medium", "medium": "hard"}
DIFFICULTY_RULES = {
    "easy": "Easy: test key facts and definitions taken straight from the notes. "
            "Wrong options should be clearly wrong.",
    "medium": "Medium: test understanding of why and how things work. "
              "Wrong options should be believable.",
    "hard": "Hard: make the reader apply the ideas to new examples or situations "
            "that are not in the notes. Wrong options should be close to the right "
            "answer and based on common mistakes.",
}

# Year groups the user can pick on the home page
LEVELS = {
    "ks3": "KS3",
    "gcse": "GCSE",
    "alevel": "A-level / BTEC",
    "uni": "University",
}

app.config["YEAR_GROUPS"] = LEVELS   # the sign-up page offers the same year groups

# How the learner likes to learn (chosen on the home page). It decides which kinds
# of resource come first. Weak topics always get a mix, because mixing formats helps.
STYLES = {
    "mix": "A bit of everything",
    "read": "Reading",
    "watch": "Watching videos",
    "practise": "Practising questions",
}
# How many links of each kind: weak topics get up to 5, strong topics 2.
QUOTAS = {
    True: {  # weak topic
        "mix": {"explain": 2, "video": 2, "practice": 1},
        "read": {"explain": 3, "video": 2},
        "watch": {"video": 3, "explain": 2},
        "practise": {"explain": 2, "video": 2, "practice": 1},
    },
    False: {  # strong topic
        "mix": {"practice": 1, "explain": 1},
        "read": {"explain": 1, "practice": 1},
        "watch": {"video": 1, "practice": 1},
        "practise": {"practice": 2},
    },
}
TYPE_ORDER = {
    "mix": ["explain", "video", "practice"],
    "read": ["explain", "video", "practice"],
    "watch": ["video", "explain", "practice"],
    "practise": ["practice", "explain", "video"],
}
LINKS_VERSION = 5  # bump to throw away saved links when the link rules change

# Trusted revision websites. Links only ever come from these, and every link is a real
# page that a web search found and we then visited to check.
#   type  = explain (lessons and articles) or practice (questions, past papers)
#   hosts = the only web addresses a link to this site may point at
#   path  = for sites that live inside a bigger site, e.g. BBC Bitesize
#   spa   = the site builds its pages in the browser, so the page title we download
#           is the same for every page. We use the search engine's title instead.
SITES = {
    "bitesize": {"name": "BBC Bitesize", "type": "explain", "hosts": ["bbc.co.uk"], "path": "/bitesize"},
    "oak": {"name": "Oak National Academy", "type": "explain", "hosts": ["thenational.academy"], "spa": True,
            "path": "/pupils"},  # pupil lessons only, not the teachers' curriculum plans
    "savemyexams": {"name": "Save My Exams", "type": "explain", "hosts": ["savemyexams.com"]},
    "khan": {"name": "Khan Academy", "type": "explain", "hosts": ["khanacademy.org"], "spa": True},
    "britannica": {"name": "Britannica", "type": "explain", "hosts": ["britannica.com"]},
    "internetgeography": {"name": "Internet Geography", "type": "explain", "hosts": ["internetgeography.net"]},
    "coolgeography": {"name": "Cool Geography", "type": "explain", "hosts": ["coolgeography.co.uk"]},
    "tutor2u": {"name": "tutor2u", "type": "explain", "hosts": ["tutor2u.net"]},
    "chemguide": {"name": "Chemguide", "type": "explain", "hosts": ["chemguide.co.uk"]},
    "ada": {"name": "Ada Computer Science", "type": "explain", "hosts": ["adacomputerscience.org"], "spa": True},
    "gfg": {"name": "GeeksforGeeks", "type": "explain", "hosts": ["geeksforgeeks.org"]},
    "w3schools": {"name": "W3Schools", "type": "explain", "hosts": ["w3schools.com"]},
    "openlearn": {"name": "OpenLearn", "type": "explain", "hosts": ["open.edu"], "path": "/openlearn"},
    "mit": {"name": "MIT OpenCourseWare", "type": "explain", "hosts": ["ocw.mit.edu"]},
    "mdn": {"name": "MDN Web Docs", "type": "explain", "hosts": ["developer.mozilla.org"]},
    "coursera": {"name": "Coursera", "type": "explain", "hosts": ["coursera.org"], "spa": True},
    "pmt": {"name": "Physics & Maths Tutor", "type": "practice", "hosts": ["physicsandmathstutor.com"]},
    "corbett": {"name": "Corbettmaths", "type": "practice", "hosts": ["corbettmaths.com"]},
    "mathsgenie": {"name": "Maths Genie", "type": "practice", "hosts": ["mathsgenie.co.uk"]},
}

# Which websites suit which year group
LEVEL_SITES = {
    "ks3": ["bitesize", "oak", "khan", "britannica", "internetgeography", "corbett", "w3schools"],
    "gcse": ["bitesize", "oak", "savemyexams", "khan", "internetgeography", "coolgeography", "tutor2u",
             "ada", "britannica", "pmt", "corbett", "mathsgenie", "w3schools"],
    "alevel": ["savemyexams", "khan", "coolgeography", "internetgeography", "tutor2u", "chemguide", "ada",
               "gfg", "w3schools", "openlearn", "britannica", "pmt", "mathsgenie"],
    "uni": ["gfg", "mit", "openlearn", "mdn", "coursera", "khan", "britannica", "w3schools"],
}
DEFAULT_SITES = ["bitesize", "savemyexams", "khan", "britannica", "openlearn", "gfg", "pmt"]

# Trusted YouTube channels. A video is only shown if YouTube itself says it belongs to
# one of these handles. Every handle here was checked against YouTube (22-23 Dec 2026).
# (Names are NOT used: anyone can call their channel "Cognito", but only one channel owns @cognitoedu.)
CHANNELS = {
    "cognito": {"name": "Cognito", "handles": ["cognitoedu"], "levels": ["ks3", "gcse", "alevel"]},
    "fsl": {"name": "Free Science Lessons", "handles": ["freesciencelessons"], "levels": ["gcse", "alevel"]},
    "amoeba": {"name": "Amoeba Sisters", "handles": ["amoebasisters"], "levels": ["ks3", "gcse", "alevel"]},
    "bitesize": {"name": "BBC Bitesize", "handles": ["bbcbitesizegcse"], "levels": ["gcse"]},
    "savemyexams": {"name": "Save My Exams", "handles": ["savemyexams"], "levels": ["gcse", "alevel"]},
    "tutor2u": {"name": "tutor2u", "handles": ["tutor2u-official"], "levels": ["gcse", "alevel"]},
    "craigndave": {"name": "Craig'n'Dave", "handles": ["craigndave"], "levels": ["ks3", "gcse", "alevel"]},
    "corbett": {"name": "Corbettmaths", "handles": ["corbettmaths"], "levels": ["ks3", "gcse"]},
    "mrbruff": {"name": "Mr Bruff", "handles": ["mrbruff"], "levels": ["gcse", "alevel"]},
    "allery": {"name": "Allery Chemistry", "handles": ["allerychemistry"], "levels": ["gcse", "alevel"]},
    "khan": {"name": "Khan Academy", "handles": ["khanacademy"], "levels": ["ks3", "gcse", "alevel", "uni"]},
    "crashcourse": {"name": "CrashCourse", "handles": ["crashcourse"], "levels": ["gcse", "alevel", "uni"]},
    "teded": {"name": "TED-Ed", "handles": ["teded"], "levels": ["ks3", "gcse", "alevel", "uni"]},
    "profdave": {"name": "Professor Dave Explains", "handles": ["professordaveexplains"], "levels": ["alevel", "uni"]},
    "orgchem": {"name": "The Organic Chemistry Tutor", "handles": ["theorganicchemistrytutor"],
                "levels": ["alevel", "uni"]},
    "computerphile": {"name": "Computerphile", "handles": ["computerphile"], "levels": ["alevel", "uni"]},
    "3b1b": {"name": "3Blue1Brown", "handles": ["3blue1brown"], "levels": ["alevel", "uni"]},
    "freecodecamp": {"name": "freeCodeCamp", "handles": ["freecodecamp"], "levels": ["alevel", "uni"]},
    # Short, visual coding videos for beginners. Handle checked with YouTube's own oEmbed on 23 Dec 2026.
    "brocode": {"name": "Bro Code", "handles": ["brocodez"], "levels": ["ks3", "gcse", "alevel", "uni"]},
    "mitocw": {"name": "MIT OpenCourseWare", "handles": ["mitocw"], "levels": ["uni"]},
    # Spreadsheets and office skills. Handles checked with YouTube's own oEmbed on 29 Dec 2026.
    "stratvert": {"name": "Kevin Stratvert", "handles": ["kevinstratvert"], "levels": ["ks3", "gcse", "alevel", "uni"]},
    "techteachers": {"name": "Technology for Teachers and Students", "handles": ["techteachersandstudents"],
                     "levels": ["ks3", "gcse", "alevel", "uni"]},
    "simonsezit": {"name": "Simon Sez IT", "handles": ["simonsezit"], "levels": ["gcse", "alevel", "uni"]},
    "learnfree": {"name": "LearnFree", "handles": ["learnfree_skills"], "levels": ["ks3", "gcse", "alevel", "uni"]},
}
LEVEL_WORDS = {"ks3": "KS3", "gcse": "GCSE", "alevel": "A-level", "uni": "university"}
STRETCH_LEVEL = {"ks3": "gcse", "gcse": "alevel", "alevel": "uni", "uni": "alevel"}

CHECK_HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; RevisionToolLinkCheck/1.0)"}


class FileProblem(Exception):
    """An upload we can't use. The message is safe to show to the user."""


class AIBusyError(Exception):
    """The free AI limit was hit. The message is safe to show to the user."""


class AIUsedUpError(AIBusyError):
    """The whole day's allowance has gone, so waiting a minute won't help."""


# ---------------------------------------------------------------- visitors

@app.before_request
def block_other_sites():
    """Browsers say where a form came from. Refuse forms sent from another website
    (so a trick page can't sign you out or erase your history)."""
    if request.method == "POST" and request.headers.get("Sec-Fetch-Site") == "cross-site":
        abort(403)


# Pages you can only open once you've signed in, or picked "Try without an account" on the welcome screen.
# A paper or quiz you're in the middle of isn't here: opening the site again in another tab mustn't
# stop you handing it in. (Nobody else can open those anyway.)
INSIDE = ("/plan", "/exam-papers", "/progress", "/history", "/leaderboard")


@app.before_request
def welcome_first():
    if request.method == "GET" and request.path.startswith(INSIDE) and accounts.locked_out():
        return redirect("/?first=1", code=303)


@app.before_request
def ensure_visitor():
    """Give every browser its own private id, so visitors never see each other's data."""
    if "uid" not in session:
        session.permanent = True
        session["uid"] = secrets.token_hex(16)
        if not using_postgres():   # only an old laptop file can have notes with no owner
            claim_unowned_data(session["uid"])


def current_user():
    return session.get("uid")


def claim_unowned_data(uid):
    """Notes and quizzes saved before ids existed belong to the first visitor (you, on your laptop)."""
    db = get_db()
    for table in ("notes", "quiz_attempts", "quizzes"):
        db.execute(f"UPDATE {table} SET user_id = ? WHERE user_id IS NULL", (uid,))
    db.commit()
    db.close()


@app.context_processor
def inject_settings():
    """Make the year group and quiz options available on every page."""
    level = session.get("level")
    return {
        "levels": LEVELS,
        "current_level": level,
        "level_label": LEVELS.get(level),
        "styles": STYLES,
        "current_style": current_style(),
        "question_counts": QUESTION_COUNTS,
        "difficulties": DIFFICULTIES,
        "online_demo": os.getenv("RENDER") == "true",
        "locked": accounts.locked_out(),        # still on the welcome screen, so there's no menu yet
        "data_kept": using_postgres(),   # saved in Neon, so it lasts when the demo sleeps
        **accounts.template_values(),    # who's signed in, for the badge at the top
    }


def current_style():
    style = session.get("style", "mix")
    return style if style in STYLES else "mix"


@app.template_filter("code")
def inline_code(text):
    """The AI writes code in `backticks`: show it as code. Everything else is escaped first,
    so this is safe to use on AI text."""
    safe = str(escape(text or ""))
    safe = re.sub(r"(\d+)⁄(\d+)", r'<span class="frac"><span>\1</span><span class="sr-only"> over </span><span>\2</span></span>', safe)   # 3⁄4 stacked, in maths papers
    return Markup(re.sub(r"`([^`\n]+)`", r"<code>\1</code>", safe))


app.template_filter("picture")(pictures.draw)      # tables, charts and shapes in exam papers
app.template_filter("in_time")(exam.in_time)
app.template_filter("room")(exam.room)
app.template_filter("how_marked")(exam.how_marked)


@app.template_global()
def full_papers_a_day():
    """The live site's limit, shown next to the choices so it's never a surprise. 0 on your own laptop."""
    return exam.PAPERS_A_DAY if ONLINE else 0


@app.template_filter("slug")
def slug(name):
    """Turn a topic name into a link anchor, e.g. 'SQL Joins' -> 'sql-joins'."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ---------------------------------------------------------------- database

# Saving and loading lives in database.py: SQLite on the laptop, Postgres (Neon) on Render.
app.teardown_appcontext(close_open_dbs)
print("Recall Rush is saving to " + ("the Neon (Postgres) database" if using_postgres() else DATABASE), flush=True)


def get_note(note_id):
    """Fetch one saved set of revision notes, only if it belongs to this visitor."""
    if not note_id:
        return None
    db = get_db()
    note = db.execute(
        "SELECT * FROM notes WHERE id = ? AND user_id = ?", (note_id, current_user())
    ).fetchone()
    db.close()
    return note


# ---------------------------------------------------------------- topics

def get_topic_list(revision_html):
    """Find every 'Topic: ...' heading in the notes and return the names."""
    found = re.findall(
        r"<h2[^>]*>\s*Topic:\s*(.*?)\s*</h2>", revision_html, re.IGNORECASE | re.DOTALL
    )
    topics = []
    for raw in found:
        # Remove any tags like <strong> and turn &amp; back into &
        name = html.unescape(re.sub(r"<[^>]+>", "", raw)).strip(" *")
        if name and name not in topics:
            topics.append(name)
    return topics


def topic_text(revision_html, topic):
    """Only this topic's part of the notes, as plain text ("" if it isn't in them)."""
    for part in re.split(r"(?=<h2[^>]*>)", revision_html):
        if topic in get_topic_list(part):
            return notes_as_text(part).strip()
    return ""


class NotesCleaner(HTMLParser):
    """Keeps the few tags revision notes need and shows anything else as ordinary text. So notes
    about HTML can say <h1> without breaking the page, and nobody can hide a script in a file."""
    KEEP = {"h2", "h3", "h4", "p", "ul", "ol", "li", "strong", "em", "code", "pre", "br", "hr", "blockquote",
            "table", "thead", "tbody", "tr", "th", "td"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []

    def handle_starttag(self, tag, attrs):
        self.out.append(f"<{tag}>" if tag in self.KEEP else html.escape(self.get_starttag_text() or "", quote=False))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        self.out.append(f"</{tag}>" if tag in self.KEEP else f"&lt;/{html.escape(tag)}&gt;")

    def handle_data(self, data):
        self.out.append(data.replace("<", "&lt;").replace(">", "&gt;"))

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")

    def handle_comment(self, data):
        self.out.append(html.escape(f"<!--{data}-->", quote=False))

    def handle_decl(self, decl):
        self.out.append(html.escape(f"<!{decl}>", quote=False))

    def handle_pi(self, data):
        self.out.append(html.escape(f"<?{data}>", quote=False))


def clean_notes(notes_html):
    cleaner = NotesCleaner()
    cleaner.feed(notes_html)
    cleaner.close()
    return "".join(cleaner.out)


def notes_to_html(text):
    """Turn the AI's notes (## headings, **bold**, - bullets) into HTML. Any HTML the AI writes is
    shown as text, and links and pictures are left as they are: Ellie adds her own checked links."""
    md = markdown.Markdown(extensions=["tables"])
    md.preprocessors.deregister("html_block")
    for name in ("html", "link", "image_link", "image_reference", "reference", "short_reference",
                 "short_image_ref", "autolink", "automail"):
        md.inlinePatterns.deregister(name, strict=False)
    return clean_notes(md.convert(text))


def notes_as_text(revision_html):
    """The revision notes as plain text (shorter than the original upload)."""
    return html.unescape(re.sub(r"<[^>]+>", " ", revision_html))


def name_topics(topics, fallback):
    """Build a short label for history, e.g. 'CSV Files, SQL Joins +2 more'."""
    if not topics:
        return fallback
    label = ", ".join(topics[:3])
    if len(topics) > 3:
        label += f" +{len(topics) - 3} more"
    return label


def match_topic(name, topics):
    """Line the AI's topic tag up with the real topic names, ignoring case."""
    name = name.strip(" *")
    for topic in topics:
        if topic.lower() == name.lower():
            return topic
    return name


def topic_breakdown(results):
    """Score each topic in one quiz, weakest first."""
    stats = {}
    for r in results:
        if not r.get("topic"):
            continue
        s = stats.setdefault(r["topic"], {"topic": r["topic"], "correct": 0, "total": 0})
        s["total"] += 1
        if r["is_correct"]:
            s["correct"] += 1

    rows = list(stats.values())
    for s in rows:
        s["percentage"] = round(s["correct"] / s["total"] * 100)
        s["weak"] = s["percentage"] < WEAK_THRESHOLD
    rows.sort(key=lambda s: (s["percentage"], s["topic"]))
    return rows


def get_topic_progress():
    """Every topic this visitor has been quizzed on, across all quizzes."""
    db = get_db()
    rows = db.execute(
        "SELECT qr.topic AS topic, "
        "SUM(qr.is_correct) AS correct, "
        "COUNT(*) AS total, "
        "MAX(qa.note_id) AS note_id "
        "FROM question_results qr "
        "JOIN quiz_attempts qa ON qa.id = qr.attempt_id "
        "WHERE qa.user_id = ? AND qr.topic IS NOT NULL AND qr.topic != '' "
        "AND qa.taken_at > COALESCE((SELECT reset_at FROM progress_resets WHERE user_id = qa.user_id), '') "
        "GROUP BY qr.topic",
        (current_user(),),
    ).fetchall()
    db.close()

    progress = []
    for row in rows:
        percentage = round(row["correct"] / row["total"] * 100)
        progress.append({
            "topic": row["topic"],
            "correct": row["correct"],
            "total": row["total"],
            "percentage": percentage,
            "note_id": row["note_id"],
            "weak": row["total"] >= MIN_ANSWERS and percentage < WEAK_THRESHOLD,
            "needs_more": row["total"] < MIN_ANSWERS,
        })
    # Weak topics first, then the rest from lowest score to highest
    progress.sort(key=lambda t: (not t["weak"], t["percentage"], t["topic"]))
    return progress


# ---------------------------------------------------------------- AI calls

def retry_wait(response):
    """How many seconds the AI service asked us to wait, if it said."""
    header = response.headers.get("retry-after")
    if header:
        try:
            return float(header)
        except ValueError:
            pass
    match = re.search(r"try again in (?:(\d+)m)?([\d.]+)s", response.text)
    if match:
        return int(match.group(1) or 0) * 60 + float(match.group(2))
    return None


def call_ai(system, user, max_tokens, model=MODEL, reasoning="low", retries=1):
    """Send one request to the AI and return its reply text.

    If the free limit is hit and the wait is short, wait and try once more.
    """
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
    }
    if model.startswith("openai/gpt-oss") and reasoning:
        payload["reasoning_effort"] = reasoning  # less "thinking" = fewer tokens used
    headers = {"Authorization": f"Bearer {API_KEY}"}

    for attempt in range(retries + 1):
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        if response.status_code == 429 and attempt < retries:
            wait = retry_wait(response)
            if wait is not None and wait <= 30:
                time.sleep(wait + 0.5)
                continue
        if response.status_code in (413, 429):
            if "per day" in response.text:
                raise AIUsedUpError(
                    "Ellie is taking a short break. She'll be back soon, within 24 hours at most. "
                    "Your saved notes and history still work."
                )
            raise AIBusyError("Ellie is busy right now. Wait about a minute, then try again.")
        response.raise_for_status()
        return response.json()["choices"][0]["message"].get("content") or ""
    return ""


def call_helper(system, user, max_tokens):
    """Small jobs (tips, links) use the helper model, so they don't eat the main model's limit."""
    try:
        return call_ai(system, user, max_tokens, model=HELPER_MODEL, retries=0)
    except Exception:
        return call_ai(system, user, max_tokens, model=MODEL, retries=0)


def ask_either(system, user, max_tokens, first=MODEL, reasoning="low"):
    """Exam practice is big, and each model has its own limit: if one is busy, ask the other."""
    second = HELPER_MODEL if first == MODEL else MODEL
    try:
        return call_ai(system, user, max_tokens, model=first, reasoning=reasoning, retries=0)
    except Exception as err:
        try:
            return call_ai(system, user, max_tokens, model=second, reasoning=reasoning, retries=0)
        except AIUsedUpError:
            raise err      # if the first is only busy for a minute, that's the better news


def ask_big(system, user, max_tokens):
    """Checking needs the bigger model, thinking harder, so wait for it if it's busy.
    Only use the smaller one if the bigger one is used up for the day."""
    try:
        return call_ai(system, user, max_tokens, model=HELPER_MODEL, reasoning="medium", retries=0)
    except AIUsedUpError:
        return call_ai(system, user, max_tokens, model=MODEL, reasoning="medium", retries=0)


def friendly_error(err):
    """Turn any error into a sentence that is safe to show."""
    if isinstance(err, AIBusyError):
        return str(err)
    if isinstance(err, requests.exceptions.HTTPError):
        return f"The AI service had a problem (error {err.response.status_code}). Please try again."
    if isinstance(err, requests.exceptions.RequestException):
        return "Couldn't reach the AI service. Check your internet connection and try again."
    if isinstance(err, FileProblem):
        return str(err)
    print(f"Unexpected problem: {type(err).__name__}: {err}", flush=True)   # the details are for the log only
    return "Something went wrong on our side. Please try again in a moment."


def get_revision_material(text):
    """Send the notes to the AI and return the revision material."""
    instructions = (
        "Rewrite the notes below as simple revision notes.\n\n"
        "First, identify the main topics covered in the notes. "
        "If there is only one topic, treat everything as one topic. "
        "If there are multiple distinct topics, split them up.\n\n"
        "Rules you must follow:\n"
        "- Write for someone aged 15 who has never studied this topic before.\n"
        "- Use short, everyday words. If you must use a technical word, "
        "explain it in the same sentence.\n"
        "- Keep every sentence under 20 words.\n"
        "- Never use tables. Never use the | character.\n"
        "- Leave a blank line between a heading and the text under it.\n\n"
        "For EACH topic, use exactly this structure:\n\n"
        "## Topic: [Name of the topic]\n\n"
        "### Summary\n\n"
        "One paragraph of four to six sentences. Explain what this topic "
        "is about, why it matters, and where it fits into the bigger picture.\n\n"
        "### Key Points\n\n"
        "Six to ten bullet points. One idea per bullet. Each bullet "
        "should be one to two sentences.\n\n"
        "### Key Words\n\n"
        "Four to eight bullet points. Write each one as "
        "**the word** followed by a dash and a plain English meaning.\n\n"
        "If there is only one topic, still use the same structure above "
        "with one ## Topic heading.\n\n"
        "Here are the notes:\n\n"
    )
    system = (
        "You are a revision assistant. You write short, simple notes "
        "that are easy to read. You never pad your answers."
    )
    return call_ai(system, instructions + text[:MAX_CHARS], 3000)


def get_quiz_questions(text, topics, num_questions, difficulty):
    """Send the notes to the AI and return multiple-choice questions."""
    if topics:
        topic_rule = (
            "- The notes cover these topics: " + "; ".join(topics) + ". "
            "Spread the questions across the topics.\n"
            "- After the explanation, write TOPIC: followed by the one topic "
            "name from that list that the question tests, copied exactly.\n"
        )
    else:
        topic_rule = (
            "- After the explanation, write TOPIC: followed by a short name "
            "(two to four words) for what the question tests.\n"
        )

    instructions = (
        "You are a quiz maker. Read the notes below and create "
        f"exactly {num_questions} multiple-choice questions to test the reader.\n\n"
        f"Difficulty: {DIFFICULTY_RULES[difficulty]}\n\n"
        "Rules:\n"
        "- Write four options labelled A, B, C and D.\n"
        "- Only one option should be correct.\n"
        "- Keep the language simple.\n"
        "- After the answer, write a one to two sentence explanation "
        "of why the correct answer is right.\n"
        + topic_rule +
        "- Last, write HINT: a friendly nudge of under 12 words that helps the "
        "reader think. The hint must never give away, name or point to the "
        "correct option.\n"
        "\nYou must reply using EXACTLY this format for every question, "
        "numbered Q1, Q2 and so on, with no extra text before or after:\n\n"
        "Q1: What is the question?\n"
        "A) First option\n"
        "B) Second option\n"
        "C) Third option\n"
        "D) Fourth option\n"
        "ANSWER: B\n"
        "EXPLANATION: This is correct because...\n"
        "TOPIC: Name of the topic\n"
        "HINT: Think about what happens to...\n\n"
        "Here are the notes:\n\n"
    )
    system = "You write short, clear quiz questions. Follow the format exactly."
    # Room for each question (the hint adds about 20 tokens), kept small enough
    # to fit the free per-minute limit
    return call_ai(system, instructions + text[:MAX_CHARS], 600 + 190 * num_questions)


QUESTION_LINE = re.compile(r"^\**\s*Q(\d+)\s*[:.)]\s*\**\s*(.+)$", re.IGNORECASE)
OPTION_LINE = re.compile(r"^[-*\s]*\(?([A-D])\**\s*[).:]\**\s*(.+)$")


def parse_quiz(raw_text, topics, limit=None):
    """Turn the AI's quiz text into a list of question dictionaries."""
    questions = []
    current = None

    for line in raw_text.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        question = QUESTION_LINE.match(line)
        option = OPTION_LINE.match(line)
        if question:
            if current:
                questions.append(current)
            current = {
                "question": question.group(2).strip(" *"),
                "options": [],
                "answer": "",
                "explanation": "",
                "topic": "",
                "hint": "",
            }
        elif current and option:
            current["options"].append(f"{option.group(1)}) {option.group(2).strip(' *')}")
        elif current and line.upper().lstrip("* ").startswith("ANSWER:"):
            letter = re.search(r"\b([A-D])\b", line.split(":", 1)[1].upper())
            current["answer"] = letter.group(1) if letter else ""
        elif current and line.upper().lstrip("* ").startswith("EXPLANATION:"):
            current["explanation"] = line.split(":", 1)[1].strip(" *")
        elif current and line.upper().lstrip("* ").startswith("TOPIC:"):
            current["topic"] = match_topic(line.split(":", 1)[1], topics)
        elif current and line.upper().lstrip("* ").startswith("HINT:"):
            current["hint"] = line.split(":", 1)[1].strip(" *")[:140]

    if current:
        questions.append(current)

    # Keep only complete questions whose answer is one of the options
    valid = [
        q for q in questions
        if q["question"] and len(q["options"]) >= 2
        and q["answer"] in [o[0] for o in q["options"]]
    ]
    return valid[:limit] if limit else valid


# ---------------------------------------------------------------- quiz settings

def recent_attempts(note_id, count):
    db = get_db()
    rows = db.execute(
        "SELECT score, total, difficulty FROM quiz_attempts "
        "WHERE note_id = ? AND user_id = ? AND exam_id IS NULL ORDER BY id DESC LIMIT ?",
        (note_id, current_user(), count),
    ).fetchall()
    db.close()
    return rows


def level_up(note_id):
    """If the last 3 quizzes on these notes were all perfect at the same level,
    return (that level, the next level). Otherwise None."""
    rows = recent_attempts(note_id, LEVEL_UP_STREAK)
    if len(rows) < LEVEL_UP_STREAK:
        return None
    level = rows[0]["difficulty"]
    same_level = all(r["difficulty"] == level for r in rows)
    all_perfect = all(r["score"] == r["total"] for r in rows)
    if same_level and all_perfect and level in NEXT_DIFFICULTY:
        return level, NEXT_DIFFICULTY[level]
    return None


def quiz_setup_for(note_id):
    """Settings for the quiz setup popup: last choices, plus any suggested level."""
    if not note_id:
        return None
    db = get_db()
    last = db.execute(
        "SELECT num_questions, difficulty FROM quizzes "
        "WHERE note_id = ? AND user_id = ? ORDER BY id DESC LIMIT 1",
        (note_id, current_user()),
    ).fetchone()
    db.close()
    up = level_up(note_id)
    return {
        "note_id": note_id,
        "count": last["num_questions"] if last else 5,
        "difficulty": last["difficulty"] if last else "medium",
        "suggested": up[1] if up else None,
    }


# ---------------------------------------------------------------- website links

def on_site(url, site_id):
    """True if a web address really points at the approved site."""
    try:
        parts = urlparse(url)
    except ValueError:
        return False
    site = SITES[site_id]
    host = (parts.hostname or "").lower()
    if parts.scheme != "https" or not host:
        return False
    if not any(host == h or host.endswith("." + h) for h in site["hosts"]):
        return False
    return not site.get("path") or parts.path.startswith(site["path"])


# Words that describe a search or a website rather than a topic
GENERIC_WORDS = {
    "lesson", "lessons", "video", "videos", "tutorial", "guide", "explained", "learn", "learning",
    "ks3", "gcse", "level", "btec", "university", "year", "school", "subject",
    "computing", "computer", "science", "geography", "biology", "chemistry", "physics", "maths",
    "math", "mathematics", "history", "english", "economics", "business", "psychology", "sociology",
}


STOP_WORDS = {
    "about", "and", "for", "from", "into", "the", "with", "what", "how", "why", "when",
    "overview", "introduction", "intro", "basics", "topic", "topics", "real", "world",
    "impact", "using", "your", "revision", "notes", "part", "key", "ideas",
}


def topic_keywords(*texts):
    """Important words from a topic name, used to check a page is really about it."""
    words = set()
    for text in texts:
        for word in re.findall(r"[a-zA-Z]{3,}", text or ""):
            if len(word) == 3 and not word.isupper():
                continue  # keep short words only if they are acronyms like CSV or DNA
            if word.lower() not in STOP_WORDS:
                words.add(word.lower()[:5])  # first 5 letters, so 'joins' matches 'join'
    return words


def search_keywords(topic, phrase):
    """Words a page title must share with the topic. All words of the topic name count;
    words from the search phrase only count if they are about the topic itself, not the
    subject, the level, or a website's name (e.g. 'Internet Geography')."""
    generic = {w[:5] for w in GENERIC_WORDS}
    for name in [s["name"] for s in SITES.values()] + [c["name"] for c in CHANNELS.values()]:
        generic |= topic_keywords(name)
    return topic_keywords(topic) | (topic_keywords(phrase) - generic)


def name_keywords(topic):
    """The words that make a topic what it is. 'Data' on its own is in too many titles to count."""
    words = topic_keywords(topic)
    return (words - {"data"}) or words


def page_title(page_html):
    """The text inside a page's <title> tag, in lower case."""
    match = re.search(r"<title[^>]*>(.*?)</title>", page_html, re.IGNORECASE | re.DOTALL)
    return html.unescape(match.group(1)).strip().lower() if match else ""


def check_page(url, site_id, keywords=None, known_title=""):
    """Visit a page. Return its final address if it is a working page on the trusted site
    that is about the topic, otherwise None.
    known_title is the title the search engine saw, used when the page's own title is no help."""
    if not url or not on_site(url, site_id):
        return None
    try:
        with requests.get(url, headers=CHECK_HEADERS, timeout=6,
                          allow_redirects=True, stream=True) as response:
            final_url = response.url
            if response.status_code != 200 or not on_site(final_url, site_id):
                return None  # missing page, or it redirected somewhere else
            start = response.raw.read(40000, decode_content=True).decode("utf-8", "ignore")
    except (requests.RequestException, ValueError):
        return None
    title = page_title(start)
    if re.search(r"not found|404|error|oops|no longer available", title):
        return None  # some sites show "Page not found" with a normal status
    if SITES[site_id].get("spa"):
        title = ""  # every page downloads with the same title, so only the search title counts
    if keywords and not any(k in title or k in known_title.lower() for k in keywords):
        return None  # not about this topic
    return final_url


def site_for(url, level):
    """Which trusted website (for this year group) an address belongs to, or None."""
    for site_id in LEVEL_SITES.get(level, DEFAULT_SITES):
        if on_site(url, site_id):
            return site_id
    return None


def is_topic_page(url):
    """Skip front pages and search pages. We only want pages about one topic."""
    parts = urlparse(url)
    path = parts.path.rstrip("/").lower()
    if not path:
        return False
    if "/search" in path or re.search(r"(^|&)(q|s|query|term|search)=", parts.query.lower()):
        return False
    return True


def web_search(query, domains, max_results=10):
    """Search the web, but only inside the given trusted domains. Returns real pages
    as a list of {"title", "url", "content"}, or None if the search itself failed
    (for example, the month's free searches have run out)."""
    if not SEARCH_KEY or not domains:
        return None
    try:
        response = requests.post(
            SEARCH_URL,
            headers={"Authorization": f"Bearer {SEARCH_KEY}"},
            json={
                "query": query,
                "search_depth": "basic",  # 1 credit per search
                "max_results": max_results,
                "include_domains": domains,
                "include_answer": False,
                "include_raw_content": False,
            },
            timeout=20,
        )
        if response.status_code != 200:
            print(f"Web search failed ({response.status_code}): {response.text[:200]}")
            return None
        return [r for r in response.json().get("results", []) if r.get("url")]
    except (requests.RequestException, ValueError) as err:
        print(f"Web search failed: {err}")
        return None


VIDEO_ID = re.compile(r"(?:youtube\.com/watch\?(?:[^#]*&)?v=|youtu\.be/)([A-Za-z0-9_-]{11})")


def channel_for(author_url, level):
    """Which trusted channel a video belongs to (for this year group), or None.
    author_url comes from YouTube itself, e.g. https://www.youtube.com/@Cognitoedu"""
    path = urlparse(author_url or "").path.strip("/")
    if path.startswith("@"):
        handle = path[1:]
    elif "/" in path:
        handle = path.split("/", 1)[1]  # older addresses: /c/name or /user/name
    else:
        handle = ""
    handle = handle.lower()
    if not handle:
        return None
    for channel_id, channel in CHANNELS.items():
        if level and level not in channel["levels"]:
            continue
        if handle in channel["handles"]:
            return channel_id
    return None


def check_video(url, level, keywords=None):
    """Ask YouTube about a video. Return (address, channel id, title) if it is a real video
    from a trusted channel and is about the topic, otherwise None."""
    match = VIDEO_ID.search(url or "")
    if not match:
        return None  # not a normal video (channel pages, Shorts and playlists are skipped)
    watch = f"https://www.youtube.com/watch?v={match.group(1)}"
    try:
        response = requests.get(OEMBED_URL, params={"url": watch, "format": "json"},
                                headers=CHECK_HEADERS, timeout=6)
        if response.status_code != 200:
            return None  # deleted, private, or never existed
        info = response.json()
    except (requests.RequestException, ValueError):
        return None
    channel = channel_for(info.get("author_url"), level)
    title = info.get("title") or ""
    if not channel:
        return None
    if keywords and not any(k in title.lower() for k in keywords):
        return None
    return watch, channel, title


def make_search_phrases(topics, level):
    """Ask the AI for a good web search for each topic (with the school subject in it),
    plus a wider one to try if the first finds too little, and the trusted YouTube
    channels most likely to teach it. Returns {topic: (search, wider search, [channel names])}."""
    phrases = {t: (t, t, []) for t in topics}
    channels = {c["name"].lower(): c["name"] for c in CHANNELS.values() if not level or level in c["levels"]}
    level_text = LEVELS.get(level, "a general learner")
    instructions = (
        f"A learner at this level: {level_text}, is revising these topics:\n"
        + "\n".join(f"- {t}" for t in topics)
        + "\n\nFor each topic write:\n"
        "- SEARCH: a short web search (3 to 7 words) that finds a lesson on exactly this topic. "
        "Include the school subject, for example: evapotranspiration water cycle geography\n"
        "- BROADER: a wider search for the bigger topic it belongs to, for example: water cycle geography\n"
        "- CHANNELS: the 2 YouTube channels from this list most likely to teach it, best first, "
        "with a comma between them, or NONE if none of them teach the subject: "
        + "; ".join(channels.values()) + "\n\n"
        "Reply using EXACTLY this format, one line per topic, with no other text:\n"
        "TOPIC: topic name copied exactly | SEARCH: search words | BROADER: search words | CHANNELS: name, name\n"
    )
    try:
        raw = call_helper("You write web searches for revision topics. Follow the format exactly.",
                          instructions, 1200)
    except Exception:
        return phrases  # fall back to searching for the topic name
    for line in raw.splitlines():
        parts = [part.strip() for part in line.split("|")]
        if len(parts) < 2 or not parts[0].upper().startswith("TOPIC:"):
            continue
        topic = match_topic(parts[0].split(":", 1)[1], topics)
        if topic not in phrases:
            continue
        found = {}
        for part in parts[1:]:
            key, _, value = part.partition(":")
            if value.strip():
                found[key.strip().upper()] = value.strip(" *")
        search = found.get("SEARCH") or topic
        picked = [channels[c.strip(" .").lower()] for c in found.get("CHANNELS", "").split(",")
                  if c.strip(" .").lower() in channels]
        phrases[topic] = (search, found.get("BROADER") or search, picked[:2])
    return phrases


def search_and_check(topic, phrase, level):
    """Search trusted websites and YouTube for one topic, then check every result.
    Returns (links that passed, best first, one per website or channel; True if a search failed)."""
    site_ids = LEVEL_SITES.get(level, DEFAULT_SITES)
    domains = sorted({host for sid in site_ids for host in SITES[sid]["hosts"]})
    query = f"{phrase} {LEVEL_WORDS.get(level, '')}".strip()
    pages = web_search(query, domains, 10)
    videos = web_search(f"{query} video", ["youtube.com"], 15)
    failed = pages is None or videos is None
    results = (pages or []) + (videos or [])
    keywords = search_keywords(topic, phrase)

    jobs, seen = [], set()
    for r in results:
        if r["url"] in seen:
            continue
        seen.add(r["url"])
        if VIDEO_ID.search(r["url"]):
            jobs.append((r, None))
        else:
            site_id = site_for(r["url"], level)
            if site_id and is_topic_page(r["url"]):
                jobs.append((r, site_id))

    def run(job):
        r, site_id = job
        if site_id is None:
            found = check_video(r["url"], level, keywords)
            if found:
                url, channel, title = found
                return {"site_id": "yt:" + channel, "url": url, "kind": "video", "title": title}
            return None
        url = check_page(r["url"], site_id, keywords, r.get("title") or "")
        if url:
            return {"site_id": site_id, "url": url, "kind": "page", "title": (r.get("title") or "").strip()}
        return None

    with ThreadPoolExecutor(max_workers=10) as pool:
        checked = [link for link in pool.map(run, jobs) if link]
    names = name_keywords(topic)   # videos that name the topic itself go before looser matches
    checked.sort(key=lambda l: l["kind"] == "video" and not any(k in l["title"].lower() for k in names))
    links, used = [], set()
    for link in checked:  # results arrive best first
        if link["site_id"] not in used:
            used.add(link["site_id"])
            links.append(link)
    return links, failed


def find_videos(topic, phrase, channels, level):
    """A second look for a topic with no video. The first search covers all of YouTube, so trusted
    channels can be crowded out. This one searches for them by name. The checks are the same,
    and the video's title must name the topic itself."""
    queries = [f"{topic} {channel}" for channel in channels] or [f"{phrase} explained"]
    links, used, seen = [], set(), set()
    for query in queries:
        urls = [r["url"] for r in web_search(query, ["youtube.com"], 15) or [] if r["url"] not in seen]
        seen.update(urls)
        with ThreadPoolExecutor(max_workers=10) as pool:
            for found in pool.map(lambda url: check_video(url, level, name_keywords(topic)), urls):
                if found and found[1] not in used:
                    url, channel, title = found
                    used.add(channel)
                    links.append({"site_id": "yt:" + channel, "url": url, "kind": "video", "title": title})
        if len(links) >= 2:
            break
    return links


def link_info(site_id):
    """Display name and type (explain, video or practice) for a saved link."""
    if site_id.startswith("yt:") and site_id[3:] in CHANNELS:
        return CHANNELS[site_id[3:]]["name"], "video"
    if site_id in SITES:
        return SITES[site_id]["name"], SITES[site_id]["type"]
    return None, None


def get_links(note_id, topics, level, allow_ai=True):
    """Checked links for each topic (the 'pool'), reusing saved ones when we have them.
    choose_links() then picks which of them to show."""
    if not note_id or not topics:
        return {}
    level_key = level or "none"

    db = get_db()
    # Links saved under older rules (guessed searches, unchecked pages): drop them.
    db.execute("DELETE FROM topic_links WHERE url IS NULL OR version IS NULL OR version < ?",
               (LINKS_VERSION,))
    db.commit()
    rows = db.execute(
        "SELECT topic, site_id, url, kind, title FROM topic_links "
        "WHERE note_id = ? AND level = ? ORDER BY id",
        (note_id, level_key),
    ).fetchall()
    db.close()
    saved = {}
    for row in rows:
        saved.setdefault(row["topic"], []).append(dict(row))

    missing = [t for t in topics if t not in saved]
    if missing and allow_ai and SEARCH_KEY:
        phrases = make_search_phrases(missing, level)
        with ThreadPoolExecutor(max_workers=5) as pool:
            results = dict(zip(missing, pool.map(
                lambda t: search_and_check(t, phrases[t][0], level), missing)))
        found = {t: results[t][0] for t in missing}
        failed = {t for t in missing if results[t][1]}

        # Found too little? Try one wider search (e.g. "water cycle" for "evapotranspiration")
        thin = [t for t in missing if t not in failed and len(found[t]) < 3
                and phrases[t][1].lower() != phrases[t][0].lower()]
        if thin:
            with ThreadPoolExecutor(max_workers=5) as pool:
                extra = dict(zip(thin, pool.map(
                    lambda t: search_and_check(t, phrases[t][1], level), thin)))
            for topic in thin:
                used = {link["site_id"] for link in found[topic]}
                found[topic] += [link for link in extra[topic][0] if link["site_id"] not in used]
                if extra[topic][1]:
                    failed.add(topic)

        # Still almost nothing? Look one level up (KS3 -> GCSE, and so on): a slightly
        # harder page beats no page. Only for topics with 0 or 1 links, to save searches.
        stretch = STRETCH_LEVEL.get(level)
        very_thin = [t for t in missing if t not in failed and len(found[t]) < 2] if stretch else []
        if very_thin:
            with ThreadPoolExecutor(max_workers=5) as pool:
                extra = dict(zip(very_thin, pool.map(
                    lambda t: search_and_check(t, phrases[t][0], stretch), very_thin)))
            for topic in very_thin:
                used = {link["site_id"] for link in found[topic]}
                found[topic] += [link for link in extra[topic][0] if link["site_id"] not in used]

        # Plenty of pages but no video? Look again, inside the channels we trust.
        no_video = [t for t in missing if t not in failed and not any(l["kind"] == "video" for l in found[t])]
        if no_video:
            with ThreadPoolExecutor(max_workers=5) as pool:
                extra = dict(zip(no_video, pool.map(
                    lambda t: find_videos(t, phrases[t][0], phrases[t][2], level), no_video)))
            for topic in no_video:
                found[topic] += extra[topic]

        db = get_db()
        for topic in missing:
            if topic in failed and not found[topic]:
                saved[topic] = []  # search was down: show nothing now, try again next time
                continue
            links = found[topic] or [{"site_id": "", "url": "", "kind": "none", "title": ""}]
            for link in links:  # an empty 'none' row means: searched, nothing passed
                db.execute(
                    "INSERT INTO topic_links "
                    "(note_id, level, topic, site_id, search_term, url, kind, title, version) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (note_id, level_key, topic, link["site_id"], phrases[topic][0], link["url"],
                     link["kind"], link["title"], LINKS_VERSION),
                )
            saved[topic] = links
        db.commit()
        db.close()

    pools = {}
    for topic, links in saved.items():
        for link in links:
            name, kind_type = link_info(link["site_id"] or "")
            if name and link["url"]:
                pools.setdefault(topic, []).append({
                    "name": name, "url": link["url"], "kind": link["kind"],
                    "type": kind_type, "title": link.get("title") or "",
                })
    return pools


def choose_links(pool, weak, style):
    """Pick which links to show: up to 5 for a weak topic, 2 for a strong one,
    with the learner's favourite kind of resource first."""
    quota = QUOTAS[weak][style]
    order = TYPE_ORDER[style]
    total = sum(quota.values())
    chosen = []
    for kind in order:  # fill each kind up to its quota
        for link in pool:
            if len([c for c in chosen if c["type"] == kind]) >= quota.get(kind, 0):
                break
            if link["type"] == kind and link not in chosen:
                chosen.append(link)
    for link in pool:  # still short? top up with anything else that passed
        if len(chosen) >= total:
            break
        if link not in chosen:
            chosen.append(link)
    chosen.sort(key=lambda l: order.index(l["type"]))
    return chosen[:total]


# ---------------------------------------------------------------- tips

def make_tips(results):
    """Ask the AI for one short tip per topic the learner got wrong."""
    wrong_by_topic = {}
    for r in results:
        if r["is_correct"] or not r.get("topic"):
            continue
        options = {o[0]: o for o in r["options"]}
        wrong_by_topic.setdefault(r["topic"], []).append(
            f"Question: {r['question']}\n"
            f"They answered: {options.get(r['user_answer'], r['user_answer'])}\n"
            f"Correct answer: {options.get(r['correct_answer'], r['correct_answer'])}\n"
            f"Why: {r['explanation']}"
        )
    if not wrong_by_topic:
        return {}

    blocks = "\n\n".join(
        f"TOPIC: {topic}\n" + "\n\n".join(items) for topic, items in wrong_by_topic.items()
    )
    instructions = (
        "A learner got these quiz questions wrong. For each topic, write one tip "
        "that helps them avoid the same mistake next time.\n\n"
        "Rules:\n"
        "- One or two sentences, under 40 words.\n"
        "- Speak to the learner as 'you'.\n"
        "- Use short, everyday words.\n"
        "- Point out what they mixed up, then the thing to remember.\n\n"
        "Reply using EXACTLY this format, with no other text:\n\n"
        "TOPIC: Topic name copied exactly\n"
        "TIP: The tip\n\n"
        "Here are the mistakes:\n\n" + blocks
    )
    try:
        raw = call_helper("You are a kind, clear revision coach. Follow the format exactly.", instructions, 800)
    except Exception:
        return {}  # tips are a bonus: the score page still works without them

    tips = {}
    current = None
    names = list(wrong_by_topic)
    for line in raw.splitlines():
        line = line.strip()
        if line.upper().startswith("TOPIC:"):
            current = match_topic(line.split(":", 1)[1], names)
        elif current in wrong_by_topic and line.upper().startswith("TIP:"):
            tips[current] = line.split(":", 1)[1].strip()
    return tips


def add_topic_details(breakdown, links, tips):
    """Attach website links and tips to each row of a topic breakdown."""
    style = current_style()
    for row in breakdown:
        row["links"] = choose_links(links.get(row["topic"], []), row["weak"], style)
        row["tip"] = tips.get(row["topic"], "")
    return breakdown


# ---------------------------------------------------------------- files

def word_text(file):
    """Paragraphs and tables, in the order they appear."""
    document = docx.Document(file.stream)
    lines = []
    for block in document.iter_inner_content():
        if hasattr(block, "rows"):
            lines += table_lines(block)
        else:
            lines.append(block.text)
    return "\n".join(lines)


def table_lines(table):
    """Each row as one line, like: Term: Meaning"""
    lines = []
    for row in table.rows:
        cells = []
        for cell in row.cells:
            text = " ".join(cell.text.split())
            if text and (not cells or cells[-1] != text):   # joined-up cells repeat their text
                cells.append(text)
        if cells:
            lines.append(": ".join(cells))
    return lines


def shape_lines(shapes):
    """Text boxes, tables and groups of shapes on a slide."""
    lines = []
    for shape in shapes:
        if hasattr(shape, "shapes"):          # shapes grouped together
            lines += shape_lines(shape.shapes)
        elif getattr(shape, "has_table", False):
            lines += table_lines(shape.table)
        elif shape.has_text_frame:
            lines += [p.text for p in shape.text_frame.paragraphs if p.text.strip()]
    return lines


def slides_text(file):
    lines = []
    for number, slide in enumerate(Presentation(file.stream).slides, start=1):
        words = shape_lines(slide.shapes)
        if words:       # a slide with only pictures has nothing to read
            lines += [f"--- Slide {number} ---", *words]
    return "\n".join(lines)


def pdf_text(file):
    pages, size = [], 0
    with pdfplumber.open(file.stream) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            page.close()              # give the memory back before the next page
            pages.append(text)
            size += len(text)
            if size > MAX_CHARS:      # that's already more than the AI can take
                break
    return "\n".join(pages)


def plain_text(file):
    data = file.read()
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):       # Notepad's "Unicode" files
        return data.decode("utf-16", errors="ignore")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="ignore")   # older Windows files


READERS = {".txt": plain_text, ".docx": word_text, ".pptx": slides_text, ".pdf": pdf_text}


def extract_text(file):
    """Pull plain text out of an uploaded file, or say clearly why we can't."""
    ending = os.path.splitext(file.filename.lower())[1]
    if ending in (".doc", ".ppt"):
        raise FileProblem(f"That's an older {'Word' if ending == '.doc' else 'PowerPoint'} file. "
                          f"Open it, choose Save As, pick {ending}x, then upload that.")
    if ending not in READERS:
        raise FileProblem("Ellie can't read that type of file. Please use a PDF, PowerPoint (.pptx), Word (.docx) or text (.txt) file.")
    try:
        text = READERS[ending](file)
    except Exception as err:
        print(f"Couldn't read a {ending} file: {type(err).__name__}: {err}", flush=True)
        if "password" in repr(err).lower():
            raise FileProblem("That file is locked with a password. Save a copy without one, then try again.")
        raise FileProblem("Ellie couldn't open that file. It may be damaged or locked with a password. "
                          "Try saving it again, or paste the text instead.")
    if not text.strip():
        raise FileProblem("Ellie couldn't find any words in that file. If it's a scan or just pictures, try typing or pasting the text instead.")
    return text


# ---------------------------------------------------------------- pages

@app.route("/")
def index():
    if accounts.needs_welcome():
        return render_template("welcome.html", welcome=True, subjects=SUBJECTS.values())
    db = get_db()
    mine = rewards.summary(db, current_user())
    db.close()
    return render_template("index.html", mine=mine, tip=plan.tip_of_the_day())


# The browser-tab icon: a simpler Ellie with chunky features, so she still reads at 16 px
FAVICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 5 240 240">'
    '<ellipse cx="52" cy="112" rx="48" ry="56" transform="rotate(-14 52 112)" fill="#7FA6F5"/>'
    '<ellipse cx="188" cy="112" rx="48" ry="56" transform="rotate(14 188 112)" fill="#7FA6F5"/>'
    '<path d="M210 84 L186 118 H200 L193 144 L218 106 H204 L211 84 Z" fill="#FF9F1C" '
    'stroke="#FF9F1C" stroke-width="8" stroke-linejoin="round"/>'
    '<circle cx="120" cy="108" r="66" fill="#7FA6F5"/>'
    '<path d="M120 124 C120 170 130 196 156 188" fill="none" stroke="#6390EE" stroke-width="40" stroke-linecap="round"/>'
    '<path d="M120 124 C120 170 130 196 156 188" fill="none" stroke="#7FA6F5" stroke-width="32" stroke-linecap="round"/>'
    '<circle cx="98" cy="102" r="12" fill="#172036"/><circle cx="142" cy="102" r="12" fill="#172036"/>'
    '<circle cx="102" cy="97" r="4" fill="#FFFFFF"/><circle cx="146" cy="97" r="4" fill="#FFFFFF"/>'
    '</svg>'
)


@app.template_filter("when")
def when(stamp):
    """2026-12-24T20:22:11 -> 24 Dec 2026, 8:22pm (the same style on every page)."""
    try:
        moment = datetime.fromisoformat(str(stamp))
    except ValueError:
        return str(stamp)[:16].replace("T", " at ")
    if rewards.UK:       # saved in the server's own time (UTC online): show UK time, summer too
        moment = moment.astimezone(rewards.UK)
    return f"{moment.day} {moment:%b %Y}, {moment.hour % 12 or 12}:{moment:%M}{'am' if moment.hour < 12 else 'pm'}"


@app.route("/favicon.svg")
def favicon():
    response = make_response(FAVICON_SVG)
    response.headers["Content-Type"] = "image/svg+xml"
    response.headers["Cache-Control"] = "public, max-age=86400"
    return response


@app.route("/progress")
def progress_page():
    progress = get_topic_progress()
    level = session.get("level")
    style = current_style()

    # Links here come only from saved picks, so this page never calls the AI
    by_note = {}
    for t in progress:
        if t["note_id"]:
            by_note.setdefault(t["note_id"], []).append(t["topic"])
    pools = {}
    for note_id, topic_names in by_note.items():
        for topic, pool in get_links(note_id, topic_names, level, allow_ai=False).items():
            pools[(note_id, topic)] = pool
    for t in progress:
        t["links"] = choose_links(pools.get((t["note_id"], t["topic"]), []), t["weak"], style)

    answered = sum(t["total"] for t in progress)
    summary = {
        "topics": len(progress),
        "weak": sum(1 for t in progress if t["weak"]),
        "percentage": round(sum(t["correct"] for t in progress) / answered * 100) if answered else 0,
    }
    db = get_db()
    mine = rewards.summary(db, current_user())
    db.close()
    return render_template("progress.html", progress=progress, summary=summary, mine=mine, ladder=rewards.LADDER,
                           erase=ERASE["progress"], erased=bool(request.args.get("erased")))


@app.route("/settings", methods=["POST"])
def save_settings():
    level = request.form.get("level", "")
    style = request.form.get("style", "")
    session.permanent = True  # keep them after the browser closes
    if level in LEVELS:
        session["level"] = level
        if session.get("account_id"):   # remember it on the account too, for other devices
            db = get_db()
            db.execute("UPDATE accounts SET year_group = ? WHERE id = ?", (level, session["account_id"]))
            db.commit()
            db.close()
    if style in STYLES:
        session["style"] = style
    if request.headers.get("X-Requested-With") == "fetch":
        return "", 204  # saved from the chips, no page reload needed
    if request.form.get("back") == "settings":
        return redirect("/settings?done=saved")
    return redirect("/?saved=1")


# ---------------------------------------------------------------- the My plan page

SORRY = {   # why a memory trick couldn't be made
    "limit": f"That's {plan.TRICKS_A_DAY} memory tricks today, which is the most Ellie can make. She'll have more tomorrow.",
    "topic": "Ellie can't find that topic in your notes any more. Try another one.",
    "empty": "Ellie couldn't think of a good trick this time. Try again, or pick another topic.",
    "busy": "Ellie is too busy to make a trick right now. Your plan and quizzes so far are safe. Try again later.",
}


def show_plan(problem="", status=200, page="plan.html"):
    db = get_db()
    today = plan.make_plan(db, current_user(), get_topic_list)
    tricks = plan.tricks_for(db, current_user())
    db.close()
    return render_template(
        page, plan=today, tricks=tricks, guide=plan.GUIDE, skip=plan.SKIP, minute_choices=plan.MINUTES, problem=problem,
        sorry=SORRY.get(request.args.get("sorry", "")), saved=bool(request.args.get("saved")),
        cleared=request.args.get("cleared", 0, type=int), new_trick=request.args.get("trick", type=int), first_day=rewards.today().isoformat(),
    ), status


@app.route("/plan")
def plan_page():
    return show_plan()


@app.route("/plan/settings", methods=["GET", "POST"])
def plan_settings():
    if request.method == "GET":
        return redirect("/plan")
    db = get_db()
    problem = plan.save_choices(db, current_user(), request.form.get("minutes", type=int), request.form.get("exam", "").strip())
    db.close()
    return show_plan(problem, 400) if problem else redirect("/plan?saved=1", code=303)


@app.route("/plan/clear", methods=["GET", "POST"])
def clear_plan():
    """Take topics out of the plan. GET asks which ones (the page for browsers without JavaScript)."""
    if request.method == "GET":
        return show_plan(page="plan_clear.html")
    db = get_db()
    mine = plan.make_plan(db, current_user(), get_topic_list)["all_topics"]
    wanted = set(request.form.getlist("topic"))
    count = plan.clear_topics(db, current_user(), [name for name in mine if name in wanted])
    db.close()
    return redirect(f"/plan?cleared={count}" if count else "/plan", code=303)


@app.route("/plan/trick", methods=["GET", "POST"])
def make_trick():
    """Ask the AI for a memory trick about one topic, made only from this person's own notes."""
    if request.method == "GET":
        return redirect("/plan")
    topic, uid = request.form.get("topic", "").strip(), current_user()
    db = get_db()
    left = plan.tricks_left(db, uid)
    # The newest notes that have this topic
    notes = db.execute("SELECT id, revision_html FROM notes WHERE user_id = ? ORDER BY id DESC", (uid,)).fetchall()
    db.close()
    note_id, text = next(((n["id"], topic_text(n["revision_html"], topic)) for n in notes
                          if topic in get_topic_list(n["revision_html"])), (None, ""))
    if not text:
        return redirect("/plan?sorry=topic#tricks", code=303)
    if left <= 0:
        return redirect("/plan?sorry=limit#tricks", code=303)
    try:
        trick = plan.read_trick(call_helper(*plan.trick_prompt(topic, text[:4000]), 900).replace("\x00", ""))
    except Exception as err:
        print(f"Memory trick not made: {type(err).__name__}", flush=True)
        return redirect("/plan?sorry=busy#tricks", code=303)
    db = get_db()
    plan.count_trick(db, uid)
    db.commit()
    if not trick:
        db.close()
        return redirect("/plan?sorry=empty#tricks", code=303)
    trick_id = plan.save_trick(db, uid, note_id, topic, trick)
    db.close()
    return redirect(f"/plan?trick={trick_id}#trick-{trick_id}", code=303)


@app.route("/plan/trick/remove", methods=["GET", "POST"])
def remove_trick():
    if request.method == "POST":
        db = get_db()
        db.execute("DELETE FROM memory_tricks WHERE id = ? AND user_id = ?", (request.form.get("id", type=int), current_user()))
        db.commit()
        db.close()
    return redirect("/plan#tricks", code=303)


@app.route("/set-level", methods=["POST"])
def set_level():
    """Old address for the year-group form, kept so old pages still work."""
    return save_settings()


@app.route("/revise", methods=["POST"])
def revise():
    uploaded_file = request.files.get("file_input")
    pasted_text = request.form.get("text_input", "").strip()

    try:
        if not API_KEY:
            print("No Groq API key found. Check your .env file.", flush=True)
            raise AIBusyError("The AI isn't set up on this copy of Recall Rush yet.")

        # Someone may paste some notes and add a file too: use both
        parts, fallback_name = [], "Pasted Notes"
        if pasted_text:
            parts.append(pasted_text)
        if uploaded_file and uploaded_file.filename:
            parts.append(extract_text(uploaded_file))
            if not pasted_text:
                fallback_name = uploaded_file.filename[:80]
        text = "\n\n".join(parts).replace("\x00", "")   # Postgres refuses this hidden character, which some PDFs contain
        if not text.strip():
            return render_template("result.html", retry=True,
                                   error="There's nothing to revise yet. Paste some notes or choose a file first.")

        too_long = len(text) > MAX_CHARS
        text = text[:MAX_CHARS]
        revision = get_revision_material(text).replace("\x00", "")
        if not revision.strip():
            return render_template("result.html", retry=True, error="The AI sent back an empty answer. Please try again.")
        revision_html = notes_to_html(revision)
        topic = name_topics(get_topic_list(revision_html), fallback_name)

        db = get_db()
        note_id = db.insert(
            "INSERT INTO notes (topic, original_text, revision_html, created_at, user_id) "
            "VALUES (?, ?, ?, ?, ?)",
            (topic, text, revision_html, datetime.now().isoformat(), current_user()),
        )
        db.commit()
        db.close()
        # Send the browser to the notes' own address, so refreshing or coming back later opens
        # these notes instead of asking the AI for them again.
        return redirect(f"/notes/{note_id}" + ("?long=1" if too_long else ""), code=303)

    except Exception as err:
        return render_template("result.html", error=friendly_error(err), retry=True)


@app.route("/notes/<int:note_id>")
def view_notes(note_id):
    note = get_note(note_id)
    if not note:
        return render_template("result.html", error="We can't find those notes. If you made them on another device, sign in to see them."), 404

    return render_template(
        "result.html",
        revision_html=clean_notes(note["revision_html"]),   # notes saved before this check existed too
        note_id=note["id"],
        topic=note["topic"],
        too_long=bool(request.args.get("long")),
        setup=quiz_setup_for(note["id"]),
        exam_topics=get_topic_list(note["revision_html"]),
    )


@app.route("/quiz", methods=["POST"])
def quiz():
    note = get_note(request.form.get("note_id", type=int))
    if not note:
        return render_template(
            "result.html",
            error="No notes found. Please upload a file first.",
        )

    num_questions = request.form.get("num_questions", type=int)
    if num_questions not in QUESTION_COUNTS:
        num_questions = 5
    difficulty = request.form.get("difficulty", "medium")
    if difficulty not in DIFFICULTIES:
        difficulty = "medium"

    try:
        topics = get_topic_list(note["revision_html"])
        source = notes_as_text(note["revision_html"]).strip() or note["original_text"]
        focus = request.form.get("topic", "").strip()[:200]      # "Quiz me" on the My plan page: one topic only
        if focus:
            source, topics = topic_text(note["revision_html"], focus) or source, [focus]
        raw = get_quiz_questions(source, topics, num_questions, difficulty)
        questions = parse_quiz(raw, topics, limit=num_questions)
        if focus:
            for q in questions:      # so it counts for the right topic, whatever the AI called it
                q["topic"] = focus

        if not questions:
            return render_template(
                "result.html",
                error="Ellie couldn't write a quiz from these notes this time. Please try again.",
                retry=True,
            )

        db = get_db()
        quiz_id = db.insert(
            "INSERT INTO quizzes (note_id, num_questions, difficulty, questions_json, created_at, user_id, focus) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (note["id"], num_questions, difficulty, json.dumps(questions),
             datetime.now().isoformat(), current_user(), focus or None),
        )
        db.commit()
        db.close()
        # Send the browser to the quiz's own address. Going Back later lands there,
        # never on this form, so it can't make a new quiz by accident.
        return redirect(f"/quiz/{quiz_id}", code=303)

    except Exception as err:
        return render_template("result.html", error=friendly_error(err), retry=True)


@app.route("/quiz/<int:quiz_id>")
def show_quiz(quiz_id):
    db = get_db()
    quiz_row = db.execute(
        "SELECT * FROM quizzes WHERE id = ? AND user_id = ?", (quiz_id, current_user())
    ).fetchone()
    attempt = db.execute(
        "SELECT id FROM quiz_attempts WHERE quiz_id = ? AND user_id = ?", (quiz_id, current_user())
    ).fetchone()
    db.close()
    if not quiz_row:
        return render_template("result.html", error="We can't find that quiz. Please start a new one."), 404

    if quiz_row["submitted"]:
        # Already handed in: answers are locked, show the result instead
        if attempt:
            return redirect(f"/history/{attempt['id']}?locked=1")
        # Handed in, but the result was never saved (the server stopped at that moment, before
        # both were saved together). Open it again, so it isn't stuck for ever.
        db = get_db()
        db.execute("UPDATE quizzes SET submitted = 0 WHERE id = ? AND user_id = ?", (quiz_id, current_user()))
        db.commit()
        db.close()

    note = get_note(quiz_row["note_id"])
    response = make_response(render_template(
        "quiz.html",
        questions=json.loads(quiz_row["questions_json"]),
        topic=quiz_row["focus"] or (note["topic"] if note else "General"),
        quiz_id=quiz_id,
        difficulty_label=DIFFICULTIES.get(quiz_row["difficulty"], ""),
    ))
    # Don't let the browser keep a copy: pressing Back asks us again, and we send the result
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/submit-quiz", methods=["POST"])
def submit_quiz():
    quiz_id = request.form.get("quiz_id", type=int)

    db = get_db()
    # Mark the quiz as submitted in one step, so a refresh or double click can't save it twice.
    # It's saved together with the result and the points further down: all of them, or none.
    claimed = db.execute(
        "UPDATE quizzes SET submitted = 1 WHERE id = ? AND user_id = ? AND submitted = 0",
        (quiz_id, current_user()),
    ).rowcount
    quiz_row = db.execute(
        "SELECT * FROM quizzes WHERE id = ? AND user_id = ?", (quiz_id, current_user())
    ).fetchone()
    if not claimed:
        db.close()
    if not quiz_row:
        return render_template("result.html", error="We can't find that quiz. Please start a new one."), 404
    if not claimed:
        # Sent a second time (Back, refresh, double click): keep the first answers
        return redirect(f"/quiz/{quiz_id}", code=303)

    questions = json.loads(quiz_row["questions_json"])
    note = db.execute("SELECT * FROM notes WHERE id = ? AND user_id = ?",
                      (quiz_row["note_id"], current_user())).fetchone()
    note_id = note["id"] if note else None
    topic = quiz_row["focus"] or (note["topic"] if note else "General")
    difficulty = quiz_row["difficulty"]

    score = 0
    results = []
    for i, q in enumerate(questions):
        user_answer = request.form.get(f"q{i}", "").strip().upper()
        correct = q["answer"]
        is_correct = user_answer == correct
        if is_correct:
            score += 1
        results.append({
            "question": q["question"],
            "options": q["options"],
            "user_answer": user_answer,
            "correct_answer": correct,
            "is_correct": is_correct,
            "explanation": q.get("explanation", ""),
            "topic": q.get("topic", ""),
        })
    total = len(questions)

    attempt_id = db.insert(
        "INSERT INTO quiz_attempts "
        "(topic, score, total, percentage, taken_at, note_id, user_id, difficulty, quiz_id) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (topic, score, total, round(score / total * 100, 1), datetime.now().isoformat(),
         note_id, current_user(), difficulty, quiz_id),
    )
    for r in results:
        db.execute(
            "INSERT INTO question_results "
            "(attempt_id, question, user_answer, correct_answer, is_correct, options, explanation, topic) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (attempt_id, r["question"], r["user_answer"], r["correct_answer"],
             int(r["is_correct"]), "\n".join(r["options"]), r["explanation"], r["topic"]),
        )
    reward = rewards.award(db, current_user(), attempt_id, score, total, difficulty,
                           answered=any(r["user_answer"] for r in results))
    db.commit()
    db.close()

    # The attempt is saved, so now the extras: tips and website links.
    breakdown = topic_breakdown(results)
    tips = make_tips(results)
    if tips:
        db = get_db()
        for tip_topic, tip in tips.items():
            db.execute(
                "INSERT INTO attempt_tips (attempt_id, topic, tip) VALUES (?, ?, ?)",
                (attempt_id, tip_topic, tip),
            )
        db.commit()
        db.close()
    links = get_links(note_id, [row["topic"] for row in breakdown], session.get("level"))
    db = get_db()
    back = plan.comes_back(db, current_user(), [row["topic"] for row in breakdown])
    db.close()

    up = level_up(note_id) if note_id else None
    return render_template(
        "score.html",
        score=score,
        total=total,
        results=results,
        note_id=note_id,
        difficulty_label=DIFFICULTIES.get(difficulty, ""),
        breakdown=add_topic_details(breakdown, links, tips),
        level_up=(DIFFICULTIES[up[0]], DIFFICULTIES[up[1]]) if up else None,
        setup=quiz_setup_for(note_id),
        exam_topics=get_topic_list(note["revision_html"]) if note else [],
        reward=reward,
        back=back,
        focus=quiz_row["focus"],
    )


# ---------------------------------------------------------------- exam practice (exam.py does the thinking)

EXAM_WORK_SECONDS = 100      # one piece of AI work never takes longer than this


def get_exam(db, exam_id):
    return db.execute("SELECT * FROM exams WHERE id = ? AND user_id = ?", (exam_id, current_user())).fetchone()


def no_exam():
    return render_template("result.html", error="We can't find that exam. If you started it on another device, sign in to see it."), 404


def time_choice():
    """Exam time, your own time or no timer, from the form. Returns (choice, minutes or None)."""
    timer, minutes = request.form.get("timer", "exam"), None
    if timer == "own":
        minutes = request.form.get("minutes", type=int)
        minutes = min(exam.OWN_TIME[1], max(exam.OWN_TIME[0], minutes)) if minutes else None     # empty: exam time
    return timer, minutes


def exams_today(db, kind):
    """How long each paper made in the last 24 hours was, to keep to the daily limits. The limits are only
    for the live site, where everyone shares the AI: on your own laptop this is always empty."""
    if not ONLINE:
        return []
    since = (datetime.now() - timedelta(days=1)).isoformat()
    return [row["num_questions"] for row in db.execute(
        f"SELECT num_questions FROM exams WHERE user_id = ? AND created_at > ? AND {kind}", (current_user(), since)).fetchall()]


@app.route("/exam-papers", methods=["GET", "POST"])
def exam_papers():
    """Whole-subject papers, with no notes needed. The subjects and their questions are in the subjects folder."""
    chosen = request.values.get("subject", session.get("paper_subject"))
    if chosen not in SUBJECTS:
        chosen = next(iter(SUBJECTS))
    bank = SUBJECTS[chosen]
    if request.method == "GET":
        db = get_db()
        notes = db.execute("SELECT id FROM notes WHERE user_id = ? ORDER BY id DESC LIMIT 1", (current_user(),)).fetchone()
        last = db.execute("SELECT choice FROM exams WHERE user_id = ? AND subject = ? ORDER BY id DESC LIMIT 1", (current_user(), chosen)).fetchone()
        db.close()
        # Start with what you picked last time: you only study one History topic
        choice = last["choice"] if last and last["choice"] in bank.choices else next(iter(bank.choices))
        return render_template("exam_papers.html", groups=subjects.by_group(), chosen=chosen, bank=bank, choice=choice, notes=notes)
    choice = request.form.get("choice") if request.form.get("choice") in bank.choices else next(iter(bank.choices))
    code = request.form.get("num_questions", type=int)
    if code not in bank.sizes:
        code = max(bank.sizes)
    timer, minutes = time_choice()
    db = get_db()
    if len(exams_today(db, "subject IS NOT NULL")) >= exam.EXAMS_A_DAY:
        db.close()
        return render_template("result.html", error="You've done lots of exam practice today, great work! You can start another one tomorrow.", retry=True), 429
    # Leave out the questions in your last two papers if there are enough others
    last = db.execute("SELECT questions_json FROM exams WHERE user_id = ? AND subject = ? AND choice = ? ORDER BY id DESC LIMIT 2",
                      (current_user(), chosen, choice)).fetchall()
    seen = {q.get("from") for row in last for q in exam.load(row["questions_json"], [])}
    exam_id = db.insert(
        "INSERT INTO exams (user_id, note_id, topic, num_questions, timed, minutes, state, questions_json, subject, choice, created_at) "
        "VALUES (?, 0, ?, ?, ?, ?, 'ready', ?, ?, ?, ?)",
        (current_user(), bank.name, code, int(timer != "no"), minutes, json.dumps(bank.make(code, choice, seen)), chosen, choice, datetime.now().isoformat()))
    db.commit()
    db.close()
    session["paper_subject"] = chosen
    return redirect(f"/exam/{exam_id}", code=303)


@app.route("/exam", methods=["POST"])
def start_exam():
    note = get_note(request.form.get("note_id", type=int))
    if not note:
        return render_template("result.html", error="No notes found. Please add some notes first.")
    count = request.form.get("num_questions", type=int)
    if count not in exam.COUNTS:
        count = exam.COUNTS[0]
    timer, minutes = time_choice()
    topics = get_topic_list(note["revision_html"])
    focus = next((t for t in topics if t == request.form.get("topic")), None) if len(topics) > 1 else None

    db = get_db()
    made = exams_today(db, "subject IS NULL")
    if len(made) >= exam.EXAMS_A_DAY or (count == exam.PAPER and made.count(exam.PAPER) >= exam.PAPERS_A_DAY):
        db.close()
        problem = ("You've done lots of exam practice today, great work! You can start another one tomorrow."
                   if len(made) >= exam.EXAMS_A_DAY else
                   "You can make 2 full papers a day, so Ellie has time for everyone. Try 10 or 15 questions instead.")
        return render_template("result.html", error=problem, retry=True), 429
    exam_id = db.insert(
        "INSERT INTO exams (user_id, note_id, topic, focus, num_questions, timed, minutes, state, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, 'writing', ?)",
        (current_user(), note["id"], focus or note["topic"], focus, count,
         int(timer != "no"), minutes, datetime.now().isoformat()))
    db.commit()
    db.close()
    return redirect(f"/exam/{exam_id}", code=303)


@app.route("/exam/<int:exam_id>")
def show_exam(exam_id):
    db = get_db()
    row = get_exam(db, exam_id)
    db.close()
    if not row:
        return no_exam()
    questions, answers = exam.load(row["questions_json"], []), exam.load(row["answers_json"], [])
    marks = exam.load(row["marks_json"], [])
    bank = SUBJECTS.get(row["subject"])
    if any(q["kind"] not in ("text", "number") for q in questions) or any(isinstance(a, str) for a in answers):
        return render_template("result.html", error="This exam practice was made before exam papers changed, so it can't be opened any more. Your score is still saved.")
    if row["state"] in ("writing", "marking"):
        page = render_template("exam_wait.html", exam=row, status=exam_status(row))
    elif row["state"] == "ready":
        marks = exam.paper_marks(questions)
        size = bank.size_for(row["choice"] or next(iter(bank.choices)), row["num_questions"]) if bank else None
        usual = size["minutes"] if size else exam.minutes_for(marks)
        page = render_template("exam.html", exam=row, paper=exam.layout(questions), answers=answers or [{}] * len(questions),
                               marks=marks, minutes=(row["minutes"] or usual) if row["timed"] else 0, bank=bank,
                               count=len(exam.groups_of(questions)), wanted=size["questions"] if size else exam.questions_in(row["num_questions"]),
                               formulas=bank.formulas if bank else "maths" if exam.needs_formulas(questions) else None, sums=any(q["kind"] == "number" for q in questions),
                               empty=bool(request.args.get("empty")))
    else:
        got, total = exam.totals(questions, marks)
        note = get_note(row["note_id"])
        page = render_template("exam_result.html", exam=row, bank=bank, paper=exam.layout(questions), answers=answers, marks=marks, score=got, total=total, counted=exam.counted(questions, marks),
                               breakdown=exam.by_topic(questions, marks), note_id=note["id"] if note else None,
                               exam_topics=get_topic_list(note["revision_html"]) if note else [],
                               past_papers=exam.PAST_PAPERS, changed=bool(request.args.get("changed")))
    response = make_response(page)
    response.headers["Cache-Control"] = "no-store"     # Back always shows the exam as it is now
    return response


def exam_status(row, wait=0, error=None):
    """How far the writing or marking has got, for the waiting page."""
    marks = exam.load(row["marks_json"], [])
    if row["state"] == "marking":
        texts = sum(1 for m in marks if m is None or m["by"] == "ellie")
        done, total = texts - len(exam.waiting(marks)), texts
    else:
        done, total = row["part"], exam.parts_for(row["num_questions"])
        checking = any(q.get("new") for q in exam.load(row["questions_json"], []))
        return {"state": row["state"], "done": done, "total": total, "wait": wait, "error": error, "checking": checking}
    return {"state": row["state"], "done": done, "total": total, "wait": wait, "error": error}


@app.route("/exam/<int:exam_id>/step", methods=["POST"])
def exam_step(exam_id):
    """Do the next piece of work: write one part, or mark a few answers. The waiting page calls this
    until the exam is ready. Without JavaScript, a button does the same."""
    now = datetime.now()
    db = get_db()
    row = get_exam(db, exam_id)
    if not row:
        db.close()
        return no_exam()
    wait, error = 0, None
    mine = row["state"] in ("writing", "marking") and db.execute(     # only one tab at a time
        "UPDATE exams SET working_until = ? WHERE id = ? AND state = ? AND part = ? "
        "AND (working_until IS NULL OR working_until < ?)",
        ((now + timedelta(seconds=EXAM_WORK_SECONDS)).isoformat(), exam_id, row["state"], row["part"], now.isoformat())).rowcount
    db.commit()
    db.close()       # don't hold a database connection while the AI thinks
    if mine:
        try:
            changes = write_part(row) if row["state"] == "writing" else mark_some(row)
        except AIUsedUpError as err:
            changes, error = {}, str(err)
        except AIBusyError:
            changes, wait = {}, 20
        except Exception as err:
            changes, error = {}, friendly_error(err)
        db = get_db()
        changes["working_until"] = None
        db.execute(f"UPDATE exams SET {', '.join(name + ' = ?' for name in changes)} WHERE id = ?", (*changes.values(), exam_id))
        row = get_exam(db, exam_id)
        if row["state"] == "marked" and not row["attempt_id"]:
            save_exam_result(db, row)
            row = get_exam(db, exam_id)
        db.commit()
        db.close()
    elif row["state"] in ("writing", "marking"):
        wait = 3        # another tab is on it
    if request.headers.get("X-Step"):
        return exam_status(row, wait, error)
    if error:
        return render_template("result.html", error=error, retry=True)
    return redirect(f"/exam/{exam_id}", code=303)


def write_part(row):
    """Write the next questions, or check the ones just written. Returns the columns to change."""
    part, count, tries = row["part"], row["num_questions"], row["tries"]
    parts = exam.parts_for(count)
    level = LEVELS.get(session.get("level"), "a school or college student")
    questions = exam.load(row["questions_json"], [])
    note = get_note(row["note_id"])
    topics = [row["focus"]] if row["focus"] else get_topic_list(note["revision_html"])
    now = exam.topics_for_part(topics, part, parts)
    source = "\n\n".join(topic_text(note["revision_html"], t) for t in now).strip()
    source = source or notes_as_text(note["revision_html"]).strip() or note["original_text"]
    new = [q for q in questions if q.get("new")]
    if new:
        # A second look at the new ones, from the bigger model, thinking harder
        kept, gone = exam.after_checking(ask_big(*exam.checking_request(new, level, source)), new)
        groups = {q["group"] for q in kept}
        questions = [{**q, "new": False} for q in questions if not q.get("new") or q["group"] in groups]
        questions = exam.add_new(questions, [], count)                 # number them again without the gaps
    else:
        # The two models take turns, because each has its own limit. A second try goes to the other one.
        raw = ask_either(*exam.writing_request(source, now, count, part, level, questions), first=MODEL if (part + tries) % 2 else HELPER_MODEL)
        fresh = [{**q, "new": True} for q in exam.not_from_notes(exam.parse(raw, now), source)]
        added = exam.add_new(questions, fresh, count, part)
        if len(added) > len(questions):
            return {"questions_json": json.dumps(added)}               # next step: check them
    if exam.still_to_write(questions, count, part) and tries < 2:
        return {"questions_json": json.dumps(questions), "tries": tries + 1}      # some were thrown away: one more go for those
    if not questions:
        raise FileProblem("Ellie couldn't write exam questions from these notes this time. Please try again, or add more detail to your notes.")
    # Still nearly all thrown away or repeats, so the notes have run out: stop here rather than pad it out
    made = len(exam.groups_of([q for q in questions if q.get("go") == part]))
    finished = part + 1 >= parts or made < 2
    return {"questions_json": json.dumps(questions), "part": part + 1, "tries": 0, "state": "ready" if finished else "writing"}


def mark_some(row):
    """Mark the next few text answers. Returns the columns to change."""
    questions, answers = json.loads(row["questions_json"]), json.loads(row["answers_json"])
    marks = json.loads(row["marks_json"])
    which = exam.next_to_mark(answers, marks)
    if which:
        done = exam.read_marking(ask_either(*exam.marking_request(questions, answers, which), first=HELPER_MODEL), questions, answers, which)
        for i, mark in done.items():
            marks[i] = mark
        if not done:
            if row["tries"] < 1:
                return {"tries": row["tries"] + 1}
            marks = exam.mark_yourself(questions, marks)
    return {"marks_json": json.dumps(marks), "tries": 0, "state": "marking" if exam.waiting(marks) else "marked"}


def save_exam_result(db, row):
    attempt = exam.record(db, row, json.loads(row["questions_json"]), json.loads(row["marks_json"]))
    db.execute("UPDATE exams SET attempt_id = ? WHERE id = ?", (attempt, row["id"]))


def sent_answers(questions):
    """Each part has up to three boxes: q3 (words or working), q3a (the answer line) and q3t (Yes or No)."""
    return [exam.clean_answer(q, {"words": request.form.get(f"q{i}"), "answer": request.form.get(f"q{i}a"), "tick": request.form.get(f"q{i}t"),
                                  "boxes": request.form.getlist(f"q{i}b")})
            for i, q in enumerate(questions)]


@app.route("/exam/<int:exam_id>/save", methods=["POST"])
def save_exam_answers(exam_id):
    """The page sends the answers here as you go, so a closed tab doesn't lose them."""
    db = get_db()
    row = get_exam(db, exam_id)
    if row and row["state"] == "ready":
        db.execute("UPDATE exams SET answers_json = ? WHERE id = ? AND state = 'ready'",
                   (json.dumps(sent_answers(json.loads(row["questions_json"]))), exam_id))
        db.commit()
    db.close()
    return "", 204 if row else 404


@app.route("/exam/<int:exam_id>/hand-in", methods=["POST"])
def hand_in_exam(exam_id):
    db = get_db()
    row = get_exam(db, exam_id)
    if not row:
        db.close()
        return no_exam()
    if row["state"] == "ready":
        questions = json.loads(row["questions_json"])
        answers = sent_answers(questions)
        if not any(answers):
            db.close()
            return redirect(f"/exam/{exam_id}?empty=1", code=303)
        marks = exam.first_marks(questions, answers)
        mine = db.execute(      # a double click only counts once
            "UPDATE exams SET state = ?, answers_json = ?, marks_json = ?, tries = 0, working_until = NULL WHERE id = ? AND state = 'ready'",
            ("marking" if exam.waiting(marks) else "marked", json.dumps(answers), json.dumps(marks), exam_id)).rowcount
        if mine and not exam.waiting(marks):
            save_exam_result(db, get_exam(db, exam_id))
        db.commit()
    db.close()
    return redirect(f"/exam/{exam_id}", code=303)


@app.route("/exam/<int:exam_id>/mark-myself", methods=["POST"])
def mark_exam_myself(exam_id):
    """The AI is used up or not answering: the student marks the rest from the mark scheme."""
    db = get_db()
    row = get_exam(db, exam_id)
    if not row:
        db.close()
        return no_exam()
    if row["state"] == "marking":
        marks = exam.mark_yourself(json.loads(row["questions_json"]), json.loads(row["marks_json"]))
        if db.execute("UPDATE exams SET state = 'marked', marks_json = ? WHERE id = ? AND state = 'marking'",
                      (json.dumps(marks), exam_id)).rowcount:
            save_exam_result(db, get_exam(db, exam_id))
        db.commit()
    db.close()
    return redirect(f"/exam/{exam_id}", code=303)


@app.route("/exam/<int:exam_id>/marks", methods=["POST"])
def change_exam_mark(exam_id):
    """Change which points one text answer gets."""
    db = get_db()
    row = get_exam(db, exam_id)
    if not row:
        db.close()
        return no_exam()
    number = request.form.get("question", type=int)
    questions, marks = exam.load(row["questions_json"], []), exam.load(row["marks_json"], [])
    if row["state"] == "marked" and number is not None and 0 <= number < len(questions) and marks[number]["by"] != "blank":
        ticked = request.form.getlist("point")
        hits = [str(n) in ticked for n in range(len(questions[number]["points"]))]
        old = marks[number]
        if hits != old["hits"] or old["by"] == "you-next":
            marks[number] = exam.text_mark(questions[number], hits, old["why"] if hits == old["hits"] else None, "you")
            db.execute("UPDATE exams SET marks_json = ? WHERE id = ?", (json.dumps(marks), exam_id))
            if row["attempt_id"]:
                exam.record(db, row, questions, marks)
            db.commit()
    db.close()
    return redirect(f"/exam/{exam_id}?changed=1#p{number or 0}", code=303)


@app.route("/history")
def history():
    db = get_db()
    attempts = db.execute(
        "SELECT * FROM quiz_attempts WHERE user_id = ? AND exam_id IS NULL ORDER BY taken_at DESC",
        (current_user(),),
    ).fetchall()
    papers = [dict(row) for row in db.execute(
        "SELECT e.id, e.topic, e.state, e.num_questions, e.answers_json, e.subject, e.choice, e.created_at, a.score, a.total FROM exams e "
        "LEFT JOIN quiz_attempts a ON a.id = e.attempt_id WHERE e.user_id = ? ORDER BY e.id DESC", (current_user(),)).fetchall()]
    db.close()
    for p in papers:       # what kind of paper it was, in words
        bank = SUBJECTS.get(p["subject"])
        kind = bank.choices.get(p["choice"], "") if bank else "From your notes"
        length = bank.sizes.get(p["num_questions"], {}).get("label", "") if bank else "Full paper" if p["num_questions"] == exam.PAPER else f'{p["num_questions"]} questions'
        p["about"] = " · ".join(x for x in (kind, length) if x)
    return render_template("history.html", attempts=attempts, papers=papers, difficulties=DIFFICULTIES,
                           erase=ERASE["history"], erased=bool(request.args.get("erased")))


# ---------------------------------------------------------------- erasing
# What each "Erase" button asks before it does anything.
ERASE = {
    "progress": {
        "what": "progress",
        "title": "Erase your progress?",
        "text": "Your topic scores go back to zero, and your revision plan starts again. Your quiz history, points and rank stay.",
        "button": "Yes, erase progress",
        "back": "/progress",
        "done": "All cleared! Your progress starts again from your next quiz.",
    },
    "history": {
        "what": "history",
        "title": "Erase your history?",
        "text": "Every quiz and exam paper is deleted, and your progress goes with them, because that's where it comes from. Your notes, points and rank stay.",
        "button": "Yes, erase history",
        "back": "/history",
        "done": "All cleared! Your history is empty.",
    },
}


@app.route("/erase/<what>", methods=["GET", "POST"])
def erase(what):
    """GET asks "Are you sure?" (the page for browsers without JavaScript). Only POST erases,
    and only this visitor's own quizzes. Notes are never touched."""
    if what not in ERASE:
        abort(404)
    if request.method == "GET":
        return render_template("erase.html", erase=ERASE[what])

    uid = current_user()
    db = get_db()
    if what == "progress":
        db.execute("INSERT INTO progress_resets (user_id, reset_at) VALUES (?, ?) "
                   "ON CONFLICT (user_id) DO UPDATE SET reset_at = excluded.reset_at",
                   (uid, datetime.now().isoformat()))
    else:
        mine = "SELECT id FROM quiz_attempts WHERE user_id = ?"
        db.execute(f"DELETE FROM question_results WHERE attempt_id IN ({mine})", (uid,))
        db.execute(f"DELETE FROM attempt_tips WHERE attempt_id IN ({mine})", (uid,))
        db.execute("DELETE FROM quiz_attempts WHERE user_id = ?", (uid,))
        # handed-in quizzes go too, or opening one again would wait for a result that's gone
        db.execute("DELETE FROM quizzes WHERE user_id = ? AND submitted = 1", (uid,))
        db.execute("DELETE FROM exams WHERE user_id = ?", (uid,))
        db.execute("DELETE FROM progress_resets WHERE user_id = ?", (uid,))
    db.commit()
    db.close()
    return redirect(ERASE[what]["back"] + "?erased=1")


@app.route("/history/<int:attempt_id>")
def history_detail(attempt_id):
    db = get_db()
    attempt = db.execute(
        "SELECT * FROM quiz_attempts WHERE id = ? AND user_id = ?",
        (attempt_id, current_user()),
    ).fetchone()
    if not attempt:
        db.close()
        return render_template("result.html", error="We can't find that quiz result. If you took it on another device, sign in to see it."), 404
    if attempt["exam_id"]:
        db.close()
        return redirect(f"/exam/{attempt['exam_id']}")
    rows = db.execute(
        "SELECT * FROM question_results WHERE attempt_id = ? ORDER BY id", (attempt_id,)
    ).fetchall()
    tip_rows = db.execute(
        "SELECT topic, tip FROM attempt_tips WHERE attempt_id = ?", (attempt_id,)
    ).fetchall()
    db.close()

    results = []
    for row in rows:
        results.append({
            "question": row["question"],
            "options": row["options"].split("\n") if row["options"] else [],
            "user_answer": row["user_answer"],
            "correct_answer": row["correct_answer"],
            "is_correct": bool(row["is_correct"]),
            "explanation": row["explanation"] or "",
            "topic": row["topic"] or "",
        })
    tips = {row["topic"]: row["tip"] for row in tip_rows}

    note = get_note(attempt["note_id"])
    note_id = note["id"] if note else None
    breakdown = topic_breakdown(results)
    links = get_links(note_id, [row["topic"] for row in breakdown], session.get("level"))

    return render_template(
        "history_detail.html",
        attempt=attempt,
        results=results,
        note_id=note_id,
        difficulty_label=DIFFICULTIES.get(attempt["difficulty"] or "", ""),
        breakdown=add_topic_details(breakdown, links, tips),
        setup=quiz_setup_for(note_id),
        locked=bool(request.args.get("locked")),
    )


@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", pose="search", heading="We can't find that page",
                           message="Ellie looked everywhere. Check the address, or head back home."), 404


@app.errorhandler(405)
def wrong_way_in(_error):
    """Some addresses only work when a form is sent to them. If someone lands on one another way
    (reopening an old tab, pressing Enter in the address bar), take them somewhere useful."""
    if request.method not in ("GET", "HEAD"):
        return render_template("error.html", pose="search", heading="That didn't work",
                               message="Head back home and try again."), 405
    if request.path == "/submit-quiz":
        return redirect("/history")
    return redirect("/settings" if request.path.startswith("/settings") else "/")


@app.errorhandler(413)
def too_big(_error):
    return render_template("error.html", pose="encourage", heading="That's too big",
                           message="Files can be up to 20 MB. Try a smaller one, or paste the part you need."), 413


@app.errorhandler(403)
def not_allowed(_error):
    return render_template("error.html", pose="search", heading="We couldn't do that",
                           message="That request didn't come from Recall Rush, so we stopped it to keep you safe."), 403


@app.errorhandler(500)
def went_wrong(_error):
    """Something broke on our side (Flask has already written the details in the log)."""
    try:
        return render_template("error.html", pose="encourage", heading="Something went wrong",
                               message="That's our fault, not yours. Wait a moment, then try again."), 500
    except Exception:      # even this page couldn't be made: say it plainly
        return "Something went wrong. Please try again in a moment.", 500


app.config["LEVELS"] = LEVELS   # the leaderboard shows year groups too
rewards.start_up()   # points for older quizzes, and unused accounts tidied away


if __name__ == "__main__":
    if not SEARCH_KEY:
        print("Note: TAVILY_API_KEY is not in .env, so no revision websites or videos will be shown.")
    app.run(debug=True)
