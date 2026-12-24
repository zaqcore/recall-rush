# How Recall Rush works, in plain English

Notes on how each part was built and why, written as it was built. They're here for anyone reading the code, and for explaining the project in the Recall Rush video and in interviews.

---

## Stage 1: saving data that lasts (December 2026)

### The problem

The live demo runs on Render's free plan. A free Render server goes to sleep after 15 minutes with no visitors, and when it wakes up, **every file it saved is gone**. Recall Rush saved everything in one file, `revision_tool.db`, so every quiz, score and set of notes disappeared each time the demo slept.

That was fine for a demo, but accounts and a leaderboard need data that stays.

### The fix

The data now lives in a **Postgres database on Neon**, a separate free service that keeps data safe whatever Render does. Render's own free database was ruled out, because it expires after 30 days.

On your own computer nothing changes. The app still uses the `revision_tool.db` file, so anyone can download the project and run it without setting anything up.

### How the code does it: `database.py`

One small file decides where data goes:

- **It looks for a setting called `DATABASE_URL`.** On Render it's there, so the app uses Neon. On a laptop it isn't, so the app uses the file.
- **The rest of the app talks to both in the same way.** Every page calls `get_db()`, then `db.execute(...)` to read and `db.insert(...)` to add something, and gets back rows that work like dictionaries, such as `row["topic"]`.
- **It smooths over the differences between the two databases.** SQLite writes the blanks in a command as `?` and Postgres writes them as `%s`, so `database.py` swaps them. SQLite gives a new row's number through `lastrowid`, and Postgres needs `RETURNING id`, so `db.insert()` handles both.
- **It creates the tables by itself.** The first time the app starts it makes any missing tables and columns, so a brand-new Neon database just works. A lock stops two servers doing this at the same moment.
- **It keeps a few connections ready (a "connection pool").** Connecting to Neon over the internet takes a moment, so up to 8 connections are shared between visitors instead of opening a new one for every page. They're closed after a minute of nobody using them, so Neon can sleep and stay inside its free hours.
- **It tidies up.** If a page forgets to close its connection, Flask closes it when the page finishes, so connections can never run out.

### How it was tested

Every test was run twice: once with the SQLite file and once against a real Postgres database, about 250 checks each time. The app was also run the way Render runs it (gunicorn, 8 threads), and 40 visitors were sent at once with no errors.

### How to see it working

In Render, open the service's **Logs**. When the app starts it prints:

```
Recall Rush is saving to the Neon (Postgres) database
```

The demo notice on the home page also changes from "cleared when the demo goes to sleep" to "saved for this browser".

### Words worth knowing

| Word | What it means here |
| --- | --- |
| Database | Where the app keeps everything it needs to remember |
| SQLite | A database that is just one file, good for one computer |
| Postgres | A full database server that many users can use at once |
| Neon | A company that runs Postgres for you, with a free plan |
| Connection string | The address and password the app uses to reach Neon. It's secret, like a key |
| Environment variable | A setting given to the app from outside the code, like `DATABASE_URL`, so secrets never go on GitHub |
| Connection pool | A few ready-made connections shared between visitors, so pages are faster |

### If someone asks you about it

> "The free host wiped its files whenever it slept, so I moved the data to a Postgres database on Neon. I wrote one small module so the same code works with SQLite on my laptop and Postgres online, and I tested every feature on both."
