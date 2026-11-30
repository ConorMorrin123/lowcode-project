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
