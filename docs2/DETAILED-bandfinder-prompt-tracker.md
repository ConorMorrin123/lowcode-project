# Band Finder — Detailed Prompts Tracker

Every prompt I gave the AI assistant (Claude Code) while building the new Band Finder project, with the exact prompt and the exact answer. Newest entries go at the bottom.

The short version, with summaries only, is `docs2/bandfinder-prompts-tracker.md`.

---

## Prompt 1 — Build the app from the specification

### Exact prompt

````text
Log every prompts from now on in docs2/bandfinder-prompts-tracker.md.

Here is the specification for a website I want to build:

# Band Finder — Specification

## Purpose
I struggle to find real musicians around my level to play with. I find that current Irish-based "musician search" pages are out of date and hard to use. I want to create a web page where a user can make a clear profile that shows their current musical ability, plus a forum where users can post and filter to find the right musicians to get in contact with, whether serious or casual. Filters help people find the right people to connect with.

## Entities
### User
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| username | TEXT | Required, UNIQUE, max 200 characters |
| email | TEXT | Required, UNIQUE |
| password_hash | TEXT | Required. Only a hashed password is stored, never the real password |
| bio | TEXT | Optional |
| photo | TEXT | Optional. The file name or path of the profile photo |
| genre_id | INTEGER | Optional, FOREIGN KEY |
| age_range | TEXT | Optional, CHECK one of: `under 18`, `18-25`, `26-35`, `36-45`, `46+` |
| years_playing | INTEGER | Optional, CHECK `>= 0` |
| influences | TEXT | Optional. Free text, for example "Radiohead, The Cure" |
| county_id | INTEGER | Optional, FOREIGN KEY |
| commitment | TEXT | Optional, CHECK one of: `casual`, `serious` |

### Post
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| user_id | INTEGER | Required, FOREIGN KEY |
| title | TEXT | Required, max 200 characters |
| description | TEXT | Required |
| county_id | INTEGER | Required, FOREIGN KEY |
| commitment | TEXT | Required, CHECK one of: `casual`, `serious` |
| created_at | TEXT | Required, defaults to the current date and time |

### Comment
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| post_id | INTEGER | Required, FOREIGN KEY |
| user_id | INTEGER | Required, FOREIGN KEY |
| body | TEXT | Required, cannot be empty |
| created_at | TEXT | Required, defaults to the current date and time |

### County
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| county_name | TEXT | Required, UNIQUE |

### Genre
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| genre_name | TEXT | Required, UNIQUE |

### User Instrument
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| user_id | INTEGER | Required, FOREIGN KEY |
| instrument_name | TEXT | Required |
| instrument_skill_level | TEXT | Required, CHECK one of: `beginner`, `intermediate`, `advanced`, `professional` |

The same user cannot list the same instrument twice: UNIQUE.

## Routes
| Method | Path | Login needed? | Does |
|---|---|---|---|
| GET | / | No | Landing page. Redirects to /posts if already logged in |
| GET | /register | No | Show the sign-up form |
| POST | /register | No | Create a user, log them in, redirect to /profile/edit |
| GET | /login | No | Show the login form |
| POST | /login | No | Check username and password, redirect to /posts |
| POST | /logout | Yes | Log out, redirect to / |
| GET | /musicians | Yes | List musicians. Filters: instrument, skill level, genre, county, age range, commitment |
| GET | /users/<id> | Yes | Show one user's profile, instruments and posts. 404 if not found |
| GET | /profile/edit | Yes | Form to edit your own profile |
| POST | /profile/edit | Yes | Save your profile, redirect to /users/<your id> |
| POST | /profile/instruments | Yes | Add an instrument and skill level to your profile, redirect back |
| POST | /profile/instruments/<id>/delete | Yes | Remove one of your instruments, redirect back. 404 if it is not yours |
| GET | /posts | Yes | List all posts, newest first. Filters: county, commitment |
| GET | /posts/new | Yes | Form to create a post |
| POST | /posts | Yes | Create a post, redirect to /posts/<id> |
| GET | /posts/<id> | Yes | Show one post and its comments, oldest comment first. 404 if not found |
| POST | /posts/<id>/comments | Yes | Add a comment, redirect back to /posts/<id> |
| POST | /posts/<id>/delete | Yes | Delete your own post, redirect to /posts. 404 if not found, 403 if not yours |

## Technical constraints
- Python 3.11+, Flask 3.x
- SQLite via the standard library `sqlite3` (no ORM)
- Every connection runs 'PRAGMA foreign_keys = ON'
- Jinja2 templates in 'templates/', with one base template
- Simple login with username and password. Passwords are hashed with Werkzeug, which comes with Flask
- The secret key comes from an environment variable, never from the code
- No JavaScript framework

## Out of scope (for now)
Private messaging, email notifications, an API (Spotify, Soundcloud etc.)

Build this application. Give me every file separately, with its full path. Do not explain the code.
````

### Exact answer

Before building, the assistant asked three questions (the project rules say it must not choose ON DELETE behaviour itself):

| Question | My answer |
|---|---|
| When a User account is deleted, what should happen to their Posts, Comments and Instruments? (Options: CASCADE all / RESTRICT) | CASCADE all |
| When a Post is deleted (POST /posts/<id>/delete), what should happen to its Comments? (Options: CASCADE / RESTRICT) | CASCADE |
| When a County or Genre is deleted, what should happen to users and posts that point at it? (Options: RESTRICT / SET NULL) | RESTRICT |

Final answer:

I built Band Finder in `bandfinder/` and added this prompt to [docs2/bandfinder-prompts-tracker.md](../docs2/bandfinder-prompts-tracker.md). All 86 tests pass under `unittest`. I haven't run them under `pytest`, because it isn't installed in `.venv`. Nothing is committed.

**Files**
- [bandfinder/app.py](app.py)
- [bandfinder/db.py](db.py)
- [bandfinder/requirements.txt](requirements.txt)
- [bandfinder/README.md](README.md)
- [bandfinder/.gitignore](.gitignore)
- [bandfinder/schema/001_initial.sql](schema/001_initial.sql)
- [bandfinder/schema/002_seed_counties_and_genres.sql](schema/002_seed_counties_and_genres.sql)
- [bandfinder/docs/data-model.md](docs/data-model.md)
- [bandfinder/templates/base.html](templates/base.html)
- [bandfinder/templates/landing.html](templates/landing.html)
- [bandfinder/templates/register.html](templates/register.html)
- [bandfinder/templates/login.html](templates/login.html)
- [bandfinder/templates/error.html](templates/error.html)
- [bandfinder/templates/musicians.html](templates/musicians.html)
- [bandfinder/templates/user.html](templates/user.html)
- [bandfinder/templates/profile_edit.html](templates/profile_edit.html)
- [bandfinder/templates/posts.html](templates/posts.html)
- [bandfinder/templates/post_new.html](templates/post_new.html)
- [bandfinder/templates/post.html](templates/post.html)
- [bandfinder/static/style.css](static/style.css)
- [bandfinder/tests/helpers.py](tests/helpers.py)
- [bandfinder/tests/test_constraints.py](tests/test_constraints.py)
- [bandfinder/tests/test_app.py](tests/test_app.py)

**To run it** (from the `bandfinder` folder; `bandfinder.db` has already been created):
```powershell
$env:SECRET_KEY = "any-long-random-text"
```
```powershell
python app.py
```

The delete rules follow your answers: deleting a user also deletes their posts, comments and instruments; deleting a post also deletes its comments; a county or genre that is still in use can't be deleted. These are recorded in `docs/data-model.md`.

### Decisions I made that you did not specify
- **Folder and database name:** the app lives in `bandfinder/` and uses `bandfinder.db`, not `app.db`. The old `bandfinder/app.db` from the deleted project is still there and is no longer used. I didn't touch it.
- **Database location:** it can be changed with a `BANDFINDER_DB` environment variable.
- **Table names:** `user`, `post`, `comment`, `county`, `genre`, `user_instrument`.
- **Upper/lower case:** usernames, emails, county names, genre names and instrument names are compared ignoring case. So "Ana" and "ana" count as the same username, and "Guitar" and "guitar" count as the same instrument.
- **Blank text:** required text can't be empty or only spaces.
- **Emails** must contain an `@`.
- **Years playing** must be a whole number, 0 or more.
- **Passwords** must be at least 8 characters.
- **Seed lists:** all 32 counties of Ireland, and 17 genres I picked.
- **Photos:** uploaded files saved to `static/uploads/` (kept out of Git), PNG/JPG/GIF/WEBP only, 2 MB limit. Each gets a random file name, and the old photo is deleted when you upload a new one.
- **Times** are stored and shown in UTC.
- **Profile contact:** the profile page shows the user's email, so people can get in touch.
- **Instrument filter** matches part of a name, so "drum" finds "Drums".
- **Login page:** if you're not logged in, protected pages send you to `/login`.
- **Error handling:** I added a 413 "file too big" page, and the same bad username/password message is shown whether the username or the password is wrong.
- **Database indexes** on the foreign key columns.
- **No CSRF protection** on the forms. It wasn't in the spec, and it would need an extra library or a lot of extra code.

---

## Prompt 2 — Hold off on committing

### Exact prompt

````text
Not yet
````

(Answer to the question "Commit Band Finder to feature/bandfinder2-task-app?")

### Exact answer

OK, I haven't committed anything. The Band Finder files are still uncommitted in `bandfinder/`. Ask me whenever you want them committed.

I added this reply to `docs2/bandfinder-prompts-tracker.md` as Prompt 2.

### Decisions I made that you did not specify
None.

---

## Prompt 3 — How to run the app

### Exact prompt

````text
Please give me instructions on how to run the application
````

### Exact answer

Here's how to run Band Finder in PowerShell.

**1. Go to the app's folder**
```powershell
cd C:\Users\morrinc\Documents\lowcode-project\bandfinder
```

**2. Turn on the project's virtual environment.** You'll see `(.venv)` at the start of the prompt when it's on.
```powershell
..\.venv\Scripts\Activate.ps1
```
If Windows says running scripts is disabled, run this once, then try again:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**3. Install Flask.** Flask 3.1 is already in `.venv`, so this just checks it's there.
```powershell
pip install -r requirements.txt
```

**4. Create or update the database.** I've already created `bandfinder.db`, so it should say it's up to date. Run it again whenever a new migration file is added.
```powershell
python ..\tools\migrate.py bandfinder.db
```

**5. Set the secret key.** You have to do this each time you open a new PowerShell window. Replace the text with any long random words of your own.
```powershell
$env:SECRET_KEY = "replace-with-your-own-long-random-text"
```

**6. Start the app**
```powershell
python app.py
```

**7. Open the site:** go to http://127.0.0.1:5000 in your browser. Click **Sign up** to make an account, then fill in your profile and add your instruments.

**8. Stop the app:** press **Ctrl + C** in the PowerShell window.

**Running the tests (optional)**
```powershell
python -m unittest discover tests
```
To run them with `pytest` as well, install it first with `pip install pytest`, then run `pytest`.

**If something goes wrong**
- **"Set the SECRET_KEY environment variable…"**: you skipped step 5, or opened a new window. Do step 5 again.
- **"no such table"**: the database wasn't created. Do step 4 from inside the `bandfinder` folder.

I added this prompt to `docs2/bandfinder-prompts-tracker.md` as Prompt 3.

### Decisions I made that you did not specify
None.

---

## Prompt 4 — Run instructions for Git Bash

### Exact prompt

````text
Please give me these command in GIT Bash
````

### Exact answer

Here are the same steps for Git Bash.

**1. Go to the app's folder**
```bash
cd /c/Users/morrinc/Documents/lowcode-project/bandfinder
```

**2. Turn on the project's virtual environment.** You'll see `(.venv)` in the prompt when it's on.
```bash
source ../.venv/Scripts/activate
```

**3. Install Flask.** It's already in `.venv`, so this just checks it's there.
```bash
pip install -r requirements.txt
```

**4. Create or update the database.** It should say it's already up to date.
```bash
python ../tools/migrate.py bandfinder.db
```

**5. Set the secret key.** You have to do this each time you open a new Git Bash window. Replace the text with any long random words of your own.
```bash
export SECRET_KEY="replace-with-your-own-long-random-text"
```

**6. Start the app**
```bash
python app.py
```

**7. Open the site:** go to http://127.0.0.1:5000 in your browser.

**8. Stop the app:** press **Ctrl + C** in the Git Bash window.

**Running the tests (optional)**
```bash
python -m unittest discover tests
```

**If something goes wrong**
- **`python: command not found`**, or nothing happens: try `py` instead of `python`. Or skip step 2 and run `../.venv/Scripts/python.exe app.py` (it works the same for the other commands).
- **"Set the SECRET_KEY environment variable…"**: do step 5 again in the same window you start the app from.

I added this prompt to `docs2/bandfinder-prompts-tracker.md` as Prompt 4.

### Decisions I made that you did not specify
None.

---

## Prompt 5 — Create the Week 3 review file

### Exact prompt

````text
Create a file week03-review.md in the folder docs2/.  

Insert this following template: 

# Week 3 — AI Code Review
 
Reviewed by: <which assistant>    Date: <date>
 
## Findings
 
| # | File:line | What it says is wrong | Is it real? | Action |
|---|---|---|---|---|
| 1 | app.py:47 | SQL built with an f-string | yes — tried /task/1 OR 1=1 | LEAVING IT (week 8) |
| 2 | app.py:12 | secret_key is hardcoded | yes | leaving for now |
| 3 | app.py:31 | no length check on title | yes | fixed, commit abc123 |
| 4 | app.py:? | "missing CSRF protection" | no — no login, no state-changing GET | none |
 
## What I fixed, and why
(two or three sentences per fix)
 
## What I am knowingly leaving, and why
(this is not a failing — naming it is the point)
 
## What the reviewer got wrong
(reviewers hallucinate too. Did it invent a problem, or miss an obvious one?)

Dont change any of the content.
````

### Exact answer

I created [docs2/week03-review.md](docs2/week03-review.md) with your template exactly as you gave it, with no changes. I also added this prompt to `docs2/bandfinder-prompts-tracker.md` as Prompt 5. Nothing is committed.

### Decisions I made that you did not specify
None.

---

## Prompt 6 — Fix the username length finding

### Exact prompt

````text
Could you fix this error:
app.py:126	Username length check allows up to 200 characters in Python, but DB schema restricts it to 3–30 characters	yes	fixed, updated Python validation limit to 30
````

### Exact answer

I didn't change anything, because this finding isn't real in the current code.

- **`app.py:126` is the wrong line.** It's the 403 "not allowed" error page, which has nothing to do with usernames.
- **Python and the database already agree.** The username check is at [app.py:161](bandfinder/app.py:161) and allows up to 200 characters. The database rule at [schema/001_initial.sql:19](bandfinder/schema/001_initial.sql:19) allows 1–200 characters too. I also checked the real `bandfinder.db`, and it has the same 200 rule.
- **200 is what your spec asks for:** "username: Required, UNIQUE, max 200 characters".
- **The 3–30 rule came from the old Band Finder project you deleted.** That project had a migration called `002_username_rules_and_login_limits.sql`, so the reviewer was probably looking at old code or got mixed up.

The suggested fix would make things worse. Changing only Python to 30 would make Python and the database disagree, which is the very problem the finding describes.

If you do want 3–30, I'd change it everywhere: a new migration `003_username_length.sql` (we can't edit 001), the Python check, the sign-up form, the tests, and the spec.

For your review table, this row could read: "no — Python and DB both allow 1–200, matching the spec; 3–30 was from the deleted old project | none". It also belongs under "What the reviewer got wrong", because the reviewer invented a database rule that doesn't exist.

I added this prompt to `docs2/bandfinder-prompts-tracker.md` as Prompt 6.

### Decisions I made that you did not specify
None. I didn't change anything.

(The assistant then asked: "Keep the 200-character limit, or change usernames to 3–30 characters?")

---

## Prompt 7 — Change usernames to 3–30 characters

### Exact prompt

````text
Change to 3–30
````

### Exact answer

Usernames now have to be 3–30 characters, in both the database and the app. All 91 tests pass, and the new rule is applied to `bandfinder.db`. Nothing is committed.

**What I changed**
- **New migration:** [schema/003_username_length.sql](bandfinder/schema/003_username_length.sql). I didn't edit 001; I added a new file instead.
  - SQLite can't change a CHECK rule on a table that already exists. The usual workaround is to rebuild the table, but here that would delete every post, comment and instrument, because of your CASCADE rules. So two triggers hold the rule instead: one blocks new users with a bad username, and one blocks changing a username to a bad length.
  - If any existing username breaks the new rule, the migration stops and changes nothing.
- **Python check:** sign-up in [app.py](bandfinder/app.py) now rejects usernames under 3 or over 30 characters, with the friendly message "Usernames must be 3-30 characters." The same message shows if the database itself rejects one.
- **Sign-up form:** [register.html](bandfinder/templates/register.html) now says "Username (3–30 characters)", and the browser blocks lengths outside that range.
- **Tests:**
  - The database rejects 2 and 31 characters, and accepts 3 and 30.
  - Changing an existing username to a bad length is blocked.
  - The sign-up page keeps you on the form with the message.
- **Docs:** [docs/data-model.md](bandfinder/docs/data-model.md) and [docs2/band-finder-specifications.md](docs2/band-finder-specifications.md) now say 3–30.

I added this prompt to `docs2/bandfinder-prompts-tracker.md` as Prompt 7.

### Decisions I made that you did not specify
- **Triggers rather than a CHECK rule**, so that no posts are deleted. The database still holds the rule.
- **The migration stops if old data breaks the rule**, rather than fixing or deleting those usernames.
- **Length is counted after trimming spaces** from the start and end in the app. The database counts the name exactly as it's saved.
- **I updated your spec file**, as listed in my earlier reply, so it matches the code.
- **I didn't update `docs2/week03-review.md`**, because you didn't ask me to. Your row says "updated Python validation limit to 30", but the actual fix is "added migration 003 + Python check 3–30", so you may want to edit that.

---

## Prompt 8 — Create this detailed tracker

### Exact prompt

````text
can you create another prompts tracker .md file. I want this one to be a more detailed file. Include the exact prompt and the exact answer in this file. Track it from the beginning of this new band finder project. Name the file DETAILED-bandfinder-prompt-tracker.md
````

### Exact answer

I created [docs2/DETAILED-bandfinder-prompt-tracker.md](docs2/DETAILED-bandfinder-prompt-tracker.md). It has every prompt from the start of this Band Finder project (Prompts 1–8), each with your exact words and my exact reply.

- For Prompt 1, it also includes the three delete-rule questions I asked you and your answers, since they were part of that reply.
- From now on I'll add every new prompt to both trackers: the short one and this detailed one.

The short tracker, `docs2/bandfinder-prompts-tracker.md`, now has this prompt as Prompt 8.

Separately, I saw you filled in `docs2/week03-review.md`. Gemini's findings 1–4 aren't real either: the schema does have `genre_id`, `photo`, `instrument_name`, `instrument_skill_level`, `county_name` and `genre_name`, exactly as the code uses them. Finding 6 is correctly marked "no", because every query is parameterised. I can explain each one if that would help.

### Decisions I made that you did not specify
- **The prompts include the full pasted text**, such as the whole spec and the review template, shown in grey code boxes.
- **The replies are my final messages to you**, not my working steps such as running commands.
- **Prompt 8's reply is this message**, written into the file before I sent it.

---

(The prompt about drawing the ERD diagram was not tracked, because I asked for it not to be.)

---

## Prompt 9 — Data model interview

### Exact prompt

````text
Track prompts from now on back in bandfinder-prompts-tracker. 

You are helping me design the data model for my app. I am not a professional developer.
Read AGENTS.md first.

My app:  I struggle to find bandmates to play with. I find current online webpages like Boards.ie and BandMix are outdated. I want to create a webpage where a user can create a profile with information about what they play, their playing level and what their location is, genre, dedication etc. I want the user to be able to post on a forum to help them find similar players. I also want many different filter options to narrow down their search and find simialr players with location, expirenece, genre etc

My paper sketch has these things in it: User, County, Instrument, Genre, Post, Comment

Interview me about my data. Rules:
- Ask ONE question at a time and wait for my answer.
- Use plain English, no jargon. If you must use a database word, explain it in brackets.
- Ask about: what each thing is, which details are required, what must never be duplicated,
  which values are only allowed from a fixed list or within limits, how the things connect,
  and what should happen to connected records when something is deleted.
- Do NOT write any code, SQL or schema.
- Do NOT decide anything for me. If I am unsure, give me the options and what each means.
- Stop after about 10 questions.

When the interview is finished, draft docs/data-model.md using the template already in that
file. Fill in the tables, the relationships, the delete rule section (with MY reason in my
words) and a Mermaid erDiagram. Mark anything you guessed with "(GUESS: please check)".
Then list any decision you made that I did not specify.
````

### Exact answer

Got it: from now on I'll log prompts only in `docs2/bandfinder-prompts-tracker.md`, and this one is Prompt 9 there. The detailed tracker stops at Prompt 8.

I've read `AGENTS.md`. One thing to note before we start: your prompt says to draft `docs/data-model.md`, but that file holds your finished **album club** data model. The empty template is in `docs2/data-model.md`. I'll write the Band Finder draft there, so the album club work isn't touched. Tell me if you'd rather it went somewhere else.

Let's start the interview. I'll ask one question at a time.

**Question 1 of about 10: Who is a "User"?**

Is each user always **one person** (a single musician making their own profile)? Or should a **band** also be able to sign up as a user, for example "The Wild Cats, looking for a drummer"?

- **Only single people:** a band would just be one member posting on the forum for the others.
- **People and bands:** bands get their own kind of profile, which adds more to the design.

### Decisions I made that you did not specify
- **I'll write the draft into `docs2/data-model.md`** (the empty template) instead of `docs/data-model.md`, which already holds the album club model.

---

## Prompt 10 — Keep the detailed tracker, answer 1

### Exact prompt

````text
Still also now tarck in the detailed prompt document too.

Yes the folder docs2/ is where the Band Finder app data model should be.

A1. A single user.

Ask me more questions maybe up to 20.
````

### Exact answer

OK, I'll log every prompt in both trackers again: the short one and the detailed one. I've added Prompt 9 (the interview prompt) and this one, Prompt 10, to the detailed tracker too.

Noted: the Band Finder data model goes in `docs2/data-model.md`, and a user is always **one person**. I'll ask up to 20 questions.

**Question 2 of up to 20: Instruments**

Your sketch has **Instrument** as its own thing. When a user adds an instrument to their profile, how should they pick it?

- **From a fixed list** (a dropdown such as Guitar, Bass, Drums, Vocals, Keyboard…): spelling is always the same, so the filters work well. "Drums" never turns up as "drum kit" or "drumz". You would choose the list, and only you (the admin) could add new instruments.
- **By typing anything they like:** more freedom, but the same instrument can be spelled many ways, which makes filtering less reliable.

### Decisions I made that you did not specify
None.

---

## Prompt 11 — Interview answer 2

### Exact prompt

````text
A2. Fixed list, yes an admin can add new ones.
````

### Exact answer

Noted: instruments come from a **fixed list**, and an **admin** can add new instruments to it. (I'll ask about admins later, since that means some users have extra powers.)

**Question 3 of up to 20: Playing level**

Should a user have a playing level **for each instrument**, or **one level overall**?

- **One level per instrument:** for example, "Guitar: advanced, Drums: beginner". This is more accurate, because most people are better at one instrument than another. A search for "advanced drummers" would then only find people who are advanced *at drums*.
- **One level overall:** for example, "intermediate musician". It's simpler, but a search for "advanced drummers" could find someone who is advanced at guitar and a beginner at drums.

### Decisions I made that you did not specify
None.

---

## Prompt 12 — Interview answer 3

### Exact prompt

````text
A3. A level for each instrument they choose.
````

### Exact answer

Noted: each instrument a user adds has its **own playing level**, for example "Guitar: advanced, Drums: beginner".

**Question 4 of up to 20: Which playing levels are allowed?**

A level should come from a short fixed list, so everyone uses the same words and the filters work. Which list do you want?

- **Beginner, Intermediate, Advanced, Professional.** This is the list in your Band Finder spec.
- **Beginner, Intermediate, Advanced.** Shorter, with no separate "professional" level.
- **Your own list.** For example, you could add "Learning" before Beginner, or "Session musician".

### Decisions I made that you did not specify
None.

---

## Prompt 13 — Interview answer 4

### Exact prompt

````text
Beginner, Intermediate, Advanced, Professional.
````

### Exact answer

Noted: the playing levels are **Beginner, Intermediate, Advanced, Professional**, and no other values are allowed.

**Question 5 of up to 20: Can a user add the same instrument twice?**

For example, could someone add "Guitar: beginner" and also "Guitar: advanced" to their profile?

- **No, each instrument only once.** If their level changes, they update it or remove and re-add it. The database would block a second "Guitar" for the same person (this is called a UNIQUE rule: a rule that stops a value repeating).
- **Yes, it's allowed.** This might make sense if you later split instruments up, like "Guitar (lead)" and "Guitar (rhythm)". But it could also leave a profile showing two different levels for the same instrument.

### Decisions I made that you did not specify
None.

---

## Prompt 14 — Interview answer 5

### Exact prompt

````text
No, each instrument only once.
````

### Exact answer

Noted: a user can list **each instrument only once**.

**Question 6 of up to 20: What must every user fill in?**

Here are the details a user profile could have. For each one, tell me whether it's **required** (they can't save the profile without it) or **optional** (they can leave it blank).

| Detail | Example |
|---|---|
| Username | `drummer_dave` |
| Email | `dave@example.com` |
| Password | (stored scrambled, never as plain text) |
| County | Dublin |
| Genre | Rock |
| Age range | 18-25 |
| Years playing | 6 |
| Commitment | Casual or Serious |
| Bio | "I've played in two covers bands…" |
| Profile photo | a picture file |
| Influences | "Radiohead, The Cure" |
| At least one instrument | Guitar: advanced |

A tip to help you decide: **required** details make the filters more useful, because nobody is missing from a "Dublin" search for having left County blank. But every required detail makes signing up a little slower. Some sites ask for only the basics (username, email, password) at sign-up, and ask for the rest on the profile page afterwards.

### Decisions I made that you did not specify
None.

---

## Prompt 15 — Interview answer 6

### Exact prompt

````text
Username	 = required
Email	= required
Password	(stored scrambled, never as plain text) = required
County	 = required
Genre	 = required
Age range = required
Years playing	 = optional 
Commitment	Casual or Serious = optional
Bio	 = optional
Profile photo	a picture file = optional
Influences	 = optional
At least one instrument	Guitar: advanced = required
````

### Exact answer

Noted:

- **Required:** username, email, password, county, genre, age range, and at least one instrument.
- **Optional:** years playing, commitment, bio, profile photo, influences.

One thing to know: **"at least one instrument"** is different from the others. Instruments are stored in a separate list, linked to the user. The database can easily say "this box can't be empty", but it can't easily say "this user must have at least one row in another list". So that rule would be checked by the **app** on the sign-up form, rather than by the database. Everything else on the required list can be enforced by the database itself.

**Question 7 of up to 20: One genre or several?**

Since genre is required, should a user pick **one** genre or **several**?

- **One main genre:** for example, "Rock". Simple, and it's what your spec has now. But someone who plays both jazz and funk has to choose one, and won't show up in searches for the other.
- **Several genres:** for example, "Rock, Indie, Punk". More accurate for most musicians, and better for filters. The database would then need a separate linking list between users and genres, the same way instruments work.

### Decisions I made that you did not specify
None.

---

## Prompt 16 — Interview answer 7

### Exact prompt

````text
The rule in the app at sign-up is ok with me.

A7. Several genres
````

### Exact answer

Noted:

- The **app** checks for at least one instrument on the sign-up form.
- A user picks **several genres**. Because genre is required, they must pick **at least one**, which the app checks in the same way as instruments.

I've assumed a user can pick **each genre only once**, the same as instruments. It wouldn't make sense to list "Rock" twice. Tell me if you see it differently.

**Question 8 of up to 20: Where does the genre list come from?**

- **A fixed list that only an admin can add to** (like instruments): for example Rock, Indie, Jazz, Metal, Irish Traditional… Spelling is always the same, so filters work well.
- **Users can type their own genres:** more freedom, but "Hip-Hop", "hip hop" and "HipHop" would all count as different genres in a search.

### Decisions I made that you did not specify
- **Each genre can be picked only once per user** (GUESS: please check).

---

## Prompt 17 — Interview answer 8

### Exact prompt

````text
A fixed list. admin can add new genres if needed.
````

### Exact answer

Noted: genres come from a **fixed list**, and an **admin** can add new genres when needed.

**Question 9 of up to 20: Which counties?**

County is required, and I'm treating it as a fixed list too, because a user can only live in real places. Which counties should be on the list?

- **All 32 counties on the island of Ireland**, including the 6 in Northern Ireland (Antrim, Armagh, Derry, Down, Fermanagh, Tyrone). Useful if musicians near the border might want to play together.
- **Only the 26 counties in the Republic of Ireland.**
- **Something else**, for example adding "Outside Ireland" for people who are moving home or living abroad.

### Decisions I made that you did not specify
- **County is a fixed list** (GUESS: please check). Your earlier answers point that way, but you didn't say it directly.

---

## Prompt 18 — Interview answer 9

### Exact prompt

````text
32 counties. Only Ireland
````

### Exact answer

Noted: county is a fixed list of **all 32 counties on the island of Ireland**, and nothing outside Ireland.

**Question 10 of up to 20: Who are the admins?**

You've said an admin can add new instruments and genres. How should admins work?

- **A normal user with an "admin" switch:** every account has a yes/no setting, which is "no" for everyone except you (and anyone you choose). Admins still have a normal profile and can post and comment like everyone else.
- **Separate admin accounts:** admins are a different kind of account that only manages the lists, with no musician profile.

### Decisions I made that you did not specify
None.

---

## Prompt 19 — Interview answer 10

### Exact prompt

````text
A normal user with an "admin" switch. They would have an (admin) beside their username to differentiate.
````

### Exact answer

Noted: an admin is a **normal user with an "admin" switch** (yes/no). It's "no" for everyone by default. Admins show **"(admin)"** beside their username, and still have a normal profile.

**Question 11 of up to 20: What's in a forum post?**

For each detail below, tell me whether a post should have it as **required**, **optional**, or **not at all**.

| Detail | Example |
|---|---|
| Title | "Drummer wanted for indie band" |
| Description | "We gig around Dublin most weekends…" |
| County | Dublin |
| Commitment | Casual or Serious |
| Instrument(s) wanted | Drums, Bass (picked from your instrument list) |
| Genre(s) | Indie, Rock (picked from your genre list) |
| Date and time posted | filled in automatically, so the newest posts can be shown first |

Adding **instruments wanted** and **genres** to posts would let people filter posts by them, for example "show me posts looking for a bassist". Without them, a post only says what it wants in its description, which can't be filtered.

### Decisions I made that you did not specify
- **Admin is "no" by default for new accounts** (GUESS: please check).

---

## Prompt 20 — Interview answer 11

### Exact prompt

````text
Title	"Drummer wanted for indie band" = required
Description	"We gig around Dublin most weekends…" = required
County	Dublin = required
Commitment	Casual or Serious = optional
Instrument(s) wanted	Drums, Bass (picked from your instrument list) = required
Genre(s)	Indie, Rock (picked from your genre list) = optional
Date and time posted	filled in automatically, so the newest posts can be shown first = required
````

### Exact answer

Noted. A post has:

- **Required:** title, description, county, at least one instrument wanted, and the date and time posted (filled in automatically).
- **Optional:** commitment, genres.

As with instruments at sign-up, **"at least one instrument wanted"** is checked by the **app** when the post is created, because it lives in a separate linked list.

**Question 12 of up to 20: Limits**

Some details need a sensible limit, so nobody enters something silly (a 10,000-character username, or "500 years playing"). The database can check these with a CHECK rule (a rule that only allows values within limits). For each one, keep my suggestion, or give your own number:

| Detail | Suggestion | Why |
|---|---|---|
| Username length | 3–30 characters | You already chose this for the app last week |
| Post title length | up to 200 characters | From your spec |
| Post description length | up to 5,000 characters | Long enough for a detailed post, short enough to read |
| Bio length | up to 1,000 characters | A short "about me" |
| Comment length | up to 2,000 characters | A reply, not an essay |
| Years playing | 0 to 80 | Can't be negative; 80 covers anyone realistic |

You can also say **"no limit"** for any of them.

### Decisions I made that you did not specify
- **The suggested numbers in the table** (5,000, 1,000, 2,000 and 80) are my own ideas, for you to accept or change.

---

## Prompt 21 — Interview answer 12

### Exact prompt

````text
I agree with all, maybe shorten comments to 1500.
````

### Exact answer

Noted. The limits are:

| Detail | Limit |
|---|---|
| Username | 3–30 characters |
| Post title | up to 200 characters |
| Post description | up to 5,000 characters |
| Bio | up to 1,000 characters |
| Comment | up to **1,500** characters |
| Years playing | 0 to 80 |

**Question 13 of up to 20: What must never be repeated?**

I expect **usernames** and **emails** must be unique (no two accounts can share one). Is that right? And should **upper and lower case count as the same**?

- **Yes, case doesn't matter:** "Dave" and "dave" count as the same username, so the second person is told it's taken. This stops two users who look identical on screen. The same goes for emails: "Dave@Example.com" and "dave@example.com" would be the same email.
- **No, case matters:** "Dave" and "dave" can be two different people, which could be confusing on the forum.

### Decisions I made that you did not specify
None.

---

## Prompt 22 — Interview answer 13

### Exact prompt

````text
emails and usernames must be unique.
Yes, case doesn't matter.
````

### Exact answer

Noted: **usernames** and **emails** must be unique, and **upper and lower case count as the same** ("Dave" = "dave").

Now for the delete rules. I need your reason in your own words for each one, because it goes into the data model.

**Question 14 of up to 20: When a user deletes their account…**

…what should happen to the things connected to them: their **posts**, their **comments** (including comments on other people's posts), and their **instrument and genre choices**?

- **CASCADE (delete them too):** everything they made disappears with the account. Good for privacy, but a reply thread can have gaps where their comments used to be.
- **RESTRICT (block the delete):** the account can't be deleted until they've deleted their posts and comments themselves first.
- **SET NULL (keep them, but empty the link):** their posts and comments stay, shown as written by "deleted user". The conversation stays readable, but their words remain on the site after they leave.

You can also choose differently for different things. For example: delete their instruments and genres, but keep their comments as "deleted user". (For the last build you chose CASCADE for everything, but you're free to choose again here.)

**Please give me your choice, and your reason.**

### Decisions I made that you did not specify
None.

---

## Prompt 23 — Interview answer 14

### Exact prompt

````text
SET NULL. I want their posts and comments stay, shown as written by "deleted user"
````

### Exact answer

Noted: when a user deletes their account, their **posts and comments stay**, shown as written by **"deleted user"** (SET NULL). Your reason, in your words: *"I want their posts and comments stay, shown as written by 'deleted user'."*

This means the "written by" link on posts and comments has to be **allowed to be empty**. So "who wrote it" is required when the post or comment is created, but can become empty later, once the account is gone.

**Question 15 of up to 20: The deleted user's instruments and genres**

There's still the user's **instrument choices** ("Guitar: advanced") and **genre choices** ("Rock"). SET NULL doesn't really work for these: a line saying "*nobody* plays guitar at advanced level" would mean nothing, and would clutter the filters. So the choice here is:

- **CASCADE (delete them with the account):** the user is gone, so their instrument and genre choices go too. The instrument list and genre list themselves are not touched, only this person's picks.
- **RESTRICT (block the delete):** the user must remove every instrument and genre from their profile before they're allowed to delete their account.

**Please give me your choice, and your reason.**

### Decisions I made that you did not specify
None.

---

## Prompt 24 — Interview answer 15

### Exact prompt

````text
CASCADE
````

### Exact answer

Noted: when a user deletes their account, their **instrument and genre choices are deleted too** (CASCADE). The instrument and genre lists themselves stay as they are.

You didn't give a reason for this one, so I'll write a suggested reason in the data model and mark it **(GUESS: please check)**: *"A deleted user's instrument and genre picks describe a person who is gone, so keeping them would only clutter the filters."* Change it to your own words if you like.

**Question 16 of up to 20: When a post is deleted…**

…what should happen to the **comments** on it? (A post also has its "instruments wanted" and genre tags. Those only describe that one post, so I'd expect them to go with it. Tell me if you disagree.)

- **CASCADE (delete the comments too):** the whole conversation disappears with the post.
- **RESTRICT (block the delete):** a post that has comments can't be deleted. Only posts nobody has replied to can be removed.
- **SET NULL** doesn't really work here: comments with no post would be replies to nothing, and nobody could ever see them.

**Please give me your choice, and your reason.**

### Decisions I made that you did not specify
- **The suggested reason for the CASCADE rule above** (GUESS: please check).
- **A post's "instruments wanted" and genre tags are deleted with the post** (GUESS: please check).

---

## Prompt 25 — Interview answer 16

### Exact prompt

````text
CASCADE
````

### Exact answer

Noted: when a post is deleted, its **comments are deleted too** (CASCADE), along with its "instruments wanted" and genre tags. I'll mark the reason as a guess again: *"Comments are replies to the post, so without the post they make no sense." (GUESS: please check)*

**Question 17 of up to 20: When an admin removes an instrument or genre from the list…**

Say the admin deletes "Banjo" from the instrument list, or "Ska" from the genre list, while some users have it on their profile or some posts are asking for it. What should happen?

- **RESTRICT (block the delete):** the admin can only delete an instrument or genre that nobody is using. This is the safest choice, because nobody's profile changes without them knowing.
- **CASCADE (remove it everywhere):** the instrument or genre disappears from every profile and post that used it. That's quick for the admin, but a user could find "Banjo: professional" silently gone from their profile. A post could also end up with no instrument wanted at all, which breaks your "at least one instrument" rule.
- **SET NULL** doesn't work here, for the same reason as before: "*nothing* at advanced level" means nothing.

**Please give me your choice, and your reason.**

### Decisions I made that you did not specify
- **The suggested reason for the CASCADE rule above** (GUESS: please check).

---

## Prompt 26 — Interview answer 17

### Exact prompt

````text
RESTRICT
````

### Exact answer

Noted: an admin can only delete an instrument or genre from the list if **nobody is using it** (RESTRICT). Suggested reason: *"Nobody's profile or post should change without them knowing." (GUESS: please check)*

**Question 18 of up to 20: Deleting a county**

The 32 counties should never really change, but the database still needs a rule in case one is deleted, for example by mistake. Users and posts both **require** a county.

- **RESTRICT (block the delete):** a county can't be deleted while any user or post is in it.
- **CASCADE (delete everything in it):** deleting "Dublin" would delete **every user and post in Dublin**. Very risky.
- **SET NULL** isn't possible here, because county is required for users and posts, so it can't be left empty.

**Please give me your choice, and your reason.**

### Decisions I made that you did not specify
- **The suggested reason for the RESTRICT rule above** (GUESS: please check).

---

## Prompt 27 — Interview answer 18

### Exact prompt

````text
RESTRICT, yes the county's should never be deleted. They will never change.
````

### Exact answer

Noted: a county **can't be deleted** while any user or post is in it (RESTRICT). Your reason: *"The county's should never be deleted. They will never change."*

**Question 19 of up to 20: Age range and commitment lists**

These two are fixed lists too. Are these the right values?

- **Age range** (required): `under 18`, `18-25`, `26-35`, `36-45`, `46+`
- **Commitment** (optional): `casual`, `serious`

And should **under-18s be allowed to sign up at all**? Some sites only allow adults (18+), because younger users meeting strangers to play music needs extra care. If you choose 18+ only, I'd remove "under 18" from the list.

### Decisions I made that you did not specify
None.

---

## Prompt 28 — Interview answer 19

### Exact prompt

````text
Age range (required): `18-25`, `26-35`, `36-45`, `46+`
Commitment (optional): `casual`, `serious`

These options are fine.

Yes lets keep it 18+. Because people can be chatting in the comments section. Needs to be 18+
````

### Exact answer

Noted:

- **Age range** (required): `18-25`, `26-35`, `36-45`, `46+`. "under 18" is removed.
- **Commitment** (optional): `casual`, `serious`.
- **Band Finder is 18+ only.** Your reason: *"Because people can be chatting in the comments section. Needs to be 18+."*

**Question 20 of 20 (last one): Editing posts and comments**

After posting, can users **edit** their posts and comments?

- **Yes, and show when it was edited:** the database stores an extra "last edited" date and time, and the page shows "(edited)". Readers can then tell if a post changed after people replied to it.
- **Yes, but don't track it:** simpler, but nobody can tell a post was changed.
- **No editing:** to fix a mistake, the user deletes the post and writes a new one. Remember that deleting a post also deletes its comments.

### Decisions I made that you did not specify
None.

---

## Prompt 29 — Interview answer 20, data model drafted

### Exact prompt

````text
Yes, and show when it was edited:
This makes it visible for other users if something was changed about the content.
````

### Exact answer

Noted: users can edit their posts and comments, and each one stores a **"last edited" date**, shown as **"(edited)"**. Your reason: *"This makes it visible for other users if something was changed about the content."*

That's the end of the interview. I've drafted [docs2/data-model.md](docs2/data-model.md) from the template.

**What's in it**
- **10 tables:** user, county, instrument, genre, post, comment, plus four **linking tables** (user_instrument, user_genre, post_instrument, post_genre). A linking table is a small table that connects two others when it's "many to many". For example, a user plays many instruments, and each instrument is played by many users.
- **Every field**, with whether it's required, its rules and an example.
- **Relationships**, in plain English.
- **The delete rules**, with your reasons in your words where you gave one.
- **A Mermaid ERD diagram.**

**Please check everything marked "(GUESS: please check)"**, especially the reasons for the delete rules where you didn't give one. Change them to your own words, then delete the mark.

**Important: the app I built earlier in `bandfinder/` doesn't match this new model yet.** For example, the app has:
- Instruments typed as free text, not picked from a list.
- One genre per user, not several.
- No admin switch, and no genres or instruments on posts.
- Posts and comments deleted with the user (CASCADE), not kept as "deleted user" (SET NULL).
- An "under 18" option, and no "edited" dates.

I haven't changed any code. When you're happy with the data model, I can add new migration files to bring the app in line with it.

### Decisions I made that you did not specify
- **Table and field names**, such as `user_instrument`, `post_genre`, `skill_level`, `is_admin` and `updated_at`.
- **`is_admin` stored as 0 or 1**, since SQLite has no yes/no type.
- **Instrument and genre names are unique, ignoring case** (marked as a guess).
- **A post can list each instrument and each genre only once** (marked as a guess).
- **Influences has no length limit** (marked as a guess).
- **Reasons for 5 delete rules** where you didn't give one (marked as guesses).
- **Post descriptions and comments can't be only spaces.**
- **Dates are stored as `YYYY-MM-DD HH:MM:SS`.**
- **The "What I changed after testing" section is left as the template**, for you to fill in.
- **I rewrote the template's top note** to explain the "(GUESS: please check)" marks.

---

(The prompt asking for example business reasons for the delete rules was not tracked, because I asked for it not to be.)

---

## Prompt 30 — Create schema2/001_initial.sql from the data model

### Exact prompt

````text
Continue to track prompts and answers in both 'prompt' files in docs2/

Read docs2/data-model.md and AGENTS.md.

Create ONE file, schema2/001_initial.sql, that builds exactly the tables, fields and rules in
docs2/data-model.md, using SQLite syntax.
- Do not change any other file.
- Do not add tables or fields I did not list.
- Use the delete rule I wrote in docs2/data-model.md. If it is missing, STOP and ask me.
- Store dates as TEXT in YYYY-MM-DD form.
- Put a short comment on each line that has a rule (NOT NULL, UNIQUE, CHECK, REFERENCES).

After the file, explain each constraint in one line of plain English.
Then list any decision you made that I did not specify.
````

### Exact answer

I created [schema2/001_initial.sql](schema2/001_initial.sql). Every delete rule was already written in `docs2/data-model.md`, so I didn't need to stop and ask. The only other files I changed are the two prompt trackers, which you asked me to keep up to date.

I tested it on a throwaway database in my scratchpad folder, not `app.db`. All 10 tables were created, and bad data was rejected:
- "DAVE" when "dave" already exists.
- An "under 18" age range.
- A 2-letter username.
- "drums" when "Drums" already exists.
- A blank comment.
- Deleting an instrument or a county that's in use.

Deleting a user kept their post and comment as "deleted user" (empty link) and removed their instrument picks.

**Each constraint in one line**

*county*
- `county_name NOT NULL UNIQUE`: every county has a name, and no county appears twice.

*instrument / genre*
- `instrument_name` / `genre_name NOT NULL UNIQUE COLLATE NOCASE`: every instrument or genre has a name, and no name appears twice, even with different capital letters.

*user*
- `username NOT NULL UNIQUE COLLATE NOCASE`: everyone needs a username, and no two people can share one, ignoring capital letters.
- `CHECK (length(username) BETWEEN 3 AND 30)`: usernames must be 3 to 30 characters long.
- `email NOT NULL UNIQUE COLLATE NOCASE`: everyone needs an email, and no two accounts can share one, ignoring capital letters.
- `password_hash NOT NULL`: every account must have a (scrambled) password.
- `is_admin NOT NULL DEFAULT 0 CHECK (is_admin IN (0, 1))`: every account is either admin (1) or not (0), and starts as not admin.
- `county_id NOT NULL REFERENCES county(id) ON DELETE RESTRICT`: every user must live in a real county, and that county can't be deleted while they're in it.
- `age_range NOT NULL CHECK (... '18-25', '26-35', '36-45', '46+')`: everyone must pick one of the four adult age ranges.
- `CHECK (years_playing BETWEEN 0 AND 80)`: if filled in, years playing must be 0 to 80.
- `CHECK (commitment IN ('casual', 'serious'))`: if filled in, commitment must be casual or serious.
- `CHECK (length(bio) <= 1000)`: if filled in, the bio is at most 1,000 characters.
- `CHECK (length(influences) BETWEEN 1 AND 500)`: if filled in, influences are 1 to 500 characters.

*user_instrument*
- `user_id NOT NULL REFERENCES user(id) ON DELETE CASCADE`: every instrument pick belongs to a real user, and is deleted when that user is deleted.
- `instrument_id NOT NULL REFERENCES instrument(id) ON DELETE RESTRICT`: every pick is a real instrument from the list, and an instrument someone plays can't be deleted.
- `skill_level NOT NULL CHECK (... 4 levels)`: every pick has a level: beginner, intermediate, advanced or professional.
- `UNIQUE (user_id, instrument_id)`: a user can list each instrument only once.

*user_genre*
- `user_id NOT NULL REFERENCES user(id) ON DELETE CASCADE`: every genre pick belongs to a real user, and is deleted with them.
- `genre_id NOT NULL REFERENCES genre(id) ON DELETE RESTRICT`: every pick is a real genre from the list, and a genre someone uses can't be deleted.
- `UNIQUE (user_id, genre_id)`: a user can pick each genre only once.

*post*
- `user_id REFERENCES user(id) ON DELETE SET NULL`: a post points at its writer, and becomes "deleted user" (empty) if that account is deleted.
- `title NOT NULL CHECK (length(title) BETWEEN 1 AND 200)`: every post has a title of 1 to 200 characters.
- `description NOT NULL CHECK (not blank, up to 5000)`: every post has a description that isn't just spaces, up to 5,000 characters.
- `county_id NOT NULL REFERENCES county(id) ON DELETE RESTRICT`: every post is in a real county, and that county can't be deleted while it has posts.
- `CHECK (commitment IN ('casual', 'serious'))`: if filled in, commitment must be casual or serious.
- `created_at NOT NULL DEFAULT (datetime('now'))`: the date and time are filled in automatically when the post is made.

*post_instrument / post_genre*
- `post_id NOT NULL REFERENCES post(id) ON DELETE CASCADE`: every tag belongs to a real post, and is deleted with the post.
- `instrument_id` / `genre_id NOT NULL ... ON DELETE RESTRICT`: every tag is a real instrument or genre, and one used by a post can't be deleted.
- `UNIQUE (post_id, instrument_id)` / `UNIQUE (post_id, genre_id)`: a post lists each instrument or genre only once.

*comment*
- `post_id NOT NULL REFERENCES post(id) ON DELETE CASCADE`: every comment is on a real post, and is deleted with that post.
- `user_id REFERENCES user(id) ON DELETE SET NULL`: a comment points at its writer, and becomes "deleted user" if that account is deleted.
- `body NOT NULL CHECK (not blank, up to 1500)`: every comment has text that isn't just spaces, up to 1,500 characters.
- `created_at NOT NULL DEFAULT (datetime('now'))`: the date and time are filled in automatically.

### Decisions I made that you did not specify
- **No starting data:** the 32 counties, instruments and genres aren't filled in, because you said "only tables, fields and rules". They'd go in a separate migration, `002_...sql`.
- **`COLLATE NOCASE`** is how "upper/lower case count as the same" is done in SQLite.
- **Dates are stored as `YYYY-MM-DD HH:MM:SS`** (date and time). They still start with `YYYY-MM-DD`, so they sort correctly, and your data model asks for the time too.
- **`AUTOINCREMENT`** on every id, as in your last spec.
- **"Who wrote it"** (`user_id` on post and comment) is allowed to be empty in the database, so SET NULL can work. The app must still always fill it in when a post or comment is created.
- **Post titles only check length (1–200)**, as your data model says, so a title of only spaces would get through. Descriptions and comments do check for "not blank", as your data model says.
- **No indexes** (extra lookup lists that speed up searches), because you said not to add anything you didn't list.
- **The table is called `user`**, as in your data model.

---

## Prompt 31 — Remove commitment from the user table

### Exact prompt

````text
I want to remove the 'commitment' row in the User table. I dont think this information is necessary. People can give false hope to other users about their commitment. Everyone would enter that they are serious rather than casual.

Create the change and put this in the 'What I changed after testing' section in docs2/data-model.md
````

### Exact answer

Done. Users no longer have a commitment field. **Posts keep theirs**, so a post can still say "casual" or "serious".

**What I changed**
- **New migration:** [schema2/002_remove_user_commitment.sql](schema2/002_remove_user_commitment.sql). It removes the `commitment` column from the user table. I added a new file rather than editing `001_initial.sql`, because your rules say never to edit a migration once it has been run. I had already run 001 on a test database last time.
- **Tested:** on a brand-new test database (001 then 002), and on the test database that already had 001. Both worked, and the user table no longer has `commitment`, while post still does.
- **[docs2/data-model.md](docs2/data-model.md):**
  - Removed `commitment` from the user fields table and from the ERD diagram.
  - Added a row to "What I changed after testing", dated 2026-11-30, with your reason in your words.

### Decisions I made that you did not specify
- **A new migration (002) rather than editing 001**, to follow the "never edit an applied migration" rule.
- **The migration file name**, `002_remove_user_commitment.sql`.
- **The wording of the "What I changed" column**: "Removed the `commitment` field from the **user** table… Posts still have their own `commitment` field."
- **I didn't change `bandfinder/` (the older app) or `AGENTS.md`**, because you didn't ask me to.

---

## Prompt 32 — Check the trackers are up to date

### Exact prompt

````text
Did you add this prompt and answer to the ai-prompts files? If not add them
````

### Exact answer

Yes. The "remove commitment" prompt and my answer were already added to both files as **Prompt 31**:

- [docs2/bandfinder-prompts-tracker.md](docs2/bandfinder-prompts-tracker.md): your prompt word for word, plus a short summary of my answer.
- [docs2/DETAILED-bandfinder-prompt-tracker.md](docs2/DETAILED-bandfinder-prompt-tracker.md): your exact prompt and my exact answer.

I've also added this question to both files, as **Prompt 32**.

### Decisions I made that you did not specify
None.

---

## Prompt 33 — Migrate the database

### Exact prompt

````text
Could you migrate the database using tools/migrate.py. I am happy with the schema
````

### Exact answer

Before migrating, the assistant asked one question:

| Question | My answer |
|---|---|
| Which database file should the new Band Finder schema (schema2/) be migrated into? Both existing files already hold other tables: app.db has the album club, and bandfinder/bandfinder.db has the older Band Finder app, so migrating into either would fail or mix the two. (Options: New bandfinder2.db (Recommended) / Another new name) | New bandfinder2.db (Recommended) |

Final answer:

Done. I created the new database **`bandfinder2.db`** in the project's top folder with this command:

```bash
python tools/migrate.py bandfinder2.db --schema schema2
```

**Result**
- `001_initial.sql` applied.
- `002_remove_user_commitment.sql` applied.
- All **10 tables** are there: county, instrument, genre, user, user_instrument, user_genre, post, post_instrument, post_genre, comment. There's also `schema_migrations`, which the tool uses to remember which files have run.
- The user table has no `commitment` field.
- `bandfinder2.db` is ignored by Git (the `*.db` rule in `.gitignore`), so it will never be committed.

The tables are **empty**: no counties, instruments or genres yet. Users can't sign up until the 32 counties exist, because county is required. When you're ready, I can add a `003_...sql` migration to fill in the starting lists.

I added this prompt to both trackers as Prompt 33.

### Decisions I made that you did not specify
- **`--schema schema2`**, so the tool reads the new Band Finder files instead of the album club's `schema/` folder.

---

## Prompt 34 — Add the starting lists

### Exact prompt

````text
Yes, add them
````

(Answer to the question "Add a migration with the 32 counties and starting instruments and genres?")

### Exact answer

Done. I added [schema2/003_seed_counties_instruments_genres.sql](schema2/003_seed_counties_instruments_genres.sql) and applied it to `bandfinder2.db`. The database now has:

| List | How many | What's in it |
|---|---|---|
| **County** | 32 | All 32 counties on the island of Ireland, Antrim to Wicklow |
| **Instrument** | 20 | Vocals, Guitar, Bass, Drums, Keyboard, Piano, Violin / Fiddle, Cello, Saxophone, Trumpet, Trombone, Flute, Tin Whistle, Uilleann Pipes, Bodhrán, Banjo, Mandolin, Accordion, Harmonica, DJ / Turntables |
| **Genre** | 17 | Alternative, Blues, Classical, Country, Electronic, Folk, Funk, Hip-Hop, Indie, Irish Traditional, Jazz, Metal, Pop, Punk, R&B / Soul, Reggae, Rock |

If you want different instruments or genres, tell me. Because 003 has now been run, I'd make the change as a new migration, `004_...sql`, rather than editing 003.

I added this prompt to both trackers as Prompt 34.

### Decisions I made that you did not specify
- **The 20 instruments and 17 genres** are my picks, including Irish trad instruments (tin whistle, uilleann pipes, bodhrán) because the site is for Ireland. The genres are the same list as the earlier Band Finder build.
- **"Violin / Fiddle" and "DJ / Turntables"** are one entry each, so nobody has to pick between two names for the same thing.
- **"Guitar"** is one entry, not split into acoustic, electric and so on.
- **The file name**, `003_seed_counties_instruments_genres.sql`.

---

## Prompt 35 — Write test INSERT statements

### Exact prompt

````text
Using schema2/001_initial.sql, write SQLite INSERT statements for me: first one good row
in each parent table, then (A) a row that repeats a UNIQUE value, (B) a row that breaks a
CHECK rule, (C) a child row whose foreign key points at id 999, which does not exist.
Do NOT run them and do NOT tell me whether they will succeed.
````

### Exact answer

Here are the statements. I haven't run any of them.

**Good rows, one in each parent table**

```sql
-- county
INSERT INTO county (county_name) VALUES ('Galway');

-- instrument
INSERT INTO instrument (instrument_name) VALUES ('Drums');

-- genre
INSERT INTO genre (genre_name) VALUES ('Indie');

-- user (parent of posts, comments, instrument picks and genre picks)
INSERT INTO user (username, email, password_hash, county_id, age_range, years_playing)
VALUES ('drummer_dave', 'dave@example.com', 'scrambled-hash', 1, '18-25', 6);

-- post (parent of comments and post tags)
INSERT INTO post (user_id, title, description, county_id, commitment)
VALUES (1, 'Drummer wanted for indie band', 'We gig around Galway most weekends.', 1, 'casual');
```

**(A) A row that repeats a UNIQUE value**

```sql
INSERT INTO user (username, email, password_hash, county_id, age_range)
VALUES ('drummer_dave', 'another@example.com', 'scrambled-hash', 1, '26-35');
```

**(B) A row that breaks a CHECK rule**

```sql
INSERT INTO user (username, email, password_hash, county_id, age_range)
VALUES ('young_sam', 'sam@example.com', 'scrambled-hash', 1, 'under 18');
```

**(C) A child row whose foreign key points at id 999**

```sql
INSERT INTO comment (post_id, user_id, body)
VALUES (999, 1, 'Is this still available?');
```

To try them, open the database in your SQL tool and run `PRAGMA foreign_keys = ON;` first. SQLite ignores foreign keys without it.

### Decisions I made that you did not specify
- **The example values** (names, emails, `'scrambled-hash'`, and ids of 1 for the first user, county and post).
- **Which rule each bad row tests:** (A) a repeated username, (B) the age-range list, (C) the comment → post link.
- **The user inserts leave out `commitment`**, so they match the table both before and after migration 002.

---

(The prompt asking for the Git Bash commands to run the test INSERTs was not tracked, because I asked for it not to be.)

---

## Prompt 36 — Rules test predictions file

### Exact prompt

````text
[Screenshot: "Your predictions. Fill this in before you press Enter on each one." A table with the columns Test | What I tried | I predict | What happened | Surprised? Why?, and the rows "A Duplicate", "B Breaks a CHECK", "C Points at id 999", each with "accept / reject" in the I predict column.]

Track these tests. 

Do it in a format like this table. 

Stoe in a Rules test file in docs2/

For A I predict it should work, all values match
For B I predict it should fail, because my application shouldnt allow for under 18 value.
For C It will work
````

### Exact answer

I created [docs2/rules-test.md](docs2/rules-test.md) with your predictions table:

| Test | What I tried | I predict |
|---|---|---|
| **A** Duplicate | a second user called `drummer_dave` | **accept**: it should work, all values match |
| **B** Breaks a CHECK | a user with age range `under 18` | **reject**: it should fail, because my application shouldn't allow an under 18 value |
| **C** Points at id 999 | a comment on post 999 | **accept**: it will work |

The file also has the exact INSERT statement for each test in the "What I tried" column. I left **"What happened"** and **"Surprised? Why?"** empty for you to fill in after you press Enter on each one. I haven't run any of the tests.

I added this prompt to both trackers as Prompt 36.

### Decisions I made that you did not specify
- **The file name** `docs2/rules-test.md`.
- **A short note at the top** saying the tests run on `test.db` with `--fk`, and which good rows go in first.
- **Your predictions are written in your words**, with small spelling fixes ("shouldn't", "an under 18 value").

---

## Prompt 37 — Result of test A

### Exact prompt

````text
'A' worked, it was inserted. Suprised? No, it was not a duplicate value.
````

### Exact answer

I've recorded that in [docs2/rules-test.md](docs2/rules-test.md):

| Test | I predict | What happened | Surprised? Why? |
|---|---|---|---|
| **A** Duplicate | accept | Accepted: it was inserted. | No, it was not a duplicate value. |

You're right that it wasn't a duplicate. I looked inside `test.db` (only reading it, nothing changed) and found **just one user**: `drummer_dave` with the email `another@example.com`. That's the row from test A. The **good user row** (`drummer_dave` with `dave@example.com`) was never inserted, so when you ran test A there was no other `drummer_dave` yet. Test A ended up adding the *first* one, so the UNIQUE rule wasn't really tested.

To test it properly, run test A again now that `drummer_dave` is in the table:

```bash
python tools/sql.py test.db --fk "INSERT INTO user (username, email, password_hash, county_id, age_range) VALUES ('drummer_dave', 'another@example.com', 'scrambled-hash', 1, '26-35')"
```

Write down your prediction first. I've added a note under the table so you can record it as **A2**.

I added this prompt to both trackers as Prompt 37.

### Decisions I made that you did not specify
- **I checked inside `test.db`** (read only) to see why A was accepted.
- **I added a note under the table** explaining this, and suggesting a re-run called "A2".

---

## Prompt 38 — Result of test B

### Exact prompt

````text
'B' failed. Suprised? No because 'under 18' is not a age_range value option
````

### Exact answer

Recorded in [docs2/rules-test.md](docs2/rules-test.md):

| Test | I predict | What happened | Surprised? Why? |
|---|---|---|---|
| **B** Breaks a CHECK | reject | Rejected: it failed (CHECK rule). | No, because 'under 18' is not an age_range value option. |

Your prediction matched: the database itself enforces your 18+ decision. Test C is next. Remember to keep `--fk` in the command.

I added this prompt to both trackers as Prompt 38.

### Decisions I made that you did not specify
- **"(CHECK rule)"** added to "What happened", to name which rule rejected it.

---

## Prompt 39 — Result of test C

### Exact prompt

````text
'C' didnt work. Suprised? Yes but now I understand that it was looking for a user who did not exist.
````

### Exact answer

Recorded in [docs2/rules-test.md](docs2/rules-test.md), in your words:

| Test | I predict | What happened | Surprised? Why? |
|---|---|---|---|
| **C** Points at id 999 | accept | Rejected: it didn't work (FOREIGN KEY rule). | Yes, but now I understand that it was looking for a user who did not exist. |

One small correction, which I've added as a note under the table. It wasn't the **user** that was missing, it was the **post**. The comment points at two things:
- `user_id = 1`: this user **does** exist. It's `drummer_dave`, added by your test A.
- `post_id = 999`: there is **no post 999**. In fact there are no posts at all in `test.db` yet.

So the FOREIGN KEY rule refused a comment on a post that isn't there. That's exactly what it's for: without it, the database would hold a reply to nothing, which nobody could ever see.

The prediction miss is useful material for your write-up. It shows the database protects the app even when you'd expect it to let something through.

The only test left is **A2**, the re-run of test A now that `drummer_dave` exists.

I added this prompt to both trackers as Prompt 39.

### Decisions I made that you did not specify
- **A note under the table** explaining that post 999, not the user, was the missing record. Your own words in the table are unchanged.
- **"(FOREIGN KEY rule)"** added to "What happened".

---

(The prompt asking to change "user" to "post" in test C's answer was not tracked, because I asked for it not to be.)

---

## Prompt 40 — Remove the test copy

### Exact prompt

````text
Can you now remove the test copy I am finished testing.
````

### Exact answer

Done. I deleted `test.db`. Your real Band Finder database, `bandfinder2.db`, and the album club's `app.db` are untouched. Your test rows were only ever in the copy, so `bandfinder2.db` still has no users, just the 32 counties, 20 instruments and 17 genres.

One thing to know: the **A2** re-run (test A again, once `drummer_dave` existed) was never done, so your rules test still has no result that actually tests the UNIQUE rule. If you want it later, make a fresh copy with `cp bandfinder2.db test.db`, insert the good user row first, then run test A.

I added this prompt to both trackers as Prompt 40.

### Decisions I made that you did not specify
None.

---

## Prompt 41 — Connect the app to the new database

### Exact prompt

````text
Continue to store the prompts in both files.

Read AGENTS.md, docs2/data-model.md and schema2/001_initial.sql. Then look at how my app
currently stores its data: [NAME THE FILE, e.g. app.py, and how it stores data now, e.g.
"a Python list called tasks" or "I don't know, please find it and tell me before changing it"].

Make my app store its data in the SQLite database instead:
1. Create db.py with a get_connection() function that opens the database file (path from the
   environment variable DATABASE_PATH, default app.db), sets row_factory to sqlite3.Row,
   and runs PRAGMA foreign_keys = ON. Every database access in the app must use this function.
2. In db.py, write simple functions to create, read, list, update and delete [MY MAIN
   ENTITIES]. Use ? placeholders for every value, e.g.
   conn.execute("SELECT * FROM loan WHERE id = ?", (loan_id,))
   Never build SQL with f-strings, .format(), % or +.
3. When something is not found, the function returns None and the route returns a 404 page.
4. When the database rejects data (sqlite3.IntegrityError), show a friendly message on the
   form instead of crashing.
5. Remove any Python lists or dictionaries that were holding app data.
6. Do not create or change tables: the schema is managed by tools/migrate.py.
7. Do not rewrite files or features I did not mention. Do not add new libraries.

When you are done, list every file you changed and what you changed in each, in plain English.
Then list any decision you made that I did not specify.
````

### Exact answer

Before changing anything, the assistant asked two questions:

| Question | My answer |
|---|---|
| Your prompt still has the placeholders [NAME THE FILE] and [MY MAIN ENTITIES]. The only Band Finder app is bandfinder/app.py. It already stores everything in SQLite (no Python lists), but it uses the OLD design (bandfinder/schema, bandfinder.db): free-text instruments, one genre, no admin, no post tags. Which app should be connected to the new schema2 / bandfinder2.db design? (Options: Update bandfinder/ (Recommended) / New bandfinder2/ folder / Stop, explain first) | Update bandfinder/ (Recommended) |
| The prompt says DATABASE_PATH should default to app.db, but app.db is your album club database. What should the default be? (Options: bandfinder2.db (Recommended) / app.db as written) | bandfinder2.db (Recommended) |

Final answer:

Done. Your Band Finder app in `bandfinder/` now uses the new design: `schema2/` and `bandfinder2.db`. **All 97 tests pass**, and the sign-up, login and landing pages load against the real `bandfinder2.db`.

**How the app stored data before:** it already used SQLite, not Python lists. But it pointed at the **old** database (`bandfinder/bandfinder.db`, built from the old `bandfinder/schema/` files), and its SQL was written for the old tables. There were no Python lists or dictionaries holding app data to remove.

**Files I changed**

- **`bandfinder/db.py`** (rewritten)
  - `get_connection()` now takes the file from `DATABASE_PATH`, defaulting to `bandfinder2.db` in the project's top folder. It sets `sqlite3.Row` and turns foreign keys on.
  - A small helper, `open_db()`, saves changes if everything worked, undoes them all if anything failed, and always closes the connection.
  - Functions for every entity, all using `?` placeholders:
    - **Fixed lists:** list counties, instruments, genres.
    - **Users:** create (together with their first instrument and their genres, all or nothing), get, get by username, list musicians with filters, update profile (replaces genres), delete.
    - **A user's instruments and genres:** list, add, change level, remove.
    - **Posts:** create (with instruments wanted and genres), get, list with filters, update (marks it edited), delete.
    - **Comments:** create, get, list, update (marks it edited), delete.
  - Anything not found returns `None` (or `False` for update/delete).
- **`bandfinder/app.py`** (updated)
  - Every route now calls `db.py`, and there's no SQL left in `app.py`.
  - Not found → 404 page. Database rejects data → a friendly message on the same form, with a message for each rule (for example "Your bio can be at most 1,000 characters.").
  - Sign-up now also asks for county, age range (18+ only), a first instrument with a level, and at least one genre.
  - The profile has no commitment and several genres.
  - Instruments are picked from the list.
  - Posts ask for at least one instrument and can have genres.
  - The posts page can also filter by instrument and genre.
- **Templates:**
  - Updated to match: `register.html`, `profile_edit.html`, `musicians.html`, `user.html`, `posts.html`, `post_new.html`, `post.html`, and `base.html` (shows "(admin)" in the menu).
  - **New:** `_macros.html`, three small reusable pieces: the writer's name with "(admin)" or "deleted user", the "(edited)" label, and checkbox lists.
- **`bandfinder/static/style.css`:** styles for the checkbox lists and the "(admin)" label, added at the end.
- **`bandfinder/tests/`:** `helpers.py`, `test_constraints.py` and `test_app.py` rewritten for the new tables. Every rule has a bad-data test, the delete rules are tested, and there's a test that data survives closing and reopening the database. Tests use temporary databases, never `bandfinder2.db`.
- **`bandfinder/README.md`:** updated run instructions for `bandfinder2.db` and `schema2/`.

**Not changed:** no tables (the `schema2/` files are untouched), no new libraries. The old `bandfinder/schema/`, `bandfinder/bandfinder.db` and `bandfinder/docs/data-model.md` are left as they were, but are no longer used.

I added this prompt to both trackers as Prompt 41.

### Decisions I made that you did not specify
- **Default database is the full path to `bandfinder2.db`**, so the app finds it whichever folder you start it from.
- **The `open_db()` helper**, so each function is "all or nothing".
- **Sign-up asks for one instrument**, with more added on the profile page.
- **You can't remove your last instrument**, since you said every user needs at least one.
- **New filters on the posts page** (instrument and genre). Your data model said post tags are for filtering.
- **No pages yet for editing posts and comments, or for admins adding instruments and genres.** The `db.py` functions for editing exist, and "(edited)" shows when something is changed, but you didn't ask for the pages. Admins are made by setting `is_admin` to 1 directly in the database.
- **"deleted user" is shown in italics**, with no link.
- **The friendly messages' wording.**
- **Upload limits stay as before:** PNG/JPG/GIF/WEBP, 2 MB.

---

(The prompt asking for the Git Bash commands to run the app was not tracked, because I asked for it not to be.)

---

## Prompt 42 — "No module named 'flask'" error

### Exact prompt

````text
morrinc@DUB-65YJDOZDXUI UCRT64 ~/Documents/lowcode-project/bandfinder (bandfinder-data-model)
$ python3 app.py
Traceback (most recent call last):
  File "C:\Users\morrinc\Documents\lowcode-project\bandfinder\app.py", line 10, in <module>
    from flask import (
    ...<9 lines>...
    )
ModuleNotFoundError: No module named 'flask'
````

### Exact answer

The app is fine. The problem is **which Python** ran it.

`python3` started the **Windows Store Python** (`.../WindowsApps/python3`), which doesn't have Flask installed. Flask (version 3.1.3) is installed in your project's **virtual environment**, `.venv`, so the app has to run with that Python. On Windows, the virtual environment's command is `python`, not `python3`.

**Fix:** from the `bandfinder` folder you're in, run these three commands:

```bash
source ../.venv/Scripts/activate
```
```bash
export SECRET_KEY="replace-with-your-own-long-random-text"
```
```bash
python app.py
```

After the first command, you'll see `(.venv)` at the start of the prompt. That means the right Python is switched on.

**Or, without activating**, point straight at the virtual environment's Python:

```bash
../.venv/Scripts/python.exe app.py
```

(You still need the `export SECRET_KEY=...` line first.)

Then open http://127.0.0.1:5000.

I added this prompt to both trackers as Prompt 42.

### Decisions I made that you did not specify
None.

---

## Prompt 43 — No spaces in usernames; delete the John Doe account

### Exact prompt

````text
Continue to track prompts and answers in both documents.

I think I would like to change how usernames are created and stored. Right now I created a user with the username 'John Doe'. I think usernames should be one string words, no blank spaces should be included. 

Delete my John doe account entry that I added to the database, so it does not effect this.
````

### Exact answer

Before deleting, the assistant asked one question:

| Question | My answer |
|---|---|
| The 'John Doe' account (id 1) has one post: 'Looking for vocalist to play and gig with!'. Because of your SET NULL rule, deleting the account keeps that post, shown as written by 'deleted user'. What should happen to the post? Deleting is permanent and can't be undone. (Options: Delete post too (Recommended) / Keep as deleted user) | Delete post too (Recommended) |

Final answer:

Done. Usernames now have to be **one word with no spaces** (for example `john_doe`), and the John Doe account is gone.

**1. Deleted the John Doe account**
- Removed from `bandfinder2.db`: his post ("Looking for vocalist to play and gig with!"), then his account. His instrument pick (Guitar: intermediate) and genre pick went with it automatically, because of your CASCADE rule.
- Deleted his profile photo file from `bandfinder/static/uploads/`.
- `bandfinder2.db` now has **no users, posts or comments**. The counties, instruments and genres are untouched.

**2. New rule: no spaces in usernames**
- **New migration [schema2/004_username_no_spaces.sql](schema2/004_username_no_spaces.sql)**, applied to `bandfinder2.db`.
  - SQLite can't add a CHECK rule to an existing table, and rebuilding the user table would set off your delete rules. So two **triggers** (small rules the database runs automatically) block a username with a space when a user is created, or when a username is changed.
  - If any existing username already had a space, the migration would stop and change nothing. That's why John Doe had to go first.
- **[bandfinder/app.py](bandfinder/app.py):** the sign-up page checks for spaces first and shows "Usernames must be one word, with no spaces." The same message shows if the database itself rejects one.
- **[bandfinder/templates/register.html](bandfinder/templates/register.html):** the label now says "one word with no spaces, e.g. john_doe", and the browser won't submit a username with a space.
- **Tests:** 5 new tests cover a space, a tab, changing a username to one with a space, a one-word name being allowed, and the sign-up page message. **All 102 tests pass.**
- **[docs2/data-model.md](docs2/data-model.md):**
  - The username rule now says "one word with no spaces", in the fields table and the ERD.
  - A new row in "What I changed after testing" (2026-12-01), with your reason.

You can now sign up again with a one-word username, such as `john_doe`.

I added this prompt to both trackers as Prompt 43.

### Decisions I made that you did not specify
- **Tabs and line breaks are blocked too**, not just spaces, since they're also "blank" characters.
- **Triggers rather than a CHECK rule**, so no posts or comments are touched (same approach as the earlier 3–30 rule).
- **The migration stops if an old username has a space**, rather than changing it.
- **Other characters are still allowed**, such as `_`, `-`, `.` and numbers. Only blank characters are blocked.
- **His profile photo file was deleted too**, since it belonged only to that account.
- **The wording of the change-log row and the error message.**

---

## Prompt 44 — Track the username change

### Exact prompt

````text
Track this change in the "Changes I made" section
````

### Exact answer

It's already there. The only section like this in your project is **"What I changed after testing"** at the bottom of [docs2/data-model.md](docs2/data-model.md). I added the username change to it last time:

| Date | What I changed | Why (what testing showed me) |
|---|---|---|
| 2026-12-01 | Usernames must be one word with no spaces, for example `john_doe` (`schema2/004_username_no_spaces.sql`). The test account "John Doe" and its post were deleted first. | When testing, I created a user with the username 'John Doe'. I think usernames should be one string words, no blank spaces should be included. |

So I haven't changed anything this time.

Your course prompt `prompts/05-what-did-you-decide.md` also says to add changes like this to the **"Decisions I have made"** table in `AGENTS.md`. That table doesn't have the username rule (or the commitment removal) yet. I can add both rows if you'd like.

I added this prompt to both trackers as Prompt 44.

### Decisions I made that you did not specify
None.

---

## Prompt 45 — Add the changes to AGENTS.md

### Exact prompt

````text
Yes, add them
````

(Answer to the question "Add both changes to the Decisions table in AGENTS.md?")

### Exact answer

Done. I added two rows to the **"Decisions I have made"** table in [AGENTS.md](AGENTS.md):

| Decision | What I chose | Why |
|---|---|---|
| Commitment (casual / serious) on a user's profile | Removed from the user table (`schema2/002_remove_user_commitment.sql`). Posts keep their own commitment. | I dont think this information is necessary. People can give false hope to other users about their commitment. Everyone would enter that they are serious rather than casual. |
| Usernames with spaces | Not allowed: one word only, e.g. `john_doe` (`schema2/004_username_no_spaces.sql`) | When testing, I created a user with the username 'John Doe'. I think usernames should be one string words, no blank spaces should be included. |

The "Why" column uses your own words, copied from `docs2/data-model.md`. Nothing else in `AGENTS.md` changed.

I added this prompt to both trackers as Prompt 45.

### Decisions I made that you did not specify
- **The wording of the "Decision" and "What I chose" columns.**
- **The rows go at the bottom of the table**, after your county row.

---

## Prompt 46 — Health check answers

### Exact prompt

````text
I have ran the health check on my db and code. It has cautioned some rows that could need updating or not. Let me explain each of the cautioned  rows. Please enter my response for these in the docs2/data-model.md file.

TABLE: comment
  ✓ Primary key: id
  ✓ Required (NOT NULL): post_id, body, created_at, removed_by_admin
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ✓ CHECK rules: 3
  ✓ Foreign key comment.user_id -> user.id, ON DELETE SET NULL
  ⚠ Foreign key comment.post_id -> post.id, ON DELETE CASCADE: deleting a post silently deletes its comment rows. Decision needed: was this yours? Write the reason in docs/data-model.md.

A: Each row does not have to be unique.
A: Yes, deleting a post should delete its comments. The comments would be usless without context. 

TABLE: county
  ✓ Primary key: id
  ✓ Required (NOT NULL): name
  ✓ UNIQUE: name
  ⚠ No CHECK rule. Is there a column with a fixed list of allowed values, or a number/date with limits?
      (no foreign keys in this table)

A: The county option is from a fixed list.

TABLE: genre
  ✓ Primary key: id
  ✓ Required (NOT NULL): name
  ✓ UNIQUE: name
  ⚠ No CHECK rule. Is there a column with a fixed list of allowed values, or a number/date with limits?
      (no foreign keys in this table)

A: There is a fixed list of genres but admins can add or remove different genres.

TABLE: instrument
  ✓ Primary key: id
  ✓ Required (NOT NULL): name
  ✓ UNIQUE: name
  ⚠ No CHECK rule. Is there a column with a fixed list of allowed values, or a number/date with limits?
      (no foreign keys in this table)

A: Same again, there is a fixed list of instruments but admins can add or remove different instruments.

TABLE: login_attempt
  ✓ Primary key: id
  ✓ Required (NOT NULL): email, attempted_at
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ✓ CHECK rules: 1
      (no foreign keys in this table)

A: This is only for a log in attempt so it will only be the one user email.

TABLE: post
  ✓ Primary key: id
  ✓ Required (NOT NULL): title, description, county_id, commitment, created_at, expires_at
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ✓ CHECK rules: 4
  ✓ Foreign key post.county_id -> county.id, ON DELETE RESTRICT
  ✓ Foreign key post.user_id -> user.id, ON DELETE SET NULL

A: Title and description can be duplicate. That is up to the user creating the post.

TABLE: post_genre
  ✓ Primary key: post_id, genre_id
  ⚠ No NOT NULL columns. Is every field really optional?
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ⚠ No CHECK rule. Is there a column with a fixed list of allowed values, or a number/date with limits?
  ✓ Foreign key post_genre.genre_id -> genre.id, ON DELETE RESTRICT
  ⚠ Foreign key post_genre.post_id -> post.id, ON DELETE CASCADE: deleting a post silently deletes its post_genre rows. Decision needed: was this yours? Write the reason in docs/data-model.md.

A: Yes genre is optional for the user to choose in their post, they could be looking for a overall instrument player. Filters are only their to narrow your search. Can be duplicate. Genres can be added/removed by admin so its not fixed. Yes post genres should be deleted after a post is deleted. Having loose genres could effect other users searching results.

TABLE: post_instrument
  ✓ Primary key: post_id, instrument_id
  ⚠ No NOT NULL columns. Is every field really optional?
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ⚠ No CHECK rule. Is there a column with a fixed list of allowed values, or a number/date with limits?
  ✓ Foreign key post_instrument.instrument_id -> instrument.id, ON DELETE RESTRICT
  ⚠ Foreign key post_instrument.post_id -> post.id, ON DELETE CASCADE: deleting a post silently deletes its post_instrument rows. Decision needed: was this yours? Write the reason in docs/data-model.md.

A: The same principles as the genres table apply.

TABLE: report
  ✓ Primary key: id
  ✓ Required (NOT NULL): reason, status, created_at
  ⚠ No UNIQUE rule. Is there anything here that must never be duplicated (email, code, tag)?
  ✓ CHECK rules: 3
  ✓ Foreign key report.reported_user_id -> user.id, ON DELETE SET NULL
  ✓ Foreign key report.reporter_id -> user.id, ON DELETE SET NULL

A: The report options can be thehe same or different so not UNIQUE.
````

### Exact answer

I've added your answers to a new **"Health check review"** section in [docs2/data-model.md](docs2/data-model.md), just above "What I changed after testing". But first, something important:

**The health check you pasted was run on the wrong database.** It lists tables and columns that aren't in your Band Finder design:
- a `login_attempt` table and a `report` table
- `county.name` (yours is `county_name`)
- `comment.removed_by_admin` and `post.expires_at`

These only exist in **`bandfinder/app.db`**, the database from the first Band Finder project that you deleted. Your real database is **`bandfinder2.db`** in the top folder. Next time, run the check like this from the top folder:

```bash
python tools/check_db.py bandfinder2.db --src bandfinder
```

I ran it on `bandfinder2.db` myself (it only reads the database). Most of the same warnings appear, so most of your answers still apply. In the new section:

- **Added, in your words:** comment (no UNIQUE, and CASCADE from post), county, genre and instrument (no CHECK), post (no UNIQUE), post_genre and post_instrument (no CHECK, and CASCADE from post).
- **Also covered:** the real check also warns about `user_genre` and `user_instrument` being deleted with the user (CASCADE). Those are your decisions from the interview, so the section points to the delete rules table, where your reasons already are.
- **Left out:** your answers for `login_attempt` and `report`, because those tables aren't part of Band Finder.
- **Not needed:** your answers about post_genre and post_instrument having "no NOT NULL" and "no UNIQUE". In `bandfinder2.db` those columns *are* required and *do* have a UNIQUE rule (each genre/instrument only once per post), so those warnings don't appear there.

No database or code changes were needed.

I added this prompt to both trackers as Prompt 46.

### Decisions I made that you did not specify
- **A new section called "Health check review"**, as a table of Table | Warning | My answer.
- **Small spelling fixes** in your answers ("useless", "it's", "an overall", "there", "affect").
- **Your long post_genre answer split into two rows**: one for the CHECK warning, one for the CASCADE warning.
- **The post_instrument CASCADE answer spelled out** ("post instruments should be deleted after a post is deleted"), based on your "same principles as the genres table".
- **The user_genre / user_instrument rows** point to your existing delete-rule reasons.

---

## Prompt 47 — Remove commitment from posts too

### Exact prompt

````text
I asked before to remove the commitment field. It got changed in the profile section but when you are creating a post it is still there, Could you remove it here also.
````

### Exact answer

Done. **Commitment is now gone from posts as well**, so it isn't anywhere in Band Finder.

Why it was still there: last time I only removed it from the **user** table, and the data model said "Posts still have their own `commitment` field". I should have checked with you about posts then.

**What I changed**
- **New migration [schema2/005_remove_post_commitment.sql](schema2/005_remove_post_commitment.sql)**: removes the `commitment` column from the post table. Applied to `bandfinder2.db`, which had no posts, so nothing was lost.
- **[bandfinder/db.py](bandfinder/db.py):** creating, listing and updating posts no longer use commitment.
- **[bandfinder/app.py](bandfinder/app.py):** removed the commitment form field, the commitment filter and its error message.
- **Templates:**
  - The **new post** form no longer asks for commitment.
  - The **posts page** no longer has a Commitment filter.
  - The post page, posts list and the post list on profiles no longer show a casual/serious tag.
- **Tests:** updated to match, with a new test that checks the post table has no commitment column. **All 102 tests pass.**
- **[docs2/data-model.md](docs2/data-model.md):** removed `commitment` from the post fields and the ERD, and added a row to "What I changed after testing" (2026-12-01) with your words.
- **[AGENTS.md](AGENTS.md):** your commitment row in "Decisions I have made" now says it was removed from both profiles and posts.

I added this prompt to both trackers as Prompt 47.

### Decisions I made that you did not specify
- **A new migration (005)** rather than editing 001, following your "never edit an applied migration" rule.
- **The change-log reason** uses your words from this prompt plus your earlier reason ("people can give false hope…").
- **I updated the existing commitment row in `AGENTS.md`**, rather than adding a new one, since it said "Posts keep their own commitment", which is no longer true.
- **I didn't change the old spec `docs2/band-finder-specifications.md`**, which still mentions commitment. Tell me if you want that updated too.

---

## Prompt 48 — Constraint tests

### Exact prompt

````text
Read AGENTS.md, docs2/data-model.md, schema2/ and db.py.

Write tests in tests/test_constraints.py using Python's built-in unittest (they must also run
with pytest). Each test must create a fresh temporary database by running the files in
schema/ in number order, and must never touch app.db.

Write one test for EACH of these, each one trying to put BAD data in and checking it is REJECTED:
- a duplicate value in a UNIQUE field
- a value that breaks a CHECK rule
- a missing value in a required (NOT NULL) field
- a row pointing at a [PARENT] that does not exist (foreign key), using db.get_connection()
- my delete rule: [RESTRICT: deleting a parent with children is blocked / CASCADE: the
  children are deleted too / SET NULL: the children's link is emptied]
Also write:
- one test that saves a record, closes the connection, opens the file again and finds it
- one test that asking for an id that does not exist returns None (not an error)

Do not change my app, db.py or the schema to make a test pass. If a test fails, tell me why.
Tell me the exact command to run the tests on [Windows / Mac].
Then list any decision you made that I did not specify.
````

### Exact answer

Good news: **these tests already exist**, in [bandfinder/tests/test_constraints.py](bandfinder/tests/test_constraints.py). I wrote them when I connected the app to `schema2/` (Prompt 41), and updated them in Prompts 43 and 47. I've run them again just now: **all 67 tests in that file pass**, so nothing is failing, and I didn't change any files this time.

How they match your list:

| You asked for | Test that does it |
|---|---|
| Fresh temporary database from the migration files, in number order, never `app.db` | Every test's `setUp` calls `make_temp_database()` in `tests/helpers.py`. It runs `schema2/001` to `005` in order (with `tools/migrate.py`) into a new temporary file, and deletes it afterwards. |
| Duplicate in a UNIQUE field | `test_duplicate_username_ignoring_case_rejected` ("ana", then "ANA"). There are also tests for email, county, instrument, genre, and the same instrument/genre twice. |
| Breaks a CHECK rule | `test_under_18_age_range_rejected`. There are also tests for username length, no spaces, years 0–80, bio, influences, title, description, comment, skill level and is_admin. |
| Missing required (NOT NULL) value | `test_missing_username_rejected`. There are also tests for password, county, age range, title, skill level and names. |
| Foreign key to a parent that doesn't exist, using `db.get_connection()` | `test_unknown_post_rejected` (a comment on post 999). The test connection comes from `db.get_connection()`. There are also tests for unknown user, county, instrument and genre. |
| Your delete rules | `test_deleting_user_keeps_posts_and_comments_as_deleted_user` (SET NULL), `test_deleting_post_deletes_its_comments_and_tags` (CASCADE), `test_county_with_users_cannot_be_deleted` (RESTRICT), plus the instrument, genre and user-pick rules. |
| Save, close, reopen, find it | `test_data_survives_closing_and_reopening` |
| Missing id returns None | `test_missing_things_return_none` (`db.get_user(999)`, `db.get_post(999)`, `db.get_comment(999)`) |

Because your prompt still had the placeholders `[PARENT]` and `[RESTRICT / CASCADE / SET NULL]`, I've covered **every** delete rule in your data model, not just one.

**The command to run the tests on Windows.** Run it from the `bandfinder` folder.

PowerShell:
```powershell
..\.venv\Scripts\python.exe -m unittest discover tests -v
```

Git Bash:
```bash
../.venv/Scripts/python.exe -m unittest discover tests -v
```

To run **only** `test_constraints.py`, add `-p "test_constraints.py"` to the end of either command.

**pytest isn't installed** in your `.venv`, so I couldn't check the "also runs with pytest" part myself. The tests are plain `unittest` tests, which pytest can run. If you want to check, install it once with `pip install pytest` (with `.venv` active), then run `pytest tests` from the `bandfinder` folder.

I added this prompt to both trackers as Prompt 48.

### Decisions I made that you did not specify
- **Used `bandfinder/tests/test_constraints.py` and `schema2/`**, not `tests/` and `schema/` in the top folder. Those top-folder ones belong to your album club app.
- **No new tests were written**, because every item on your list was already covered and passing.
- **I didn't install pytest**, because it would add a new library.

---

## Prompt 49 — Running `python -m unittest -v`

### Exact prompt

````text
I want to run python -m unittest -v. How do I run for my band finder webpage.
````

### Exact answer

Run it from **inside the `bandfinder/tests` folder**. That's where unittest can find the test files.

**Git Bash**
```bash
cd /c/Users/morrinc/Documents/lowcode-project/bandfinder/tests
```
```bash
source ../../.venv/Scripts/activate
```
```bash
python -m unittest -v
```

**PowerShell**
```powershell
cd C:\Users\morrinc\Documents\lowcode-project\bandfinder\tests
```
```powershell
..\..\.venv\Scripts\Activate.ps1
```
```powershell
python -m unittest -v
```

I tried it: from `bandfinder/tests` it runs **102 tests, all OK**.

**Why not from the `bandfinder` folder?** Plain `python -m unittest` only looks in the folder you're in, plus sub-folders that are Python "packages" (folders with an `__init__.py` file). `tests/` isn't one, so from `bandfinder/` it says **"Ran 0 tests"**. From `bandfinder/` you'd add `discover tests`:

```bash
python -m unittest discover tests -v
```

Both ways run the same 102 tests on temporary databases. Your real `bandfinder2.db` is never touched.

I added this prompt to both trackers as Prompt 49.

### Decisions I made that you did not specify
- **I didn't change any files** (for example, adding an `__init__.py`), because running from the `tests` folder already works.

---

## Prompt 50 — Review of every decision the AI made

(Logged afterwards, in Prompt 51, because this prompt said not to change any files.)

### Exact prompt

````text
Do not change any files. Look back over everything you have done in this conversation and
in this project today.

List every decision you made that I did not explicitly specify. Include names you chose,
data types, limits, default values, delete behaviour (ON DELETE), error handling, libraries,
file locations, and anything you removed or rewrote.

Give me a table with these columns:
| Decision | What you chose | What else you could have chosen | Why you chose it | Risk if it is wrong |

Then tell me which ONE of these decisions you think I should check first, and why.
````

### Exact answer

I haven't changed any files, as you asked. That includes the prompt trackers, so this prompt isn't logged yet: tell me if you want it added.

The list covers this whole conversation, with most rows about the current Band Finder app (`schema2/`, `bandfinder2.db`, `bandfinder/`).

#### Database and schema

| Decision | What you chose | What else you could have chosen | Why you chose it | Risk if it is wrong |
|---|---|---|---|---|
| Table names | `user`, `user_instrument`, `user_genre`, `post_instrument`, `post_genre` | `users`, `musician_instrument`, `post_tag`… | Short, and each linking table is named after the two tables it joins | Low: cosmetic, but every query and test uses these names |
| Admin switch type | `is_admin INTEGER` 0/1, default 0 | TEXT 'yes'/'no', or a separate admin table | SQLite has no true/false type; 0/1 is the usual way | Low |
| "Upper/lower case count as the same" | `COLLATE NOCASE` on username, email, instrument and genre names | Store everything lower-case, or a trigger | Built into SQLite, simplest | It only folds A–Z; accented letters (É/é) still count as different |
| Post title rule | Only length 1–200 checked | Also "not blank", like description and comment | Followed the data model wording exactly | A title of only spaces passes the database (the app strips spaces first, so only direct SQL could do it) |
| Email rule | Only NOT NULL + UNIQUE | A CHECK that it contains `@` (the first build had one) | Your data model listed no format rule | Rubbish emails like `abc` can be stored if someone bypasses the form |
| Date format | TEXT `YYYY-MM-DD HH:MM:SS` in UTC, via `datetime('now')` | Date only, or Irish local time | Your data model asked for date and time; UTC is SQLite's default | Times shown are an hour behind Irish time in summer |
| IDs | `INTEGER PRIMARY KEY AUTOINCREMENT` | Plain `INTEGER PRIMARY KEY` | Matches your spec | Low |
| Indexes | None | Indexes on foreign-key columns | You said add nothing you didn't list | Searches slow down once there are thousands of rows |
| Starting lists | 32 counties, 20 instruments, 17 genres (my picks, e.g. "Violin / Fiddle", "Uilleann Pipes") | Your own lists | Gave a working start for an Irish site | Missing or oddly named instruments; changing them now needs a new migration |
| How rules were changed | New migrations 002, 004, 005, not edits to 001 | Edit 001 and rebuild the database | Your rule: never edit an applied migration | Low: more files, but a clear history |
| No-spaces username rule | Two triggers, also blocking tabs and line breaks; the migration stops if old data breaks it | Rebuild the user table with a CHECK | A rebuild would set off your CASCADE/SET NULL rules | Triggers are less visible: `check_db.py` doesn't count them as CHECK rules |
| Username length counting | The app strips outer spaces before counting; the database counts the raw value | Count the same way in both | Friendlier for typing | Very small: the two could disagree on edge cases |

#### App behaviour

| Decision | What you chose | What else you could have chosen | Why you chose it | Risk if it is wrong |
|---|---|---|---|---|
| Which app was rebuilt | Rewrote `bandfinder/` in place for `schema2/` | A new `bandfinder2/` folder | You picked this option | The old design's files are mixed in with the new (next row) |
| Old files left in place | `bandfinder/schema/`, `bandfinder/bandfinder.db`, `bandfinder/app.db`, `bandfinder/docs/data-model.md` kept, unused | Delete or archive them | You didn't ask me to delete them | **Already caused confusion:** your health check ran on the old `bandfinder/app.db` |
| Default database path | Full path to `bandfinder2.db` in the top folder | Relative `app.db`, as your prompt said | You picked bandfinder2.db; the full path works from any folder | Low |
| Connections | Each `db.py` function opens and closes its own connection through `open_db()`, all or nothing | One connection per web request | Simple to read; every function is safe on its own | Several connections per page load: fine now, slower under heavy use |
| Friendly error messages | Pick the message by searching the SQLite error text for clues like `length(bio)` | Check every value in Python first | Keeps the rules in the database, as AGENTS.md asks | If a constraint's wording changes, the wrong or a generic message shows |
| Sign-up needs | County, age range, 1 instrument + level, ≥1 genre | Ask for everything on the profile page instead | Your "required" answers in the interview | Sign-up form is long |
| Last instrument | Can't be removed | Allow it | Your "at least one instrument" rule | A user can't swap their only instrument without adding the new one first |
| Extra filters on posts | Filter by instrument and genre | County only | The data model says tags are for filtering | Low |
| Missing pages | No edit pages for posts/comments; no admin page; admins made by SQL | Build them | You didn't ask | "(edited)" never appears through the website; admins can't add instruments in the app |
| Passwords | Minimum 8 characters, Werkzeug's default hashing | Longer minimum, complexity rules | Common minimum | Weak passwords like `password` are allowed |
| Login error | Same message for wrong username or wrong password | Separate messages | Doesn't reveal which usernames exist | Low |
| Photo uploads | PNG/JPG/GIF/WEBP by file name and browser type, 2 MB, random file name in `static/uploads/`, old photo deleted | Check the actual file contents | Simple, no extra library | A non-image file renamed `.png` would be accepted |
| Email shown on profiles | Every logged-in user can see each profile's email ("Contact") | Hide it, or add messaging later | Spec had no messaging and people need a way to get in touch | **Privacy:** anyone who signs up can collect all emails |
| No CSRF protection | Forms have no anti-forgery token | Add Flask-WTF or a hand-made token | Not in the spec; you said no new libraries | Another website could trick a logged-in user into posting or deleting |
| Secret key | Read from `SECRET_KEY`; the app refuses to start without it | A fallback key | Your "no secrets in code" rule | Low |
| Someone else's post vs instrument | Deleting another user's post → 403; another user's instrument → 404 | Same code for both | Your spec said exactly this | Low |
| Deleted users | Shown as *deleted user* in italics, no link | "[removed]", or hide the post | Matches your SET NULL wording | Low |
| Order of tags | `GROUP_CONCAT` order isn't fixed | Sort alphabetically | Simpler SQL | Tags may appear in a different order on different pages |

#### Tests, docs and files

| Decision | What you chose | What else you could have chosen | Why you chose it | Risk if it is wrong |
|---|---|---|---|---|
| Test location | `bandfinder/tests/`, temporary databases via `DATABASE_PATH` | Top-level `tests/` (your album club's) | Keeps Band Finder separate | Plain `python -m unittest` from `bandfinder/` finds 0 tests |
| pytest | Not installed, never checked | Install it | You said no new libraries | Your course asks for "also runs under pytest": unproven |
| Data model location | `docs2/data-model.md` | `docs/data-model.md`, as `AGENTS.md` says | `docs/` held the album club model; you confirmed `docs2/` | **`AGENTS.md` still says the source of truth is `docs/data-model.md`** (next section) |
| Spelling in your answers | Small fixes ("useless", "affect", "it's") | Copy exactly | Easier to read | Your write-up should be in your own words; check you're happy with them |
| Health check answers | Left out your `login_attempt` and `report` answers | Record them all | Those tables aren't in Band Finder | None, unless you meant to add those tables |
| Old spec | `docs2/band-finder-specifications.md` not updated for commitment, genres or 18+ | Update it | You didn't ask | It now contradicts the app |
| Old John Doe photo | Deleted the file with the account | Keep it | It belonged only to that account | Low |

#### Which one to check first

**The data model location in `AGENTS.md`.** It still tells every AI tool that:
- the data model is in `docs/data-model.md`
- the schema is in `schema/`
- the database is `app.db`

All three are your **album club** files, not Band Finder's. Any agent that follows `AGENTS.md` (Gemini, Copilot, or me in a new session) will check Band Finder against the wrong model. Its "stop and ask if the code and data model disagree" rule would then fire constantly, or worse, it would "fix" Band Finder to match the album club.

This has probably already happened: Gemini's week 3 findings described columns that don't exist in Band Finder. Pointing `AGENTS.md` at `docs2/data-model.md`, `schema2/` and `bandfinder2.db` is a two-minute fix that protects every later step. The next thing to check is the old, unused files in `bandfinder/`, for the same reason.

#### Decisions I made that you did not specify
None this time. I only reviewed and didn't change anything.

---

## Prompt 51 — Put the decisions table in the short tracker

### Exact prompt

````text
Put this table into docs2/bandfinder-prompts-tracker.md. If I have already mentioned a reason for these changes before, add that reason for the change, if not leave blank and let me answer.
````

### Exact answer

Done. The table is now in [docs2/bandfinder-prompts-tracker.md](docs2/bandfinder-prompts-tracker.md), under **Prompt 51**, with a new last column called **"My reason"**.

**Reasons I filled in**, because you'd already given them (in your words, with where you said them):

| Decision | Your reason | Where you said it |
|---|---|---|
| Upper/lower case count as the same | "Having same names with lower/upper case could allow for potential fraud impersinator accounts." | docs2/data-model.md |
| Starting lists (counties only) | "32 counties. Only Ireland" / "The county's should never be deleted. They will never change." | Interview |
| New migrations, not editing 001 | "Never edit a migration that has already been applied." | AGENTS.md |
| Friendly error messages | "If the database rejects data (a constraint fails), show the user a friendly message and keep them on the form." | AGENTS.md |
| Sign-up needs | "The rule in the app at sign-up is ok with me." | Interview |
| Extra filters on posts | "Filters are only their to narrow your search." | Health check answers |
| Secret key | "No secrets in code." | AGENTS.md |
| Deleted users | "I want their posts and comments stay, shown as written by 'deleted user'." | Interview |
| Data model location | "Yes the folder docs2/ is where the Band Finder app data model should be." | Prompt 10 |
| Old John Doe photo | "Delete my John doe account entry that I added to the database, so it does not effect this." | Prompt 43 |

**Left blank for you to answer** (27 rows), for example:
- table names, is_admin type, email rule, date format, indexes
- the instrument and genre picks
- the connection approach, passwords, photo checks
- **email shown on profiles**, **no CSRF protection**
- missing edit/admin pages, test location, pytest, the old spec and old files

Your words are copied exactly as you wrote them, spelling included.

I also logged the previous prompt (the decisions review) and this one in both trackers, as Prompts 50 and 51.

### Decisions I made that you did not specify
- **The table went in as a new tracker entry (Prompt 51)** at the bottom of the file, split into the same three groups.
- **The column name "My reason"**, and the other columns reworded from "you" to "the AI" (for example "What the AI chose"), so the file reads correctly as your log.
- **AGENTS.md rules count as reasons you'd already given**, since you wrote that file.
- **"Starting lists" has only the county part filled in.** You haven't given a reason for my instrument and genre picks.

---

## Prompt 52 — A specific error message for every mistake

### Exact prompt

````text
| Login error | Same message for wrong username or wrong password | Separate messages | Doesn't reveal which usernames exist | Low | I am going to change this to have different error messages. Errors need to be understandable for all levels of users. |

I want to change this. I want all error handling messages to be unique to what the error is. 'Username inccorect', 'password too short' etc.

Document this change in the 'changes I made later' section.
````

### Exact answer

Done. **Every mistake now has its own message**, and login tells you exactly what went wrong. All **109 tests pass**: 102 updated, plus 7 new ones that check the new messages.

**Examples of the new messages**

| Where | Before | Now |
|---|---|---|
| Login | "Incorrect username or password." | "No account was found with that username." / "That password is incorrect. Please try again." / "Please enter your username." / "Please enter your password." |
| Sign-up | "Please fill in a username, email and password." | "Please enter a username." / "Please enter your email address." / "Please enter a password." |
| Sign-up | "Usernames must be 3-30 characters." | "Your username is too short. It must be at least 3 characters." / "Your username is too long. It can be at most 30 characters." |
| Sign-up | "Passwords must be at least 8 characters." | "Your password is too short. It must be at least 8 characters." |
| Sign-up | "Please choose an option from the list." | "Please choose your county." / "That county is not on the list…" / "Please choose your main instrument." / "Please choose a skill level." |
| Profile | "Years playing must be a whole number from 0 to 80." | "Years playing must be a whole number, for example 5." / "…can't be less than 0." / "…can be at most 80." |
| New post | "Please give your post a title and a description." | "Please give your post a title." / "Please write a description for your post." / "Your title is too long…" |
| Comment | "Comments can't be blank and can be at most 1,500 characters." | "Your comment can't be empty." / "Your comment is too long. It can be at most 1,500 characters." |

**What I changed**
- **[bandfinder/app.py](bandfinder/app.py):**
  - Small check functions (for username, password, county, age range, instrument, skill level, genres and lengths) run before saving. Each returns the message for the **first** problem it finds.
  - If the database itself rejects something, each database rule now has its own message too. That covers someone getting past the form.
  - Generic messages like "Please fill in every required field" are gone.
- **[bandfinder/tests/test_app.py](bandfinder/tests/test_app.py):** 4 tests updated to the new wording, and 7 new tests: wrong password vs unknown username, username too long, password too short, missing email, county not on the list, negative years playing, comment too long, and missing title vs missing description.
- **[docs2/data-model.md](docs2/data-model.md):** a new row in "What I changed after testing" (2026-12-01) with your reason, in your words.
- **[docs2/bandfinder-prompts-tracker.md](docs2/bandfinder-prompts-tracker.md):** your reason is now in the "My reason" column of the "Login error" row in the Prompt 51 table.

The database and its rules are unchanged, and the health check still finds no SQL built from glued-together strings.

**One thing to be aware of:** separate login messages let anyone check whether a username exists on Band Finder, by trying it on the login page. That's the trade-off you chose for clearer messages.

I added this prompt to both trackers as Prompt 52.

### Decisions I made that you did not specify
- **The exact wording of every message.**
- **Only the first problem is shown** when a form has several mistakes, not a list of all of them.
- **Lists are checked before saving**: a county, instrument or genre that isn't on the list gets its own message, instead of the general "choose from the list".
- **The section is "What I changed after testing"** in `docs2/data-model.md`, which I took to be your "changes I made later" section.
- **I didn't add this to the "Decisions I have made" table in `AGENTS.md`**, because you didn't ask.

---

## Prompt 53 — Re-add Prompt 52 to the short tracker

### Exact prompt

````text
re add this prompt into the prompt tracker
````

### Exact answer

Done. **Prompt 52** (specific error messages) is back in [docs2/bandfinder-prompts-tracker.md](docs2/bandfinder-prompts-tracker.md), at the bottom after Prompt 51.

What happened: I had added it, but you then saved your own edits to that file (your answers in the "My reason" column, such as "Needed updating."). Your save replaced the version that had Prompt 52 in it. I've added it back without touching any of your edits, including your wording on the "Login error" row.

The detailed tracker, `docs2/DETAILED-bandfinder-prompt-tracker.md`, already had Prompt 52, so it didn't need fixing.

I added this prompt to both trackers as Prompt 53.

### Decisions I made that you did not specify
None.

---

(The prompts asking "What are my delete rules I choose" and asking for them as short bullet points were not tracked, because I asked for them not to be.)

---

## Prompt 54 — Mermaid ERD image

### Exact prompt

````text
Can track this prompt and answer.

Create a Mermaid diagram and store the image in Screenshots/ folder.
````

### Exact answer

Done. The diagram is saved in **`docs2/Screenshots/`** as three files:

- **[bandfinder-erd.png](docs2/Screenshots/bandfinder-erd.png):** the image, ready for your write-up.
- **[bandfinder-erd.svg](docs2/Screenshots/bandfinder-erd.svg):** the same image, but it stays sharp when you zoom in.
- **[bandfinder-erd.mmd](docs2/Screenshots/bandfinder-erd.mmd):** the Mermaid text behind it, so you can edit it later (for example at https://mermaid.live).

**What it shows:** your current Band Finder database, with all 10 tables, their fields and rules (UNIQUE, 3–30 with no spaces, 18+ age ranges, length limits). Each line between tables is labelled with **what it means and its delete rule**:
- **CASCADE**: user → instrument/genre picks; post → comments, instruments wanted, genre tags
- **SET NULL**: user → posts and comments ("deleted user")
- **RESTRICT**: county → users and posts; instrument and genre → everything that uses them

It matches the database after all five migrations, so commitment is gone from both user and post.

**How I made it:** there's no Mermaid tool installed on your computer, so I drew it in the built-in browser using the Mermaid library from the internet. Only the library was downloaded; none of your project data was sent anywhere. The temporary files I used for this are removed.

I added this prompt to both trackers as Prompt 54.

### Decisions I made that you did not specify
- **An ERD of the whole database** with the delete rules on the lines, since we'd just been looking at your delete rules.
- **The folder `docs2/Screenshots/`**, since that's the existing Screenshots folder.
- **The file names**, `bandfinder-erd.*`.
- **Saved as PNG, plus an SVG and the `.mmd` source.**
- **The PNG is drawn at double size** (4740 × 3204 pixels), so it stays readable in a document.

---

(The prompt asking to fix the pull request conflicts was not tracked, because I asked for it not to be.)

---

## Prompt 55 — Week 6 UI review file

### Exact prompt

````text
[Screenshot: a table with the columns "Heuristic" and "What to check on your app":
Visibility of system status | Does anything confirm a task was saved?
Match to the real world | Is the language yours or the database's?
User control and freedom | Can you cancel out of a form?
Consistency and standards | Do all buttons look and behave alike?
Error prevention | Can you submit an empty form?
Recognition over recall | Do you have to remember ids?
Flexibility and efficiency | Any shortcut for frequent actions?
Aesthetic and minimalist design | Is anything on screen not earning its place?
Recover from errors | Is the error message actionable?
Help and documentation | Is any needed?]

Create me a file called week06-ui-review.md in the docs2/ folder. Put the attached table in it with a score section for each. Let me score them against my current webpage.
````

### Exact answer

Done. I created [docs2/week06-ui-review.md](docs2/week06-ui-review.md), ready for you to score.

**What's in it**
- **A scoring guide** from 1 (not done at all) to 5 (excellent, nothing to fix).
- **Your table**, with all 10 heuristics and their "What to check on your app" questions copied word for word from your screenshot, plus three empty columns for you:
  - **Score (1–5)**
  - **What I found on my webpage**: what you saw when you checked
  - **What I will change**: your fix, if any
- **A total** out of 50.
- **"The three changes I will make first"**, a short list for your top fixes.

I haven't filled in any scores, so they're your own judgement of your webpage. To check each one, run the app (`python app.py` from the `bandfinder` folder, with `.venv` active and `SECRET_KEY` set) and try it at http://127.0.0.1:5000.

I added this prompt to both trackers as Prompt 55.

### Decisions I made that you did not specify
- **A 1–5 score scale**, with a short meaning for each number.
- **The extra columns** "What I found on my webpage" and "What I will change", so each score has a reason.
- **The total out of 50, and the "three changes" list.**
- **A "Reviewed by / Date" line** at the top, like your week 3 review.

---

(The prompt asking how to check the current branch in Git Bash was not tracked, because I asked for it not to be.)

---

## Prompt 56 — Which branch for the UX/UI work?

### Exact prompt

````text
I want to work on the UX/UI design of my band finder webpage. Should I create a new branch?? work in this branch or just work off the main?
````

### Exact answer

**Create a new branch.** Here's why, and how.

**Why not the other two:**
- **Not on `main`:** main should only get finished, checked work through a pull request. If the UX/UI work goes wrong halfway, main would be broken too.
- **Not on `bandfinder-data-model`:** that branch's job is done. Its pull request (#6) is **already merged into main**. Starting the new work there would mix two different jobs in one branch, and it's 1 commit behind main.

**A new branch** keeps the design work in one place: easy to review as one pull request, and easy to throw away if you change your mind. It's also the same pattern you've used all along (one branch per job).

**How (Git Bash, from the project folder):**

1. Go to main and get the latest version (with your merged PR #6):
```bash
git switch main
```
```bash
git pull
```

2. Make the new branch from it:
```bash
git switch -c feature/bandfinder-ux-ui
```

3. Check you're on it:
```bash
git branch --show-current
```

**Your uncommitted files come with you.** You have three changes not yet committed: the two trackers and the new `docs2/week06-ui-review.md`. Git carries uncommitted changes across when you switch branches, so they'll end up on the new branch, which suits them, since the week 6 review is the start of the UX/UI work. Commit them there as your first commit.

When the design work is done, push the branch and open a pull request into main, the same as PR #6.

I added this prompt to both trackers as Prompt 56.

### Decisions I made that you did not specify
- **The branch name `feature/bandfinder-ux-ui`**, following your earlier `feature/...` names. Choose another if you like.
- **I didn't switch branches or commit anything.** These are just the steps for you to run.

---

## Prompt 57 — "git switch main" refused

### Exact prompt

````text
$ git switch main
error: Your local changes to the following files would be overwritten by checkout:
        docs2/DETAILED-bandfinder-prompt-tracker.md
        docs2/bandfinder-prompts-tracker.md
Please commit your changes or stash them before you switch branches.
Aborting
(.venv)
````

### Exact answer

Nothing is broken. Git stopped you to protect your work, and I should have spotted this before giving you those steps, sorry.

**Why it refused:** your **local** `main` is old. It's still at "Added some edits to responsive UX/UI design" (before Band Finder existed), so it doesn't have the two tracker files at all. Switching to it would have wiped your uncommitted changes to them, so Git refused.

I also found one more thing: you have a commit, **"Added mermaid ERD file /Screenshots"**, that's on your branch but **not on GitHub and not in main** yet.

**The easiest fix:** make the new branch from where you are now, so everything comes with you, then bring in the latest main. I checked that main merges in with **no conflicts**.

Run these one at a time from the project folder in Git Bash:

1. Make the new branch here (your uncommitted changes and the ERD commit come with it):
```bash
git switch -c feature/bandfinder-ux-ui
```

2. Commit the trackers and the week 6 review:
```bash
git add docs2/bandfinder-prompts-tracker.md docs2/DETAILED-bandfinder-prompt-tracker.md docs2/week06-ui-review.md
```
```bash
git commit -m "Add week 6 UI review and update prompt trackers"
```

3. Bring in the latest main from GitHub:
```bash
git pull origin main
```
If an editor opens asking for a merge message, save and close it. In Vim, type `:wq` and press Enter.

4. Check:
```bash
git status
```
It should say `On branch feature/bandfinder-ux-ui` and "nothing to commit, working tree clean".

You're then ready to start the UX/UI work. Your local `main` will still be old, but that doesn't matter. You'll update it later with `git switch main` then `git pull`, once the working tree is clean.

I added this prompt to both trackers as Prompt 57.

### Decisions I made that you did not specify
- **Branch from the current branch instead of from main**, so the unpushed ERD commit and your uncommitted files come along safely.
- **The commit message**, "Add week 6 UI review and update prompt trackers". Change it if you like.
- **I didn't run any of the Git commands myself.**

---

## Prompt 58 — Why can't I see week06-ui-review.md on GitHub?

### Exact prompt

````text
On my Github repo I cant see the week6-ui-review.md doc. Ia that because I havent pushed the files yet?
````

### Exact answer

**Yes, exactly.** I checked:
- You're on `feature/bandfinder-ux-ui`.
- The file **is committed** ("Add week 6 UI review and update prompt trackers"), and you've pulled main in.
- But the branch **only exists on your computer**: it isn't on GitHub yet.

A commit stays on your computer until you push it.

**To put it on GitHub** (Git Bash, project folder). I've just added this prompt to the two trackers, so commit those first:

```bash
git add docs2/bandfinder-prompts-tracker.md docs2/DETAILED-bandfinder-prompt-tracker.md
```
```bash
git commit -m "Update prompt trackers"
```
```bash
git push -u origin feature/bandfinder-ux-ui
```

`-u` links your local branch to the GitHub one, so next time a plain `git push` is enough.

**Where to find it on GitHub:** the repo's front page shows **main** by default, and the file won't be on main until you merge a pull request. To see it now, click the **branch dropdown** (it says `main`, top left of the file list), pick **feature/bandfinder-ux-ui**, then open `docs2/week06-ui-review.md`.

I added this prompt to both trackers as Prompt 58.

### Decisions I made that you did not specify
- **The commit message** "Update prompt trackers".
- **I didn't commit or push anything myself.**

---

## Prompt 59 — Tailwind redesign from docs2/UI_spec.md

### Exact prompt

````text
For my Band Finder webpage, rewrite my Flask templates using Tailwind CSS. Mobile-first and responsive. Use semantic HTML5.

I have a UI-spec.md file stored in docs2/. Follow and action each point in the specification doc on my Band Finder application. 

Please let me know if you have any concerns.
````

### Exact answer

Before starting, the assistant asked three questions:

| Question | My answer |
|---|---|
| How should Tailwind be added? Your computer has no Node.js, which Tailwind normally needs to build its CSS. (Options: Tailwind Play CDN (Recommended) / Standalone Tailwind CLI) | Tailwind Play CDN (Recommended) |
| Your spec renames 'New post' in the menu to 'Forum', but the menu already has 'Posts' (the list of posts). That link would open the new-post form. Which menu do you want? (Options: Posts→Forum, New post→button / Exactly as the spec says) | I mean on the navigation bar it says 'New Post'. Change that to 'Forum'. |
| Your spec says 'Status shown as a pill, with text as well as colour'. Band Finder has no status field since commitment was removed. What should be a status pill? (Options: Skill levels and labels (Recommended) / Skill levels only) | Skill levels and labels (Recommended) |

Final answer:

Done. Every template is rewritten with Tailwind in a dark, green-accented "music app" style, and every point in [docs2/UI_spec.md](docs2/UI_spec.md) is actioned. **All 111 tests pass.** I also checked it in the browser on desktop and a phone-sized screen.

**Each spec point**

| Spec point | What I did |
|---|---|
| Keep routes, form actions and field names exactly | Unchanged. I compared every `name=` and `action=` in every template before and after, and they're identical. |
| Spotify / GarageBand-like look | Dark background, near-black cards, bright green accent, rounded "pill" buttons, bold headings, a green-gradient landing banner and profile header. No Spotify logos or names are used. |
| Show **all** errors, in red, under each box, with important words in bold | `app.py` now runs **every** check and returns a message for each field. Each appears in red under its own box (for example "Please give your post a **title**." *and* "Please write a **description** for your post."). A red box at the top says "Please fix 4 problems shown in red below." The fields with problems get a red border too. |
| Rename "New post" in the navigation to "Forum" | Done. The menu is now Posts · Musicians · **Forum** · your name · Log out. "Forum" opens the new-post form. |
| Mobile-first: one column under 640px, two above | Lists of posts, musicians, form fields and filters are one column on phones and two from 640px (Tailwind `grid-cols-1 sm:grid-cols-2`). |
| Tailwind utility classes | Used throughout, plus a few shared building blocks (buttons, boxes, pills) made from Tailwind utilities with `@apply`, so they're the same everywhere. |
| Semantic landmarks: header, nav, main, footer | Every page has them, plus `article` for posts, profiles and comments, `section`s with headings, `time` for dates, and a "Skip to main content" link. |
| Every input has a `<label for=...>` | Every input, dropdown, text box and checkbox has its own id and a matching label. Checkbox groups also have a `fieldset` and `legend`. |
| Status as a pill, with text as well as colour | Skill levels are pills with the word in them: **Beginner** (blue), **Intermediate** (amber), **Advanced** (green), **Professional** (pink). There are also **Admin** and **Edited** pills, and the "Saved" and "Problem" message pills. |
| One visually distinct primary action per screen | One bright green button per page, for example **Create account**, **Log in**, **New post**, **Publish post**, **Save profile**, **Comment**, **Filter** (on Musicians) or **Edit profile** (on your own profile). Everything else uses outlined or plain buttons. |
| Visible focus on every interactive element | A bright green outline appears around any link, button, box or checkbox reached with the keyboard (Tab key). |
| Body text contrast at least 4.5:1 | Light text on near-black throughout. The dimmest text (grey on the cards) is about 7:1, and the red error text about 6:1. |

**Files changed**
- **[bandfinder/app.py](bandfinder/app.py):** errors are collected per field instead of "first problem only", messages mark important words in bold, and success/problem messages are labelled. The routes are the same.
- **Every template** in `bandfinder/templates/`: `base.html` (loads Tailwind, has the header/nav/footer), `_macros.html` (pills, field errors, avatars, checkboxes), plus landing, register, login, error, musicians, user, profile_edit, posts, post_new, post.
- **[bandfinder/tests/test_app.py](bandfinder/tests/test_app.py):** message checks now read the page text (the bold tags would otherwise get in the way), and 2 new tests prove **all** errors show at once, each under its own box.

**Concerns**
1. **The Tailwind CDN needs the internet**, and Tailwind says it's meant for development, not a live website. Without internet the pages still work, but they're unstyled. Before going live, switching to a built CSS file would fix this.
2. **No "Cancel" or "Are you sure?" yet.** Your week 6 review mentions these, but they aren't in the spec, so I didn't add them. "Are you sure?" before deleting would need a little JavaScript.
3. **`static/style.css` is no longer used.** Tailwind replaces it. I left the file in place, and it can be deleted.
4. **Browser pop-up checks are switched off on the forms** (`novalidate`), so the server can show every error at once in your style, rather than the browser stopping at the first empty box.

I added this prompt to both trackers as Prompt 59.

### Decisions I made that you did not specify
- **The colours:** Tailwind's green-500 accent, neutral-950/900 backgrounds, and pill colours per skill level.
- **The landing page's two feature cards**, the "Skip to main content" link and the footer text.
- **The "Please fix N problems" summary** at the top of a form with errors.
- **Flash messages** labelled with a **Saved** or **Problem** pill, and a new "Your comment was added" message.
- **The Admin and Edited labels** are now pills reading "Admin" and "Edited", instead of "(admin)" and "(edited)" text. The menu still shows "(admin)" after an admin's name.
- **`novalidate`** on forms, so all errors come from the server.
- **Genres** on musician and post cards are shown as small tags.
- **I tested on a copy of your database**, not `bandfinder2.db`, and added 1 test user and post to the copy only.

---

## Prompt 60 — Dark/light mode switch

### Exact prompt

````text
Create a Dark/light mode switch located in teh top right, left of the user name.
````

### Exact answer

Done. There's now a **Light/Dark switch** in the top-right menu, just **left of your username**. When you're logged out, it sits left of "Log in". All 111 tests still pass, and I checked both modes in the browser.

**How it works**
- The switch shows a **moon and the word "Dark"** in dark mode, and a **sun and "Light"** in light mode, so it's text as well as an icon, like your status pills.
- Clicking it swaps the whole page straight away, with no reload.
- Your choice is **remembered** in the browser, so it stays the same on every page and next time you visit.
- **Dark is the default**, since that's the main Band Finder look.
- It works with the keyboard too: Tab to it and press Enter, and you get the same green focus outline. Screen readers hear "Dark mode is on. Switch mode".

**What I changed**
- **[bandfinder/templates/base.html](bandfinder/templates/base.html):**
  - The switch button, plus about 20 lines of plain JavaScript (no framework) to flip and remember the mode.
  - The page's greys, white and black are now set by a small list of colour settings for each mode, so every page changes colour by itself without each template needing two versions.
  - Error text, the red/green message boxes, links, the danger button and the focus outline use **darker shades in light mode**, so they keep at least 4.5:1 contrast on the light background.
- **`landing.html`** and **`user.html`:** the green banner and profile header stay dark green with white text in both modes.
- **`login.html`**, **`register.html`**, **`profile_edit.html`** and **`_macros.html`:** small colour fixes for light mode (links, the Remove button, the letter on avatars).

**Not changed:** `app.py`, the routes, the database, and all form field names.

I added this prompt to both trackers as Prompt 60.

### Decisions I made that you did not specify
- **Dark is the default**, and the choice is saved in the browser (`localStorage`), not in the database, so it's per browser rather than per account.
- **The switch label shows the current mode** ("Dark" or "Light") with a moon or sun icon.
- **It's also shown when logged out**, left of "Log in".
- **The exact light-mode colours:** light grey page, white cards, and dark green or dark red for links and errors.
- **The landing banner and profile header stay dark green in both modes.**
- **A small piece of plain JavaScript**, since a switch can't work without it. It isn't a JavaScript framework.

---

## Prompt 61 — Screenshots of the pages before the UI_spec redesign

**Date:** 2026-12-05

_(The prompt about switching back to main was not tracked, as asked.)_

### Exact prompt

````text
I forgot to grab screenshots of the pages before I got you to work on the UI_spec. Is it possible to get those screenshots?
````

### Exact answer

Yes, and they're done. Git still had the old version of your pages, so I rebuilt the site exactly as it looked **before the UI_spec redesign** and took screenshots of it.

**Where they are:** [docs2/Screenshots/before-ui-spec/](docs2/Screenshots/before-ui-spec/), 12 PNG files:

| File | Page |
|---|---|
| `01-landing.png` | Home page (logged out) |
| `02-register.png` | Sign up |
| `03-login.png` | Log in |
| `04-posts.png` | Posts list with filters |
| `05-post-detail.png` | One post with a comment |
| `06-new-post.png` | New post form |
| `07-musicians.png` | Musicians search |
| `08-profile.png` | john_doe's profile |
| `09-edit-profile.png` | Edit profile |
| `10-not-found.png` | 404 page |
| `11-landing-narrow.png` | Home page on a narrow screen |
| `12-posts-narrow.png` | Posts on a narrow screen |

**How I did it**
- I took the app from your commit `a33bf14`, the last one before the Tailwind commit, and ran it from a temporary folder, so your project files weren't touched.
- It ran on a **copy** of `bandfinder2.db`. Your real database wasn't changed.
- Your database had no posts, so I added **one sample post and comment to the copy only** ("Drummer wanted for indie rock band"). That way the post pages aren't empty.
- The logged-in pages are shown as **john_doe**.
- A browser running in the background with no window took the pictures, and I looked over a few to check they're right.

**Worth knowing for your UI review:** on the old Edit profile page, the instrument's **Remove button is an empty red box** with no readable text. That's a real problem the redesign fixed, so it's a good "before" example.

**Small limits**
- The "narrow" pictures are 500px wide, not phone width (about 390px). A background browser can't draw a window narrower than about 500px, so a true phone-sized picture would have cut off the right side of the page.
- The screenshots show the old page design and also the old error-message style, because the specific error messages were added in the same batch of changes.

The pictures aren't committed yet. When you're ready:
```powershell
git add docs2/Screenshots/before-ui-spec
```
```powershell
git commit -m "Add screenshots of pages before UI_spec redesign"
```

I added this prompt to both trackers as Prompt 61.

### Decisions I made that you did not specify
- **The folder name** `docs2/Screenshots/before-ui-spec/` and the numbered file names.
- **Which pages to capture:** all 10 page types, plus 2 narrow-screen ones.
- **Using commit `a33bf14`** as the "before" version.
- **Adding a sample post and comment** to the database copy, and showing the logged-in pages as john_doe.
- **Window sizes:** 1280px wide for desktop and 500px for narrow.

---

## Prompt 62 — Screenshots of the pages after the UI_spec redesign

**Date:** 2026-12-05

### Exact prompt

````text
Could you get the same screenshots now for the new updated page after the UI_Spec.md was used.
````

### Exact answer

Done. I took the same 12 screenshots of the **new design** (after the UI_spec redesign and the dark/light switch). They use the same page names, window sizes and sample data as the "before" set, so you can put them side by side.

**Where they are:** [docs2/Screenshots/after-ui-spec/](docs2/Screenshots/after-ui-spec/)

| Before | After |
|---|---|
| `before-ui-spec/01-landing.png` | `after-ui-spec/01-landing.png` |
| `before-ui-spec/02-register.png` | `after-ui-spec/02-register.png` |
| ... | ... |
| `before-ui-spec/12-posts-narrow.png` | `after-ui-spec/12-posts-narrow.png` |

All 12 file names match between the two folders: 01-landing, 02-register, 03-login, 04-posts, 05-post-detail, 06-new-post, 07-musicians, 08-profile, 09-edit-profile, 10-not-found, 11-landing-narrow and 12-posts-narrow.

**How I did it**
- I ran your current app on a **copy** of `bandfinder2.db`, with the same sample post and comment as last time. Your real database wasn't changed.
- The logged-in pages are shown as **john_doe** again.
- I checked several of the pictures. The Tailwind styling loaded properly, and you can see the **Dark** switch, the **Forum** link, the coloured skill pill and the Remove button, which is now readable.

**Small notes**
- They're all in **dark mode**, because that's the default.
- Like the "before" set, the narrow ones are 500px wide, and long pages are cut off at the bottom of the window, at the same sizes as before so they line up.
- The new design needs the internet to load Tailwind, and the screenshots were taken while online.

Not committed yet. When you're ready:
```powershell
git add docs2/Screenshots/after-ui-spec
```
```powershell
git commit -m "Add screenshots of pages after UI_spec redesign"
```

I added this prompt to both trackers as Prompt 62.

### Decisions I made that you did not specify
- **The folder name** `docs2/Screenshots/after-ui-spec/`, with the same file names as the "before" folder.
- **Dark mode only**, since it's the default.
- **The same sample post, user and window sizes** as the "before" set, so the two sets compare fairly.

---

## Prompt 63 — Irish colour scheme instead of Spotify green and black

**Date:** 2026-12-05

### Exact prompt

````text
Make sure to log these prompts and answers today. 

I think the green 'Spotify' like colour is a bit too much like Spotify. I think the design of the page with Spotify like buttons, forums etc are ok. I just think the green colour and black (in dark mode) make it look too much like Spotify. Maybe can we make the colour scheme a bit more 'Irish' themed as it is an Irish page.

Include this in the UI_spec.md file and things I changed.
````

### Exact answer

Done. Band Finder now uses an **Irish colour scheme**, taken from the Irish flag. The Spotify-like layout (rounded buttons, cards, forum) is the same. Only the colours changed.

**What it looks like now**
- **Green:** the bright Spotify green is now the **green of the Irish flag** (#169B62), a deeper, bluer green. The banner, profile header, logo, links and "Saved" messages use it.
- **Orange:** the main button on each page ("Create a profile", "New post", "Save profile", "Comment" and so on) is now **Irish orange** (#FF883E) with dark text. It stands out clearly from the green, so there's still one obvious main action per screen.
- **No more black:** dark mode now uses a **deep bottle green** instead of pure black. This was the biggest part of the "Spotify look".
- **Light mode** uses a soft **cream** page with white cards and dark green-grey text, instead of plain grey.
- **A tricolour stripe:** a thin **green, white and orange** line runs across the top of every page.
- The "For musicians in Ireland" and "Musician" labels are orange, and the keyboard focus outline is orange in dark mode so it's easy to see on green.

**Checked**
- I looked at the home page, posts, a post, and the profile page in **both dark and light mode**.
- Text still meets the **4.5:1 contrast** rule: dark text on the orange buttons, and white text on the green banners.
- All **111 tests pass**.

**Files changed**
- [bandfinder/templates/base.html](bandfinder/templates/base.html): the colour settings (green, orange, and the dark and light backgrounds), the orange main button, the tricolour stripe and the logo.
- `landing.html`, `user.html`, `_macros.html` and `error.html`: small colour swaps (banner, header, avatar letter, 404 number).
- [docs2/UI_spec.md](docs2/UI_spec.md): a new bullet for the Irish colour scheme, with your reason.
- [docs2/data-model.md](docs2/data-model.md): a new row in **"What I changed after testing"**, dated 2026-12-05, with your reason in your own words.

Not changed: `app.py`, the routes, the database and all form field names.

**Logging:** this is Prompt 63 in both trackers. I also added **"Date: 2026-12-05"** to today's entries (Prompts 61, 62 and 63) in both files.

**Note:** the screenshots in `docs2/Screenshots/after-ui-spec/` were taken before this change, so they still show the Spotify green.

### Decisions I made that you did not specify
- **The exact colours:** Irish flag green #169B62 and orange #FF883E, plus the bottle-green dark background and the cream light background.
- **The main buttons are orange, not green.** A green button got lost on the green banner.
- **Adding the tricolour stripe** at the top of the page. In light mode the white part of the stripe blends into the white header.
- **The focus outline is orange in dark mode.** It stays dark green in light mode.
- **The skill pill colours (blue, yellow, green, pink) were kept.** They show skill level, not the brand colour.
- **Adding dates** to today's tracker entries, because I read "log these today" as wanting them dated.

---

## Prompt 64 — Retake the after-ui-spec screenshots with the Irish colours

**Date:** 2026-12-05

### Exact prompt

````text
Yes, retake them
````

### Exact answer

Done. I retook all 12 screenshots in [docs2/Screenshots/after-ui-spec/](docs2/Screenshots/after-ui-spec/), so they now show the **Irish colour scheme**: flag green, the orange main buttons, bottle green instead of black, and the tricolour stripe at the top.

- They have the same file names, sizes, sample post and john_doe login as before, so they still line up with `before-ui-spec/`.
- The new pictures replaced the old ones, so the Spotify-green versions are gone from that folder. They're still in Git if you committed them earlier.
- I checked several of them (sign up, edit profile, the narrow home page) and the new colours show correctly.
- They're in dark mode, the default.
- I ran it on a copy of the database again, so your real `bandfinder2.db` wasn't changed.

Not committed yet. When you're ready:
```powershell
git add docs2/Screenshots/after-ui-spec
```

I added this prompt to both trackers as Prompt 64, dated 2026-12-05.

### Decisions I made that you did not specify
- **Replaced the old after-ui-spec pictures** instead of keeping the Spotify-green set in a separate folder.

---

## Prompt 65 — Enter on a genre checkbox pressed "Create account"

**Date:** 2026-12-05

### Exact prompt

````text
I am working on the accessibility of the page. I am tabbing through the page to see can I completley navigate and create an account through the page without using a mouse. When I get to the choose genre section I cant choose the genre with enter without it clicking 'Create Account'.
````

### Exact answer

Good catch. This is how plain HTML checkboxes behave in every browser: **Space** ticks a checkbox, and **Enter** sends the whole form, which pressed "Create account" for you. Many keyboard users expect Enter to work too, so I've fixed it.

**What I changed**
- **Pressing Enter on a checkbox now ticks or unticks it**, the same as Space, and **no longer sends the form**.
- **Space still works**, and Enter on any other field or on the "Create account" button works as before.
- The fix is a few lines of plain JavaScript in [bandfinder/templates/base.html](bandfinder/templates/base.html), so it works on **every page with checkboxes**: Sign up (genres), Edit profile (genres) and New post (instruments wanted and genres).

**Checked with the keyboard on the Sign up page** (on a copy of the database)
- I tabbed to "Alternative" and pressed **Enter**: it ticked, and the page stayed on Sign up with no form sent.
- I tabbed to "Blues" and pressed **Enter**, then to "Classical" and pressed **Space**: all three ticked.
- I pressed **Enter** on "Classical" again and it **unticked**.
- The focused checkbox has a clear **orange outline**, so you can see where you are.
- All **111 tests pass**.

**Tip for your accessibility testing:** inside the form, **Tab** moves forward, **Shift+Tab** moves back, **Space or Enter** ticks a checkbox, and the **arrow keys** change a dropdown (County, Age range and so on). When you get to "Create account", press Enter to send.

Not changed: `app.py`, the routes, the database and all form field names. Nothing is committed.

I added this prompt to both trackers as Prompt 65, dated 2026-12-05.

### Decisions I made that you did not specify
- **Enter ticks or unticks the box** (like Space), rather than jumping to the next box.
- **It applies to every checkbox on the site**, not only the Sign up genres.
- **I didn't add it to `UI_spec.md` or "What I changed after testing".** Tell me if you'd like it recorded there too.

---

## Prompt 66 — Revert Enter on checkboxes, add a Help page with accessibility controls

**Date:** 2026-12-05

### Exact prompt

````text
OK I was not aware of Space being an option. Revert to the method before. Keep enter for submitting the whole page. Maybe add a new page in the Nav bar called 'Help' On that page have a accessibility section that describes and explains the controls for accessibility. 

Record this in the things I changed after.
````

### Exact answer

Done. Enter is back to sending the whole form, and there's a new **Help** page in the menu with an **Accessibility** section.

**1. Reverted**
- I removed the script that made Enter tick a checkbox. Checkboxes work as in every browser again: **Space** ticks or unticks, **Enter** sends the form.

**2. New Help page** ([bandfinder/templates/help.html](bandfinder/templates/help.html), at `/help`)
- **"Help" is in the navigation bar**, left of the Light/Dark switch. It shows **whether you're logged in or not**, so people can read it before signing up.
- The **Accessibility** section has:
  - A **keyboard controls table**: Tab, Shift+Tab, **Space** (tick a box), **Enter** (open a link, press a button or send the whole form, with a note to use Space for tick boxes), the arrow keys (drop-down lists) and Esc. The keys are shown as small key caps.
  - **Other help:** the "Skip to main content" link, how mistakes are shown in red under each box, pills always having words as well as colours, the Light/Dark switch, and screen reader support.
- I checked it in the browser in **dark and light mode**.

**3. Tests**
- New test: `/help` opens (200), explains Space, and the Help link is in the menu for visitors.
- All **112 tests pass** (111 before, plus the new one).

**4. Recorded**
- A new row in **"What I changed after testing"** in [docs2/data-model.md](docs2/data-model.md), dated 2026-12-05, with your reason in your own words.
- This prompt is Prompt 66 in both trackers.

**Files changed:** `app.py` (one new route, `/help`), `base.html` (Help link, key-cap style, removed the Enter script), the new `help.html`, and `tests/test_app.py`. The database and form field names weren't changed. Nothing is committed.

### Decisions I made that you did not specify
- **The page address `/help`**, and the route name `help_page`.
- **Help is shown to everyone**, logged in or not, placed just left of the Light/Dark switch.
- **The content of the Help page:** the keys listed, the "Other help" points, and the wording ("tick box" rather than "checkbox", to keep it plain).
- **The keys look like small key caps** (a style for `<kbd>`).
- **The test I added** for the Help page.
