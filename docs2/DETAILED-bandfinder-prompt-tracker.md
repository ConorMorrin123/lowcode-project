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
