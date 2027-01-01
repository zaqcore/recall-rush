# Recall Rush

**Turn your own notes or slides into simple revision notes, a quiz, and checked links to trusted revision websites and videos.**

**Try it live: [recall-rush.onrender.com](https://recall-rush.onrender.com)** (it may take about a minute to wake up).

Upload your class notes, a PDF, a Word document or a PowerPoint. Recall Rush rewrites them as short, clear revision notes split by topic. It then quizzes you, shows which topics you're weak on, and points you to real pages and videos on trusted sites to help you improve.

| Revision notes from your own material | One question at a time, with a hint from Ellie |
| --- | --- |
| ![Revision notes](docs/screenshots/notes.png) | ![Quiz question with Ellie's hint](docs/screenshots/quiz.png) |
| **Results, weak topics and checked links** | **Progress across every topic** |
| ![Results](docs/screenshots/results.png) | ![Progress](docs/screenshots/progress.png) |
| **Light mode** | **Dark mode** |
| ![Home page in light mode](docs/screenshots/home.png) | ![Home page in dark mode](docs/screenshots/home-dark.png) |

*Screenshots use demo notes on the water cycle (A-level Geography).*

## Meet Ellie

<p align="center">
  <img src="docs/ellie-expressions.svg" width="760" alt="Ellie, the Recall Rush mascot: a blue baby elephant with a lightning bolt on her ear, shown happy, thinking, celebrating and encouraging">
</p>

Ellie is the Recall Rush mascot. Elephants never forget, so she's the "Recall", and the lightning bolt on her ear is the "Rush". She reacts to how you're doing:

| Face | When you see it | How she moves |
| --- | --- | --- |
| Happy | On the home page and your notes | Floats, blinks and flaps her ears |
| Reading | While she reads your notes | Peeks over an open book, follows the lines and turns the page |
| Writing | While she writes your quiz | Puts on her glasses and writes line by line with a giant pencil |
| Marking | While your answers are marked | Puts on her glasses and ticks your answers with a red pen |
| Searching | Empty quiz history | Sweeps a magnifying glass about, then a "?" pops up when she finds nothing |
| Hoping | Empty progress page | Watches an empty bar chart fill up, bar by bar, until a star pops |
| Nervous | "Are you sure?" before erasing | Holds a big pink eraser, a sweat drop slides down and her eyes dart between the buttons |
| Thinking, four ways | Next to each quiz question, taking turns | Wonders with a "?", gets a bright idea as her bolt sparks, taps her trunk on her cheek, or checks the answers left to right |
| Celebrating | After a perfect score or a level-up | Jumps for joy as confetti falls |
| Keep going | After a low score, next to your tips | Nods kindly as a heart beats |

She's drawn in code (SVG) and animated with CSS, so she stays sharp at any size. If your device is set to reduce motion, she stays still in the app.

## What it does

- **Reads your material.** You can paste text or upload a PDF, Word (.docx), PowerPoint (.pptx) or text file.
- **Writes simple revision notes.** The AI finds the topics in your notes and rewrites each one in short, everyday sentences.
- **Quizzes you on your notes.** Choose 5, 10 or 15 multiple-choice questions at Easy, Medium or Hard. Questions come one at a time with a progress bar, and Ellie gives a hint for each one that never gives the answer away. Every answer comes with an explanation.
- **Marks you by topic.** Your score is broken down for each topic, and anything under 60% is flagged for revision with a short tip.
- **Locks your answers.** Once a quiz is handed in, your answers can't be changed, even with the browser's Back button.
- **Suggests levelling up.** After 3 perfect scores in a row at one difficulty, it suggests trying the next one.
- **Finds checked revision links.** Weak topics get up to 5 links and strong topics get 2, matched to your year group (KS3, GCSE, A-level/BTEC or University) and to how you like to learn (reading, watching videos, practising questions, or a mix).
- **Tracks your progress.** Every topic you've been quizzed on is listed with its score, weakest first.
- **Keeps your quiz history.** You can review every past quiz and its answers.
- **Lets you start fresh.** Erase your progress (your quiz history stays) or your whole quiz history. Ellie asks "Are you sure?" first, and your notes are never erased.
- **Light and dark mode.** It follows your device, and the Light / Dark switch in the profile menu remembers your choice.
- **Accessibility options for everyone.** Colour-blind friendly colours (blue and orange instead of green and red), two bigger text sizes, a reduce motion switch and an easy-read font (Lexend, with extra spacing). Guests can use them too, and with an account they follow you between devices. The whole app works by keyboard, and every page is checked with the axe accessibility checker.
- **Points, ranks and streaks.** Every finished quiz earns points. Climb 22 steps from Spark to Unforgettable, with ranks that never go down, and keep a daily streak that forgives one rest day a week.
- **A weekly leaderboard, only if you join.** Race your year group or everyone, starting fresh every Monday. It's off until you choose to join, it never shows who came last, and it needs 3 quizzes on 2 different days, so fake accounts can't fill it.
- **Accounts without an email.** Pick your year group, a username and a password. There's no email or real name, and a one-time recovery code gets you back in if you forget your password. Or tap "Try without an account" and make one later: what you did as a guest moves into it.
- **Safe usernames, checked twice.** A word list checks names as you type: swearing, sexual words, violence and terrorism, hate, drugs, self-harm and bullying, even when hidden (`k1ll`, `fuuuck`, `terroristbomber`), plus long numbers that could be a phone number. Then, when you press Create account, Groq's safety model `gpt-oss-safeguard-20b` judges the name against a written rulebook for a site used by children. If the AI is busy, the name waits and is checked again later. Any account whose name fails, even an old one, must pick a new name before carrying on. "Suggest one" offers made-up names like BraveOtter42.
- **A plan for today.** The My plan page works out what to revise from your own scores: weak topics get the most time, and each topic comes back after 1, 3, 7, 14 then 30 days (sooner if you add an exam date). "Quiz me" tests one topic, and gets harder as you improve. "Clear topics" tidies away any you don't want.
- **Whole GCSE papers, no notes needed.** Ten subjects: Maths Foundation and Higher, English Language and Literature, Biology, Chemistry, Physics, History, Geography and Computer Science. The questions and mark schemes are written and fact-checked beforehand, so a paper is ready straight away. Sums change every time. The AI only marks your working, written answers and essays. History papers follow the layout of the real exams, with practice sources, interpretations and a choice of essays.
- **Exam papers from your notes.** Ellie writes a new paper on any topic in your notes, set out like a real exam: a front page, ruled lines, charts and tables, marks in brackets and questions that get harder. Pick 10 or 15 questions or a full 80-mark paper, and exam time, your own time or no timer. Number answers are checked by code, working can earn method marks, and written answers are marked one point at a time with a reason. AI marking can be wrong, so you can change a mark.
- **Memory tricks and how to revise.** Ellie makes a silly picture or first-letter phrase from your notes (the app checks that the letters really match), plus short, research-backed advice and a tip of the day.
- **Protected sign-ins.** New passwords need 8 characters with a capital, a small letter, a number and a special character, and are checked against 10,000 common ones, so `P@ssw0rd1!` is refused. They're stored scrambled (scrypt). Five wrong tries lock a username for 15 minutes, new accounts are limited per device and per connection each day, and a Cloudflare Turnstile bot check guards sign-up.
- **Your own Settings.** Tap your badge for a menu with Settings, Accessibility, Light / Dark and Sign out, plus your rank. Guests get a badge too, with Create account and Sign in. Settings has your year group and learning style, Change password (which signs out any other device), a new recovery code, and Delete account, which removes your account and everything in it after an "Are you sure?" from nervous Ellie.
- **Keeps your data private.** Your notes, quizzes and progress are only shown to you. The [privacy page](https://recall-rush.onrender.com/privacy) says in plain words what's kept.

## How it works

```mermaid
flowchart LR
    A[Your notes or slides] --> B[Read the text<br/>pdfplumber, python-docx, python-pptx]
    B --> C[Write revision notes by topic<br/>Groq: gpt-oss-20b]
    C --> D[Write the quiz<br/>Groq: gpt-oss-20b]
    D --> E[Mark answers<br/>score per topic]
    E --> F[Tips and search phrases<br/>Groq: gpt-oss-120b]
    F --> G[Web search, trusted sites only<br/>Tavily]
    G --> H[Check every page and video<br/>live visit and YouTube oEmbed]
    H --> I[Results and Progress pages]
    E --> S[(Saved: Postgres on Neon online,<br/>SQLite on your computer)]
    U[Your account<br/>username and hashed password] --> S
```

## How the revision links are checked

Links to revision material are only useful if they work and are about the right topic. Early versions failed in four ways:

1. **AI-suggested links were sometimes made up.** One looked like a real Khan Academy page but showed "Page not found".
2. **Site search links often found nothing.** "Evapotranspiration" returned no results on several sites.
3. **YouTube channel names can be copied.** A 25-subscriber channel had a name very close to a well-known revision channel.
4. **Common words let the wrong pages through.** In a KS3 Python quiz, teachers' planning pages passed because their titles said "KS3 computing lesson", so a weak topic got only one or two links.

So now every link has to pass these checks before it is shown:

1. **Search only trusted sites.** A web search (Tavily) is limited to a hand-picked list of revision sites for the learner's year group, such as BBC Bitesize, Save My Exams, Internet Geography, Khan Academy and GeeksforGeeks.
2. **Visit every page.** The page must load, stay on the trusted site after any redirect, not say "not found", and mention the topic itself in its title. Words like "lesson", "KS3" or a subject name don't count. Front pages and search pages are skipped.
3. **Ask YouTube about every video.** YouTube's free oEmbed service returns the video's real title and channel. The video must exist, belong to a trusted channel and mention the topic.
4. **Match channels by handle, never by name.** Anyone can call their channel "Cognito", but only one channel owns `@cognitoedu`. Every handle in the list was checked against YouTube.
5. **Look twice for videos.** YouTube is huge, so trusted channels can be crowded out of the first search. If a topic has no video, a second search looks inside the trusted channels most likely to teach it.
6. **Try a wider search when results are thin.** For example, "drainage basin hydrology" for "factors affecting runoff". If a topic still has fewer than two links, one more search is tried one level up, such as GCSE sites for a KS3 learner.
7. **Show an honest message instead of a broken link.** If nothing passes, the page says no checked websites were found yet.

Links are saved for each set of notes, so each topic is only searched once.

## Tech stack

- **Backend:** Python 3, Flask 3
- **Database:** Postgres on Neon's free plan for the live demo, because Render's free server forgets its files when it sleeps. On your own computer it uses a SQLite file, with nothing to set up. Both work through one small module, `database.py`.
- **AI:** Groq API. `openai/gpt-oss-20b` writes the notes and quizzes, and `openai/gpt-oss-120b` handles tips and search phrases, so each has its own free daily limit.
- **Search:** Tavily Search API, limited to trusted domains
- **Video checks:** YouTube oEmbed, which needs no key
- **File reading:** pdfplumber, python-docx, python-pptx
- **Accounts:** Flask's signed session cookie, Werkzeug's scrypt password hashing, and Cloudflare Turnstile as the free bot check
- **Frontend:** HTML, CSS and a little JavaScript, with Jinja2 templates and no frameworks. Colours are CSS variables with a light and a dark set, and every text colour passes the WCAG AA contrast check (4.5:1).

## Run it yourself

You need Python 3 and two free API keys: Groq (console.groq.com) and Tavily (app.tavily.com).

```
git clone https://github.com/zaqcore/recall-rush.git
cd recall-rush
py -m pip install -r requirements.txt
```

Create a file called `.env` in the same folder:

```
GROQ_API_KEY=your-groq-key
TAVILY_API_KEY=your-tavily-key
SECRET_KEY=any-long-random-text
```

The app saves everything to a file called `revision_tool.db`. To use Postgres instead, as the live demo does with Neon, add a line `DATABASE_URL=your-postgres-connection-string`. To turn on the bot check on sign-up, add `TURNSTILE_SITE_KEY` and `TURNSTILE_SECRET_KEY` from a free Cloudflare Turnstile widget; without them, sign-up works with no bot check. To open the leaderboard admin page at `/admin`, add `ADMIN_USERNAME` with the username of your own account.

You can make a random `SECRET_KEY` with `py -c "import secrets; print(secrets.token_hex(32))"`. Never commit `.env`; it is already listed in `.gitignore`.

Start the app and open http://127.0.0.1:5000:

```
py app.py
```

On Mac or Linux, use `python3` instead of `py`.

## Working within free limits

- The AI uses low reasoning effort and right-sized replies, so each request uses fewer tokens.
- If the AI is briefly busy, the app waits and tries once more. If the daily limit is reached, it shows a clear message instead of crashing.
- Revision links are saved, so revisiting a result or the Progress page makes no new searches or AI calls.

## Project structure

```
app.py                  the server: notes, quizzes, links, progress
accounts.py             create account, sign in and out, recovery codes, limits, bot check
rewards.py              points, ranks, streaks, the leaderboard and its admin page
accessibility.py        colours, text size, motion and font choices
usernames.py            username rules, the word filter and name ideas
plan.py                 today's plan, when each topic comes back, memory tricks, tips
exam.py                 exam papers: questions, mark schemes and marking
subjects/               the questions for each GCSE subject (bank.py builds the papers)
algebra.py              checks algebra answers, so 12 + 3x counts as 3x + 12
sums.py                 works out and checks number answers, so the AI doesn't have to
pictures.py             draws the tables, charts and shapes in exam papers
passwords.py            which new passwords are allowed (rules plus 10,000 common ones to refuse)
moderation.py           the AI safety check on usernames, with its written policy
tools/try_name_check.py try the AI username check with your own key
tools/try_exam_marking.py  check the exam marking with the real AI
tools/try_exam_paper.py    read some exam questions written by the real AI
database.py             saving and loading: SQLite on your computer, Postgres online
templates/
  base.html             shared layout, colours (light and dark) and styles
  _ellie.html           Ellie the mascot, drawn in SVG
  _icons.html           small line icons (from Lucide)
  index.html            home: year group, learning style, add notes
  result.html           revision notes
  quiz.html             the quiz
  score.html            results after a quiz
  plan.html             the My plan page
  plan_clear.html       "Clear your plan?" (_plan_clear.html is the question itself)
  exam_papers.html      the Exam papers page: whole papers, no notes needed
  exam.html             the exam paper (with exam_wait.html, exam_result.html and _formulas.html)
  progress.html         every topic, weakest first
  leaderboard.html      the weekly leaderboard
  admin.html            take a name off the leaderboard (only for the admin)
  error.html            the page for a wrong address or a problem on our side
  _ranks.html           rank badges, streak week and points cards
  history.html          list of past quizzes
  history_detail.html   one past quiz
  _topics.html          shared pieces: links, topic rows, answer cards
  _quiz_setup.html      the quiz setup popup
  _erase.html           Erase buttons and their "Are you sure?" popup
  erase.html            the same question as a page, for browsers without JavaScript
  welcome.html          first visit: Create account, Sign in or Try without an account
  signup.html           create an account, with a live username check
  signin.html           sign in
  forgot.html           new password with your recovery code
  recovery_code.html    shows your recovery code once
  privacy.html          what Recall Rush keeps, in plain words
  accessibility.html    the Accessibility page
  settings.html         Settings: about you, change password, new recovery code, delete account
  delete_account.html   the delete question as a page, for browsers without JavaScript
  _about_you.html       year group and learning style, shared by Home and Settings
  choose_username.html  pick a new name if yours breaks the rules
  _username_script.html the live username check and Suggest one
static/doodles-light.svg  the faint revision doodles down the sides (light theme)
static/doodles-dark.svg   the same doodles for the dark theme
docs/how-it-works.md    plain-English notes on how each part was built
docs/screenshots/       pictures for this README
docs/ellie-expressions.svg   Ellie, the animated mascot
requirements.txt        Python packages
```

## What's next

- Save edits made to the revision notes
- Optional Google sign-in for 13 and over
- Revision coins earned from quizzes, with a store of avatars and skins to spend them on
- Site colours and patterns to choose or unlock
- Daily login rewards
- Weekly topic quizzes for each key stage, and leaderboards for each subject

## How I built this

I designed the product, made the decisions and tested every feature, step by step. The code was written with an AI assistant (Claude) acting as my developer. I'm now learning to read and explain the code myself.

## Credits

- Icons and the doodles down the sides are drawn from [Lucide](https://lucide.dev) (ISC licence).
- The list of common passwords comes from [SecLists](https://github.com/danielmiessler/SecLists) (MIT licence).
- Ellie was drawn for Recall Rush.

## Author

Built by Syed Zaqir, an aspiring AI engineer.
