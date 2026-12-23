# Recall Rush

**Turn your own notes or slides into simple revision notes, a quiz, and checked links to trusted revision websites and videos.**

**Try it live: [recall-rush.onrender.com](https://recall-rush.onrender.com)** (free demo: it may take about a minute to wake up).

Upload your class notes, a PDF, a Word document or a PowerPoint. Recall Rush rewrites them as short, clear revision notes split by topic. It then quizzes you, shows which topics you're weak on, and points you to real pages and videos on trusted sites to help you improve.

| Revision notes from your own material | Pick how many questions and how hard |
| --- | --- |
| ![Revision notes](docs/screenshots/notes.png) | ![Quiz setup](docs/screenshots/quiz-setup.png) |
| **Results, weak topics and checked links** | **Progress across every topic** |
| ![Results](docs/screenshots/results.png) | ![Progress](docs/screenshots/progress.png) |

*Screenshots use demo notes on the water cycle (A-level Geography).*

## Meet Ellie

<p align="center">
  <img src="docs/ellie-expressions.svg" width="760" alt="Ellie, the Recall Rush mascot: a blue baby elephant with a lightning bolt on her ear, shown happy, thinking, celebrating and encouraging">
</p>

Ellie is the Recall Rush mascot. Elephants never forget, so she's the "Recall", and the lightning bolt on her ear is the "Rush". She reacts to how you're doing:

| Face | When you see it | How she moves |
| --- | --- | --- |
| Happy | On the home page and your notes | Floats, blinks and flaps her ears |
| Thinking | While your quiz is being made or marked | Looks around as thought bubbles pop up |
| Celebrating | After a perfect score or a level-up | Jumps for joy as confetti falls |
| Keep going | After a low score, next to your tips | Nods kindly as a heart beats |

She's drawn in code (SVG) and animated with CSS, so she stays sharp at any size. She's being added to the app next.

## What it does

- **Reads your material.** You can paste text or upload a PDF, Word (.docx), PowerPoint (.pptx) or text file.
- **Writes simple revision notes.** The AI finds the topics in your notes and rewrites each one in short, everyday sentences.
- **Quizzes you on your notes.** Choose 5, 10 or 15 multiple-choice questions at Easy, Medium or Hard. Every answer comes with an explanation.
- **Marks you by topic.** Your score is broken down for each topic, and anything under 60% is flagged for revision with a short tip.
- **Locks your answers.** Once a quiz is handed in, your answers can't be changed, even with the browser's Back button.
- **Suggests levelling up.** After 3 perfect scores in a row at one difficulty, it suggests trying the next one.
- **Finds checked revision links.** Weak topics get up to 5 links and strong topics get 2, matched to your year group (KS3, GCSE, A-level/BTEC or University) and to how you like to learn (reading, watching videos, practising questions, or a mix).
- **Tracks your progress.** Every topic you've been quizzed on is listed with its score, weakest first.
- **Keeps your quiz history.** You can review every past quiz and its answers.
- **Keeps your data private.** Each visitor gets an anonymous ID, so nobody else can see your notes, quizzes or progress. There are no accounts and no names.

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
```

## How the revision links are checked

Links to revision material are only useful if they work and are about the right topic. Early versions failed in three ways:

1. **AI-suggested links were sometimes made up.** One looked like a real Khan Academy page but showed "Page not found".
2. **Site search links often found nothing.** "Evapotranspiration" returned no results on several sites.
3. **YouTube channel names can be copied.** A 25-subscriber channel had a name very close to a well-known revision channel.

So now every link has to pass these checks before it is shown:

1. **Search only trusted sites.** A web search (Tavily) is limited to a hand-picked list of revision sites for the learner's year group, such as BBC Bitesize, Save My Exams, Internet Geography, Khan Academy and GeeksforGeeks.
2. **Visit every page.** The page must load, stay on the trusted site after any redirect, not say "not found", and mention the topic in its title. Front pages and search pages are skipped.
3. **Ask YouTube about every video.** YouTube's free oEmbed service returns the video's real title and channel. The video must exist, belong to a trusted channel and mention the topic.
4. **Match channels by handle, never by name.** Anyone can call their channel "Cognito", but only one channel owns `@cognitoedu`. Every handle in the list was checked against YouTube.
5. **Try a wider search when results are thin.** For example, "drainage basin hydrology" for "factors affecting runoff".
6. **Show an honest message instead of a broken link.** If nothing passes, the page says no checked websites were found yet.

Links are saved for each set of notes, so each topic is only searched once.

## Tech stack

- **Backend:** Python 3, Flask 3, SQLite
- **AI:** Groq API. `openai/gpt-oss-20b` writes the notes and quizzes, and `openai/gpt-oss-120b` handles tips and search phrases, so each has its own free daily limit.
- **Search:** Tavily Search API, limited to trusted domains
- **Video checks:** YouTube oEmbed, which needs no key
- **File reading:** pdfplumber, python-docx, python-pptx
- **Frontend:** HTML, CSS and a little JavaScript, with Jinja2 templates and no frameworks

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
app.py                  all the server code
templates/
  base.html             shared layout and styles
  index.html            home: year group, learning style, add notes
  result.html           revision notes
  quiz.html             the quiz
  marking.html          shown while a handed-in quiz is being marked
  score.html            results after a quiz
  progress.html         every topic, weakest first
  history.html          list of past quizzes
  history_detail.html   one past quiz
  _topics.html          shared pieces: links, topic rows, answer cards
  _quiz_setup.html      the quiz setup popup
docs/screenshots/       pictures for this README
docs/ellie-expressions.svg   Ellie, the animated mascot
requirements.txt        Python packages
```

## What's next

- Ellie in the app, with a redesign in her colours
- Save edits made to the revision notes
- Daily streaks, nickname-only accounts and a leaderboard

## How I built this

I designed the product, made the decisions and tested every feature, step by step. The code was written with an AI assistant (Claude) acting as my developer. I'm now learning to read and explain the code myself.

## Author

Built by Syed Zaqir, an aspiring AI engineer.
