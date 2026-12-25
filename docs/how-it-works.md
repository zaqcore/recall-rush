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

## Stage 2: accounts without an email (December 2026)

### The problem

Your work was tied to one browser. Open Recall Rush on your phone and your laptop's notes weren't there. A leaderboard (coming in Stage 6) also needs names people can trust, and many users are children, so the sign-up had to keep as little personal information as possible.

### The fix

An account is just a **year group, a username and a password**. No email, no real name. Because there's no email to send a reset link to, every account gets a **recovery code** (like `KXFQ-NKBU-YW4N`), shown once. If you forget your password, the code lets you set a new one, and you get a new code.

The first time you visit, Ellie offers three ways in: **Create account**, **Sign in**, or **Try without an account**. Anything you make as a guest moves into your account when you sign up or sign in, so nothing is lost.

### How the code does it

- **`usernames.py`** checks every username: 3 to 16 letters, numbers or `_`, starting with a letter. It turns `1` into `i`, `0` into `o` and so on, then looks for rude words, so `Sh1tHead` is caught. Long rude words are caught anywhere in a name; short ones only as a whole word, so real names like `Scunthorpe` or `Classic99` still work. Names like `Admin` or `Ellie` are saved for the app. **Suggest one** makes names like `BraveOtter42` from a list of adjectives and animals.
- **`accounts.py`** has the pages: sign up, sign in, sign out, forgot password and the privacy page.
  - Passwords are never saved as typed. They're **hashed** with scrypt, a slow scrambling recipe that can't be turned back into the password. Signing in hashes what you type and compares the two. Recovery codes are hashed the same way.
  - Every browser already had a private id that its notes are saved under. An account remembers one of these ids. Signing in on a new device switches that browser to the account's id and moves its guest work across.
  - Sign-in is protected: 5 wrong tries lock that username for 15 minutes, and 20 wrong tries from one internet connection pause that connection. The error message is the same for a wrong password and an unknown username, so nobody can find out which usernames exist by guessing.
  - New accounts are limited to 3 a day per browser and 20 a day per internet connection (enough for a class sharing one school connection).
  - **Cloudflare Turnstile** checks that a person, not a bot, is making the account. It's free and turns on when its two keys are set on Render.
  - Internet addresses are scrambled before they're saved, and those safety records are cleared after a day or two.
- **`database.py`** got three new tables: `accounts`, `sign_in_attempts` and `signups`.
- **The cookie** that remembers you is now `HttpOnly` (page scripts can't read it), `SameSite=Lax` (other websites can't send forms with it) and, online, `Secure` (it only travels over https). Forms sent from another website are also refused, so a trick page can't sign you out or erase your history.

### Keeping usernames safe (added after testing)

While testing, a username like `terroristbomber` got through, because the first word list mostly knew swear words. So usernames now have **two layers**:

1. **A word list** (`usernames.py`), instant, as you type. It covers swearing, sexual words, violence and terrorism, hate and slurs, drugs, self-harm and bullying. It sees through tricks: numbers between letters (`k1ll`), letters stretched three or more times (`fuuuck`), `_` between letters, and words joined together. Some words hide inside harmless ones, so they only count as a whole word (`ass` in `BigAss`, but not in `class`), and a list of harmless words is covered up before checking (`Scunthorpe`, `therapist`, `grapefruit`). Every word in a 77,000-word English dictionary was run through it to find harmless words it blocked by mistake, and those were fixed. Six or more numbers in a row are refused too, as they could be a phone number.
2. **An AI safety model** (`moderation.py`), when you press Create account. Groq runs `gpt-oss-safeguard-20b`, a model made to follow a written rulebook. Its rulebook says Recall Rush is used by children, lists what isn't allowed (with examples near the line, like `IHateMaths` being fine but `ihategingers` not), and asks for a yes or no answer as JSON. It understands meaning, so it catches what a word list can't. Its free limit is small (3 checks a minute) and separate from the quiz AI. If it's busy, the account is still made, but the name is marked "waiting" and checked again on a later visit. A browser can only have 5 names checked every 10 minutes, so nobody can use up the limit.

If a name fails either layer later on, even an account made before the rules changed, that account is sent to **Pick a new username** before it can do anything else. Its notes and scores stay. The leaderboard (Stage 6) will only show names the AI has passed.

### How it was tested

A new test file checks accounts in about 110 ways: every username rule, every sign-up mistake, the recovery code, a wrong code, the code working only once, locking after 5 tries, the daily limits, the bot check with Cloudflare's official test keys, two people grabbing the same name at the same moment, and forms sent from another website. A browser test then makes accounts the way a person would, in light and dark mode and at phone sizes, and checks there's no sideways scrolling. Every older test was run again on both SQLite and Postgres.

### How to see it working

Open the live site in a private window: you'll see the welcome screen. Make an account, then open the site on your phone and sign in: your notes are there. In Render's **Logs**, a line says where visitors' addresses come from, for example:

```
Recall Rush reads visitors' addresses from CF-Connecting-IP
```

### Words worth knowing

| Word | What it means here |
| --- | --- |
| Hashing | Scrambling a password one way, so it can be checked but never read back |
| scrypt | The slow hashing recipe used, which makes guessing passwords very slow |
| Session cookie | A small signed note in your browser saying who you are. Changing it breaks the signature |
| Recovery code | A one-time code that replaces "email me a reset link" |
| Rate limit | A cap on how often something can happen, like 5 sign-in tries in 15 minutes |
| Bot check | A quick test (Turnstile) that a real person is using the page |
| Username enumeration | Finding out which usernames exist from the error messages. Using one message for both mistakes stops it |
| Race condition | Two things happening at the same moment, like two people taking one username. The database's "unique" rule decides who gets it |
| Content moderation | Checking what people write (here, usernames) against rules before others see it |
| Safety model | An AI model trained to judge content against a written policy, rather than to chat |
| Policy | The rulebook given to the safety model: what's allowed, what isn't, and examples |
| False positive | A harmless name blocked by mistake, like "Scunthorpe". The dictionary test hunts for these |

### If someone asks you about it

> "I added accounts with no email, because most users are students and I wanted to keep as little personal data as possible. Passwords are hashed with scrypt, a recovery code replaces email resets, and usernames go through a filter that catches hidden rude words. To stop people flooding it, there's a Cloudflare bot check, sign-in lockouts and daily limits, and I tested all of it, including two people taking the same name at once."

> "When I tested it, `terroristbomber` got through my first filter, so I added a second layer: an AI safety model with a written policy for a children's site. The word list is instant; the AI understands meaning. If the AI is busy, the name waits and isn't shown publicly until it passes, and any account with a bad name has to change it."

## Stage 4: your profile menu and Settings (December 2026)

### The problem

Once people had accounts, they needed somewhere to manage them: change a password, get a new recovery code if they lost theirs, and delete their account. The privacy page promised a Delete account button, and the UK's rules on personal data say people should be able to have their data removed.

### The fix

- **The badge menu.** Tapping your initial opens a menu with your username and year group, **Settings**, **Light / Dark** and **Sign out**. Light / Dark moved into the menu, so the top bar is tidier. Guests have no badge, so they keep the switch in the top bar.
- **The Settings page** (`settings.html`) has four cards:
  - **About you:** year group and how you like to learn. It's the same card as on Home (`_about_you.html`), so it's written once and used twice.
  - **Change password:** your current password, then the new one twice.
  - **Recovery code:** type your password to get a fresh code. The old one stops working.
  - **Delete account:** type your password, then nervous Ellie asks "Delete your account?" with **Keep my account** ready as the safe choice.

### How the code does it

- Every action checks your **current password** first, and wrong tries count towards the same 5-try lock as signing in, so a borrowed phone can't be used to guess it.
- **Signing out other devices.** Your sign-in lives in a signed cookie, and a cookie on someone else's phone can't be taken back. So every account has a number, `session_gen`, which is copied into the cookie when you sign in. Changing your password adds 1 to it. Every 2 minutes, each signed-in browser looks its account up again. If the numbers don't match, that browser is signed out. The browser you changed the password on gets the new number, so it stays signed in. A forgotten-password reset does the same.
- **Deleting for good.** `delete_everything()` removes the account and everything saved under its private id: notes, revision links, quizzes, answers, tips, scores and progress resets, plus its sign-in records. Another phone still signed in to the deleted account notices within 2 minutes and becomes a guest.
- **Without JavaScript,** the Delete button opens the same question as a page (`delete_account.html`). Only a form that says "yes" deletes anything.

### How it was tested

A test file (56 checks) changes passwords, confirms that the other device is signed out and this one isn't, gets new recovery codes and checks the old one stops working, and fills two accounts with notes, quizzes, answers, tips and links. It then deletes one and checks every row for that account is gone while the other account is untouched. A browser test (87 checks) uses the menu, the theme switch, Settings and the delete pop-up in light, dark and phone sizes, and once with JavaScript turned off.

### Words worth knowing

| Word | What it means here |
| --- | --- |
| Session | Being signed in. Here it's kept in a signed cookie in your browser |
| Revoking a session | Making a sign-in stop working, for example on a lost phone. The `session_gen` number does this |
| Right to erasure | The UK GDPR right to ask for your personal data to be deleted. Delete account does it straight away |
| Partial template | A small piece of a page (like `_about_you.html`) included in several pages, so it's written once |

### If someone asks you about it

> "Signed cookies can't be taken back from another device, so each account has a generation number. Changing your password bumps it, and every browser checks it every couple of minutes, so other devices get signed out. Delete account removes every row tied to the user's private id. I tested that one account's delete leaves everyone else's data untouched."

## Design tidy-up and a design critic (December 2026)

### The problem

The first screen led with "Try without an account", so a visitor's first choice was the one that doesn't keep their work. The pages were mostly empty grey, the GitHub and YouTube buttons floated over text on phones, and the score page hid what to revise below every answer.

### The fix

- **A design critic.** A separate AI agent, which hadn't seen the pages being made, marked screenshots of every page (laptop and phone, light and dark) against a written brief: one main action per screen, orange only for rewards, nothing covering text, everything usable on a phone. Round 1 gave the welcome screen 5/10. After the fixes, round 2 gave it 7.5/10, and its new findings were fixed too.
- **Welcome:** **Create account** and **Sign in** come first. "Just want a look first? Try without an account" sits under them as a quiet link. Below that are **How it works** (three steps) and **Why make an account?**
- **Doodles down the sides.** Faint line drawings of revision things (pencils, notebooks, books, rulers, calculators, lightbulbs) fill the empty space on wide screens. They never sit behind the page's column. They are fainter on quiz and form pages so nothing distracts you, and they fade out near the header, the footer and the screen edge. Phones have no side space, so they show none.
- **Home:** a short greeting, then **Last quiz** (with See result and Review notes) once you've taken one, then Add your notes, then About you. On phones the upload area is a short **Choose a file** button, and Make revision notes is full width.
- **Score page:** what to revise and how you did by topic come first, then the buttons, then your answers. Wrong answers stay open; right ones fold up behind a **Why** button.
- **Smaller things:** a footer on every page; dates like "24 Dec 2026, 9:20pm"; History rows with an arrow and a green or yellow score; the Erase buttons are now quiet red text with a bin; Leave quiz is a quiet link; Settings has **Appearance** (Same as my device, Light or Dark).

### How the code does it

- **The doodles** are one SVG tile made by a small script that places 20 icons on a grid, nudges and turns each a little at random, and draws them with thin blue lines. The page shows the tile twice, using CSS `::before` for the left side and `::after` for the right, with the right side moved half a tile down so the two sides don't match. A CSS **mask** (a see-through gradient) hides each layer everywhere except its side.
- **The footer stays at the bottom** of short pages because the page is a column (`display: flex`) and the main part grows to fill the space.
- **Same as my device** deletes the saved choice from the browser, so the page goes back to following the phone or computer's own light or dark setting.
- **A Windows bug fixed on the way:** Settings showed the join date with the format code `%-d`, which only works on Mac and Linux. On Windows it crashes. It now builds the date by hand, which works everywhere.

### How it was tested

Two new test files: 49 checks on the pages themselves (order of things on each page, the date format, folded answers, the Last quiz strip, the empty pages) and 28 browser checks (doodles on both sides at 1440px and none on a phone, the footer at the bottom of short pages, the quiz progress bar visible against the background, Appearance choices remembered and forgotten, phone buttons full width). Every older test still passes on SQLite and Postgres.

### Words worth knowing

| Word | What it means here |
| --- | --- |
| Design critic | A reviewer who judges a design against agreed rules. Here, a separate AI agent with a written brief |
| Visual hierarchy | Making the most important thing on a screen the easiest to see first |
| CSS mask | A see-through pattern laid over an element, so only parts of it show |
| Pseudo-element | `::before` and `::after`: extra layers CSS can draw on an element without changing the HTML |
| Empty state | What a page shows before there's anything in it, like History before your first quiz |

### If someone asks you about it

> "I had a separate AI agent critique screenshots of every page against a written brief, so the work wasn't marking itself. It scored the welcome screen 5 out of 10, I fixed what it found, and a second pass scored it 7.5. The side doodles are one SVG tile shown on two CSS layers with masks, so they never sit behind the content and don't appear on phones."


## Stage 3: Continue with Google (December 2026)

> **Status: parked.** This is built and tested, but it lives only on the `google-sign-in` branch and is not on the live site. On 25 Dec 2026 I decided the username sign-up is enough for now. The reasons: Google sign-in is only for 13 and over, school Google accounts are often blocked by the school, Google shows an "app is being tested" note until the app is verified (which needs a web address I own), and "no email, no real name" is a better privacy story for an app used by children.
>
> **To finish it later:**
> 1. **The button image.** Google's `signin-assets.zip` only has finished "Sign in with Google" buttons, not the "G" on its own. Either use Google's own button files unchanged (light and dark, with the words "Sign in with Google"), or get Google's standalone G logo file for the custom "Continue with Google" button. The page currently points at `static/google-g.svg`, which isn't there yet.
> 2. **The design critic's fixes.**
>    - On the "Nearly there!" page, show every missing item next to its field.
>    - Merge Settings' password, Google and recovery code cards into one "Signing in" card, so the password isn't asked for four times.
>    - On the recovery code page, say Google is another way back in.
>    - Keep the "or use a username" divider on one line on phones.
>    - Make the wording about 13+ and the email the same everywhere.
> 3. **Google Cloud.** Make the Web client with the three redirect URIs, and put `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` in `.env` and on Render.
> 4. **Before going public**, get a web address for Recall Rush and ask Google to verify the app, so the "being tested" note goes.

### The problem

Many pupils already have a Google account and don't want another password to remember. But Recall Rush is used by children, so it mustn't collect real names or emails, and the agreed plan says Google sign-in is for ages 13 and over.

### The fix

- **Continue with Google** on the Sign in and Create account pages, drawn the way Google's branding rules require: Google's own "G" file, Google Sans, Google's colours for light and dark.
- **The first time**, Google sends you back to a short "Nearly there!" page: your year group, a username (with the same live check and AI safety check), and a tick for "I'm 13 or over". No password or recovery code is needed, because Google is how you get back in.
- **Next time**, Continue with Google signs you straight in. Anything you made as a guest moves into your account, just like a normal sign-in.
- **Settings:** connect Google to an account you already have, disconnect it (only if you also have a password, so nobody gets locked out), or add a password to a Google-only account. A Google-only account deletes itself by typing its username instead of a password.
- **Friendly errors:** pressing Cancel at Google, a school Google account the school has blocked, or a sign-in that took too long all show a plain message, not a crash.

### How the code does it

- `google_auth.py` follows Google's "authorization code" flow for websites with a server (OpenID Connect):
  1. Continue with Google sends you to Google with our app's id and two random values, **state** and **nonce**, which are also kept in your session cookie.
  2. Google sends you back to `/auth/google/callback` with the state and a **one-time code**. If the state doesn't match the one we saved, we stop: that's how we know the sign-in was started by you, in this browser.
  3. Our server swaps the code for an **ID token**, talking straight to Google over HTTPS with our secret key. Google's guide says a token that arrives this way can be trusted without checking its signature, and we never accept a token from the browser.
  4. We check the token is from Google (`iss`), meant for our app (`aud`), not out of date (`exp`), and carries our nonce. Then we use only `sub`, Google's ID number for the account, which never changes.
- We ask Google for `openid email` (Google needs openid plus email or profile). The email isn't saved anywhere: only `sub`, in a new column `accounts.google_sub` with a **unique index**, so one Google account can only ever belong to one Recall Rush account.
- A Google-only account stores an empty password and recovery code. An empty one never matches anything, so nobody can sign in to it with a password.
- On Render, requests reach the app inside Render's network as plain `http`, so the address we give Google is always built with `https` there. Otherwise Google would refuse it, because the address must match the one saved in Google Cloud exactly.
- The keys, `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`, live in `.env` on the laptop and in Render's Environment. Without them the Google button simply doesn't show.

### How it was tested

A fake Google stands in for the real one, because tests must never sign in to real Google accounts. 99 checks test every rule on Google's answer (wrong issuer, wrong app, out of date, wrong nonce, broken tokens, Google unreachable). They also cover a wrong or reused state, Cancel, school blocks, the first-time page with every mistake, signing back in, guest work moving, a Google-only account refusing passwords, two tabs racing with the same Google account, the daily new-account limit, and all of Settings. 36 browser checks press the real buttons on a phone, in light and dark, with a pretend Google that sends you straight back. They check Google's colours, font and spacing, and that nothing scrolls sideways.

### Words worth knowing

| Word | What it means here |
| --- | --- |
| OAuth / OpenID Connect | The standard way one website lets you sign in with your account on another, without giving it your password |
| Authorization code | A one-time code Google gives the browser, which only our server (with its secret) can swap for the real answer |
| ID token | Google's signed note saying who you are. Its middle part holds the facts ("claims") |
| State | A random value that proves the sign-in coming back is the one this browser started (stops "login CSRF") |
| Nonce | A random value inside the ID token, so an old token can't be replayed |
| `sub` | "Subject": Google's ID number for a Google account. It never changes, unlike an email address |
| Redirect URI | The exact address Google is allowed to send people back to, saved in Google Cloud |

### If someone asks you about it

> "I added Sign in with Google using the OpenID Connect code flow written by hand, without a library, so I understand every step. The state value stops someone else starting a sign-in for you, the code is swapped server to server with our secret, and I check the issuer, audience, expiry and nonce before trusting it. I only store Google's `sub`, never the email, because the users are children, and a unique index makes sure one Google account maps to one user."
