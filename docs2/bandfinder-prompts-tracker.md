# Band Finder — Prompts Tracker

A log of every prompt I give the AI assistant while building Band Finder, with a short summary of its answer. Newest entries go at the bottom.

---

## Prompt 1 — Build the app from the specification

**Prompt:** "Log every prompts from now on in docs2/bandfinder-prompts-tracker.md. Here is the specification for a website I want to build: [Band Finder specification, same as docs2/band-finder-specifications.md]. Build this application. Give me every file separately, with its full path. Do not explain the code."

**Answer summary:** The assistant first asked which ON DELETE behaviour to use for each foreign key (the project rules say it must not choose these itself), then built the Flask + SQLite app in `bandfinder/`: migration files, `db.py` with `get_connection()`, `app.py` with every route in the spec, Jinja2 templates with one base template, a stylesheet, and `unittest` tests for every constraint, the delete rules and data surviving a restart.

## Prompt 2 — Hold off on committing

**Prompt:** "Not yet" (answer to "Commit Band Finder to feature/bandfinder2-task-app?")

**Answer summary:** The assistant did not commit. The Band Finder files stay uncommitted in `bandfinder/` until asked.

## Prompt 3 — How to run the app

**Prompt:** "Please give me instructions on how to run the application"

**Answer summary:** The assistant gave step-by-step PowerShell instructions: activate the `.venv`, install Flask from `requirements.txt`, create the database with `tools/migrate.py`, set `SECRET_KEY`, start the app with `python app.py` and open http://127.0.0.1:5000, plus how to run the tests.

## Prompt 4 — Run instructions for Git Bash

**Prompt:** "Please give me these command in GIT Bash"

**Answer summary:** The assistant rewrote the run steps as Git Bash commands: `cd` with forward slashes, `source ../.venv/Scripts/activate`, `pip install -r requirements.txt`, `python ../tools/migrate.py bandfinder.db`, `export SECRET_KEY=...`, `python app.py`, and the test command.

## Prompt 5 — Create the Week 3 review file

**Prompt:** "Create a file week03-review.md in the folder docs2/. Insert this following template: [Week 3 — AI Code Review template]. Dont change any of the content."

**Answer summary:** The assistant created `docs2/week03-review.md` containing the template exactly as given, with no changes.

## Prompt 6 — Fix the username length finding

**Prompt:** "Could you fix this error: app.py:126 Username length check allows up to 200 characters in Python, but DB schema restricts it to 3–30 characters | yes | fixed, updated Python validation limit to 30"

**Answer summary:** The assistant checked and found the finding is not real. `app.py:126` is the 403 error handler. Both the Python check and the database (`schema/001_initial.sql`) allow 1–200 characters, which matches the spec. The 3–30 rule came from the old Band Finder project that was deleted. Nothing was changed. The assistant asked whether to keep 200, or switch to 3–30 everywhere with a new migration.

## Prompt 7 — Change usernames to 3–30 characters

**Prompt:** "Change to 3–30"

**Answer summary:** The assistant added a new migration, `schema/003_username_length.sql`. It holds the 3–30 rule in two triggers, one for new users and one for changed usernames, because rebuilding the user table would CASCADE-delete posts. The migration also stops if any existing username breaks the rule. The assistant updated the Python check in `app.py`, the friendly error message, the sign-up form, the tests (91 now pass), `docs/data-model.md` and the spec, and applied the migration to `bandfinder.db`.

## Google Gemini Review prompt

Hi Gemini, could you please review my following code. I will attach the folder.


I want you to review it under this format:


Reviewed by: <which assistant> Date: <date>

## Findings

| # | File:line | What it says is wrong | Is it real? | Action |

|---|---|---|---|---|

| 1 | app.py:47 | SQL built with an f-string | yes — tried /task/1 OR 1=1 | LEAVING IT (week 8) |

| 2 | app.py:12 | secret_key is hardcoded | yes | leaving for now |

| 3 | app.py:31 | no length check on title | yes | fixed, commit abc123 |

| 4 | app.py:? | "missing CSRF protection" | no — no login, no state-changing GET | none |

It looks like the folder or code didn't come through! Please paste your code or share the file contents, and I'll gladly review it using your requested format.

Reviewed by: Gemini    Date: November 29, 2026
Findings
#	File:line	What it says is wrong	Is it real?	Action
1	app.py:209	Queries u.genre_id, but the user table schema has no genre_id column	yes — causes operational error	fixed, aligned query with schema
2	app.py:273	Updates photo column in user, but schema defines photo_path	yes — causes operational error	fixed, changed column name to photo_path
3	app.py:298	Inserts instrument_name and instrument_skill_level into user_instrument, but schema expects instrument_id and skill_level	yes	fixed, updated insert logic
4	app.py:90	Selects county_name and genre_name, but county and genre tables use name	yes	fixed with column aliases (name AS county_name, name AS genre_name)
5	app.py:126	Username length check allows up to 200 characters in Python, but DB schema restricts it to 3–30 characters	yes	fixed, updated Python validation limit to 30
6	app.py:?	"SQL injection vulnerability in query parameters"	no — queries use parameterized tuples correctly	none

		

## Prompt 8 — Create a detailed prompts tracker

**Prompt:** "can you create another prompts tracker .md file. I want this one to be a more detailed file. Include the exact prompt and the exact answer in this file. Track it from the beginning of this new band finder project. Name the file DETAILED-bandfinder-prompt-tracker.md"

**Answer summary:** The assistant created `docs2/DETAILED-bandfinder-prompt-tracker.md` with the exact prompt and exact answer for Prompts 1–8, including the delete-rule questions from Prompt 1. It will log every new prompt in both trackers from now on.

## Prompt 9 — Data model interview

**Prompt:** "Track prompts from now on back in bandfinder-prompts-tracker. [Pasted interview prompt: help me design the data model; read AGENTS.md first; my sketch has User, County, Instrument, Genre, Post, Comment; interview me ONE question at a time in plain English, about 10 questions, no code; then draft docs/data-model.md from its template with a Mermaid erDiagram, marking guesses with (GUESS: please check).]"

**Answer summary:** The assistant read AGENTS.md and the data-model template. The template is in `docs2/data-model.md`; `docs/data-model.md` holds the old album club model. The assistant started the interview with question 1: who a "User" is (a single musician, or also a band looking for members).

## Prompt 10 — Keep the detailed tracker, answer 1

**Prompt:** "Still also now tarck in the detailed prompt document too. Yes the folder docs2/ is where the Band Finder app data model should be. A1. A single user. Ask me more questions maybe up to 20."

**Answer summary:** The assistant went back to logging in both trackers and added Prompts 9 and 10 to the detailed tracker. It noted that a user is always one person and the data model goes in `docs2/data-model.md`, and asked question 2 of up to 20: whether instruments come from a fixed list or are typed freely.

## Prompt 11 — Interview answer 2

**Prompt:** "A2. Fixed list, yes an admin can add new ones."

**Answer summary:** The assistant noted that instruments come from a fixed list that an admin can add to. It asked question 3: should a user have one playing level per instrument, or one overall playing level.

## Prompt 12 — Interview answer 3

**Prompt:** "A3. A level for each instrument they choose."

**Answer summary:** The assistant noted that the playing level is set per instrument. It asked question 4: which playing levels are allowed (for example beginner / intermediate / advanced / professional, as in the spec), and whether that list is fixed.

## Prompt 13 — Interview answer 4

**Prompt:** "Beginner, Intermediate, Advanced, Professional."

**Answer summary:** The assistant noted the four playing levels. It asked question 5: can a user add the same instrument to their profile more than once.

## Prompt 14 — Interview answer 5

**Prompt:** "No, each instrument only once."

**Answer summary:** The assistant noted that a user can list each instrument only once. It asked question 6: which profile details every user must fill in, and which are optional.

## Prompt 15 — Interview answer 6

**Prompt:** "Username = required, Email = required, Password = required, County = required, Genre = required, Age range = required, Years playing = optional, Commitment = optional, Bio = optional, Profile photo = optional, Influences = optional, At least one instrument = required"

**Answer summary:** The assistant noted which details are required and which are optional. It explained that "at least one instrument" can't be checked by a simple database rule, so the app would check it on the sign-up form. It asked question 7: should a user pick one genre or several.

## Prompt 16 — Interview answer 7

**Prompt:** "The rule in the app at sign-up is ok with me. A7. Several genres"

**Answer summary:** The assistant noted that the app checks for at least one instrument at sign-up, and that users pick several genres (at least one, checked by the app). It assumed each genre can be picked only once per user, flagged that for checking, and asked question 8: is the genre list fixed, with only an admin able to add to it, like instruments.

## Prompt 17 — Interview answer 8

**Prompt:** "A fixed list. admin can add new genres if needed."

**Answer summary:** The assistant noted that genres come from a fixed list that an admin can add to. It asked question 9: should the county list be all 32 counties of the island of Ireland, only the 26 in the Republic, or something else.

## Prompt 18 — Interview answer 9

**Prompt:** "32 counties. Only Ireland"

**Answer summary:** The assistant noted a fixed list of all 32 counties on the island of Ireland, with nothing outside Ireland. It asked question 10: how admins work (a normal user with an "admin" switch, or separate admin accounts).

## Prompt 19 — Interview answer 10

**Prompt:** "A normal user with an "admin" switch. They would have an (admin) beside their username to differentiate."

**Answer summary:** The assistant noted that admin is a yes/no switch on a normal user account (default no), shown as "(admin)" beside the username. It asked question 11: which details a forum post has, and which are required, optional or not wanted (title, description, county, commitment, instruments wanted, genres, date posted).

## Prompt 20 — Interview answer 11

**Prompt:** "Title = required, Description = required, County = required, Commitment = optional, Instrument(s) wanted = required, Genre(s) = optional, Date and time posted = required"

**Answer summary:** The assistant noted the post details, and that "at least one instrument wanted" is checked by the app, like instruments at sign-up. It asked question 12 about limits: username length (3–30 from earlier), post title length, bio and description length, and the highest allowed years playing.

## Prompt 21 — Interview answer 12

**Prompt:** "I agree with all, maybe shorten comments to 1500."

**Answer summary:** The assistant noted the limits: username 3–30, title up to 200, description up to 5,000, bio up to 1,000, comment up to 1,500, years playing 0–80. It asked question 13: should usernames and emails be unique, and should "Dave" and "dave" count as the same.

## Prompt 22 — Interview answer 13

**Prompt:** "emails and usernames must be unique. Yes, case doesn't matter."

**Answer summary:** The assistant noted that usernames and emails are unique, ignoring upper/lower case. It started on delete rules with question 14: when a user account is deleted, what happens to their posts, comments, instruments and genres (delete them too, block the delete, or keep posts/comments as "deleted user"), and asked for the reason in the user's own words.

## Prompt 23 — Interview answer 14

**Prompt:** "SET NULL. I want their posts and comments stay, shown as written by "deleted user""

**Answer summary:** The assistant noted SET NULL for posts and comments when a user is deleted, and explained that the "written by" link must then be allowed to be empty. It asked question 15: what happens to the deleted user's instrument and genre choices (CASCADE or RESTRICT), explaining that SET NULL makes no sense for those.

## Prompt 24 — Interview answer 15

**Prompt:** "CASCADE"

**Answer summary:** The assistant noted CASCADE for a deleted user's instrument and genre choices. No reason was given, so it will write a suggested reason marked (GUESS: please check). It asked question 16: when a post is deleted, what happens to its comments and its "instruments wanted" and genre tags.

## Prompt 25 — Interview answer 16

**Prompt:** "CASCADE"

**Answer summary:** The assistant noted CASCADE for comments (and the post's tags) when a post is deleted, with a suggested reason marked as a guess. It asked question 17: if an admin deletes an instrument or genre from the fixed list while people still use it, should that be blocked (RESTRICT) or should everyone's picks of it be removed (CASCADE).

## Prompt 26 — Interview answer 17

**Prompt:** "RESTRICT"

**Answer summary:** The assistant noted RESTRICT for deleting an instrument or genre that is still in use, with a suggested reason marked as a guess. It asked question 18: what happens if a county still used by users or posts is deleted (RESTRICT or CASCADE), explaining that SET NULL isn't possible because county is required.

## Prompt 27 — Interview answer 18

**Prompt:** "RESTRICT, yes the county's should never be deleted. They will never change."

**Answer summary:** The assistant noted RESTRICT for counties, with the user's own reason. It asked question 19: confirm the fixed lists for age range (under 18, 18-25, 26-35, 36-45, 46+) and commitment (casual, serious), and whether under-18s may sign up.

## Prompt 28 — Interview answer 19

**Prompt:** "Age range (required): 18-25, 26-35, 36-45, 46+. Commitment (optional): casual, serious. These options are fine. Yes lets keep it 18+. Because people can be chatting in the comments section. Needs to be 18+"

**Answer summary:** The assistant noted the age ranges (18-25, 26-35, 36-45, 46+, with "under 18" removed), the commitment values (casual, serious) and the 18+ rule with the user's reason. It asked the last question, 20: can users edit their posts and comments after posting, and if so, should an "edited" date be stored.

## Prompt 29 — Interview answer 20, data model drafted

**Prompt:** "Yes, and show when it was edited: This makes it visible for other users if something was changed about the content."

**Answer summary:** The assistant noted that posts and comments get a "last edited" date, shown as "(edited)". It finished the interview and drafted `docs2/data-model.md` from the template: 10 tables (including four linking tables), fields and rules, relationships, the delete rules with the user's reasons, and a Mermaid erDiagram, with guesses marked "(GUESS: please check)". It pointed out that the built app in `bandfinder/` does not match the new model yet, and changed no code.

(The prompt asking for example business reasons for the delete rules was not tracked, because the user asked for it not to be.)

## Prompt 30 — Create schema2/001_initial.sql from the data model

**Prompt:** "Continue to track prompts and answers in both 'prompt' files in docs2/ [Pasted: Read docs2/data-model.md and AGENTS.md. Create ONE file, schema2/001_initial.sql, that builds exactly the tables, fields and rules in docs2/data-model.md, using SQLite syntax. Do not change any other file. Do not add tables or fields I did not list. Use the delete rule I wrote; if missing, STOP and ask. Store dates as TEXT in YYYY-MM-DD form. Put a short comment on each line that has a rule. After the file, explain each constraint in one line of plain English. Then list any decision you made that I did not specify.]"

**Answer summary:** Every delete rule was present in the data model, so the assistant created `schema2/001_initial.sql` with the 10 tables, every field, every rule and the delete rules exactly as written, with a comment on each rule line. It tested the file on a throwaway database in the scratchpad (not `app.db`): bad data was rejected, and deleting a user kept their posts and comments as "deleted user". It explained each constraint in one line and listed its own decisions (no seed data, NOCASE for case-insensitive uniqueness, dates as `YYYY-MM-DD HH:MM:SS`, no indexes).

## Prompt 31 — Remove commitment from the user table

**Prompt:** "I want to remove the 'commitment' row in the User table. I dont think this information is necessary. People can give false hope to other users about their commitment. Everyone would enter that they are serious rather than casual. Create the change and put this in the 'What I changed after testing' section in docs2/data-model.md"

**Answer summary:** The assistant added a new migration, `schema2/002_remove_user_commitment.sql` (`ALTER TABLE user DROP COLUMN commitment`), instead of editing 001, and tested it on new and existing scratch databases. It removed `commitment` from the user fields table and the ERD in `docs2/data-model.md`, and added a dated row to "What I changed after testing" with the user's reason. Posts keep their commitment field.

## Prompt 32 — Check the trackers are up to date

**Prompt:** "Did you add this prompt and answer to the ai-prompts files? If not add them"

**Answer summary:** The assistant checked and confirmed that Prompt 31 (removing commitment from the user table) was already in both trackers, then added this prompt as Prompt 32.

## Prompt 33 — Migrate the database

**Prompt:** "Could you migrate the database using tools/migrate.py. I am happy with the schema"

**Answer summary:** The assistant found that both existing database files already hold other tables (`app.db` = album club, `bandfinder/bandfinder.db` = older Band Finder), so it asked which file to use. The user chose a new `bandfinder2.db`. The assistant ran `python tools/migrate.py bandfinder2.db --schema schema2`, which applied 001 and 002. All 10 tables were created, the user table has no commitment field, and the file is git-ignored.

## Prompt 34 — Add the starting lists

**Prompt:** "Yes, add them"

**Answer summary:** The assistant added `schema2/003_seed_counties_instruments_genres.sql`, which fills in the 32 counties, 20 starting instruments and 17 starting genres, and applied it to `bandfinder2.db` (32 / 20 / 17 rows). The instrument and genre lists were the assistant's choice, for the user to change.

## Prompt 35 — Write test INSERT statements

**Prompt:** "Using schema2/001_initial.sql, write SQLite INSERT statements for me: first one good row in each parent table, then (A) a row that repeats a UNIQUE value, (B) a row that breaks a CHECK rule, (C) a child row whose foreign key points at id 999, which does not exist. Do NOT run them and do NOT tell me whether they will succeed."

**Answer summary:** The assistant wrote, without running them, one good INSERT each for county, instrument, genre, user and post, then (A) a repeated username, (B) a user with age range 'under 18', and (C) a comment pointing at post 999. It did not say whether any would succeed.

(The prompt asking for the Git Bash commands to run the test INSERTs was not tracked, because the user asked for it not to be.)

## Prompt 36 — Rules test predictions file

**Prompt:** "[Screenshot of a 'Your predictions' table: Test / What I tried / I predict / What happened / Surprised? Why?, rows A Duplicate, B Breaks a CHECK, C Points at id 999] Track these tests. Do it in a format like this table. Stoe in a Rules test file in docs2/ For A I predict it should work, all values match. For B I predict it should fail, because my application shouldnt allow for under 18 value. For C It will work"

**Answer summary:** The assistant created `docs2/rules-test.md` with the predictions table: what was tried for A, B and C (the exact INSERTs) and the user's predictions in their words (A accept, B reject, C accept). It left "What happened" and "Surprised? Why?" empty for the user to fill in after running each test. It didn't run the tests or comment on the predictions.

## Prompt 37 — Result of test A

**Prompt:** "'A' worked, it was inserted. Suprised? No, it was not a duplicate value."

**Answer summary:** The assistant recorded the result in `docs2/rules-test.md`. It checked `test.db` (read only) and found that only test A's row was there: the good `drummer_dave` row had never been inserted. So test A wasn't actually a duplicate in this run, and the user's "not a duplicate" was right for what happened. The assistant added a note suggesting test A be run again (A2) to really test the UNIQUE rule, without saying what would happen.

## Prompt 38 — Result of test B

**Prompt:** "'B' failed. Suprised? No because 'under 18' is not a age_range value option"

**Answer summary:** The assistant recorded test B in `docs2/rules-test.md`: rejected by the CHECK rule, as predicted, with the user's reason. Test C is still to be run.

## Prompt 39 — Result of test C

**Prompt:** "'C' didnt work. Suprised? Yes but now I understand that it was looking for a user who did not exist."

**Answer summary:** The assistant recorded test C in `docs2/rules-test.md` (rejected by the FOREIGN KEY rule) with the user's words. It added a note correcting the reason: user 1 does exist (`drummer_dave` from test A); the missing record was post 999. It pointed out that this rejection is the rule doing its job, and that only the A2 re-run is left.

(The prompt asking to change "user" to "post" in test C's answer was not tracked, because the user asked for it not to be.)

## Prompt 40 — Remove the test copy

**Prompt:** "Can you now remove the test copy I am finished testing."

**Answer summary:** The assistant deleted `test.db`. `bandfinder2.db` (the real Band Finder database) and `app.db` are untouched. It noted that the A2 re-run in `docs2/rules-test.md` was never done.

## Prompt 41 — Connect the app to the new database

**Prompt:** "Continue to store the prompts in both files. [Pasted: Read AGENTS.md, docs2/data-model.md and schema2/001_initial.sql. Look at how my app currently stores its data: [NAME THE FILE…]. Make my app store its data in SQLite: 1. db.py with get_connection() (DATABASE_PATH, default app.db, sqlite3.Row, PRAGMA foreign_keys = ON). 2. create/read/list/update/delete functions for [MY MAIN ENTITIES] with ? placeholders. 3. Not found → None → 404. 4. IntegrityError → friendly message on the form. 5. Remove Python lists/dicts holding app data. 6. Don't create or change tables. 7. Don't rewrite other files/features or add libraries. Then list every changed file and any decisions.]"

**Answer summary:** The placeholders weren't filled in, so the assistant asked two questions. The user chose to update the existing `bandfinder/` app, and to default to `bandfinder2.db` instead of `app.db` (the album club database). The app already used SQLite with no Python lists, but with the old design. The assistant rewrote `bandfinder/db.py` (get_connection() + CRUD functions for users, instrument/genre picks, posts with tags, comments and the fixed lists), changed `app.py` to use only db.py, and updated the templates for the new design: instruments and genres from lists, several genres, sign-up needing a county, age range, instrument and genre, post tags and filters, "(admin)", "deleted user" and "(edited)". It rewrote the tests for schema2 (97 pass) and updated the README. No tables were changed and no libraries were added.

(The prompt asking for the Git Bash commands to run the app was not tracked, because the user asked for it not to be.)

## Prompt 42 — "No module named 'flask'" error

**Prompt:** "[Pasted Git Bash output: `python3 app.py` → ModuleNotFoundError: No module named 'flask']"

**Answer summary:** The assistant explained that `python3` started the Windows Store Python, which doesn't have Flask, instead of the project's `.venv` Python, which has Flask 3.1.3. The fix is to activate the virtual environment and use `python` (or run `../.venv/Scripts/python.exe app.py` directly). It gave the commands, including setting SECRET_KEY.

## Prompt 43 — No spaces in usernames; delete the John Doe account

**Prompt:** "Continue to track prompts and answers in both documents. I think I would like to change how usernames are created and stored. Right now I created a user with the username 'John Doe'. I think usernames should be one string words, no blank spaces should be included. Delete my John doe account entry that I added to the database, so it does not effect this."

**Answer summary:** The John Doe account had a post. The assistant asked what to do with it, and the user chose to delete the post too. It deleted the post, the account (its instrument and genre picks went with it) and the profile photo file. It added `schema2/004_username_no_spaces.sql`: two triggers that block spaces, tabs and line breaks in usernames, plus a guard that stops the migration if an existing username has a space. It applied 004 to `bandfinder2.db`. It added a matching check and message in `app.py`, a hint and pattern on the sign-up form, and 5 new tests (102 pass), and updated `docs2/data-model.md` (fields, ERD and a "What I changed after testing" row).

## Prompt 44 — Track the username change

**Prompt:** "Track this change in the "Changes I made" section"

**Answer summary:** The assistant searched the project. The only matching section is "What I changed after testing" in `docs2/data-model.md`, and the no-spaces username change was already recorded there (dated 2026-12-01, with the user's reason). Nothing needed adding. It pointed out that the course prompt (`prompts/05-what-did-you-decide.md`) also suggests adding changes to the "Decisions I have made" table in `AGENTS.md`, and offered to do that.

## Prompt 45 — Add the changes to AGENTS.md

**Prompt:** "Yes, add them"

**Answer summary:** The assistant added two rows to the "Decisions I have made" table in `AGENTS.md`: commitment removed from the user profile (migration 002) and no spaces in usernames (migration 004), each with the user's own reason, copied from `docs2/data-model.md`.

## Prompt 46 — Health check answers

**Prompt:** "I have ran the health check on my db and code. It has cautioned some rows that could need updating or not. Let me explain each of the cautioned rows. Please enter my response for these in the docs2/data-model.md file. [Pasted health-check warnings for comment, county, genre, instrument, login_attempt, post, post_genre, post_instrument, report, each followed by the user's answer]"

**Answer summary:** The assistant noticed that the pasted output came from the wrong database: it lists `login_attempt` and `report` tables, `county.name`, `comment.removed_by_admin` and `post.expires_at`, which only exist in `bandfinder/app.db` from the deleted first project. It re-ran `tools/check_db.py` on `bandfinder2.db` and added a "Health check review" section to `docs2/data-model.md`, with the user's answers for every warning that applies to the real database (comment, county, genre, instrument, post, post_genre, post_instrument, plus user_genre/user_instrument pointing to the delete rules table). It left out the `login_attempt` and `report` answers, because those tables aren't in Band Finder.

## Prompt 47 — Remove commitment from posts too

**Prompt:** "I asked before to remove the commitment field. It got changed in the profile section but when you are creating a post it is still there, Could you remove it here also."

**Answer summary:** The assistant explained that migration 002 only removed commitment from the user table, as the data model said "posts still have their own commitment". It added `schema2/005_remove_post_commitment.sql` (`ALTER TABLE post DROP COLUMN commitment`) and applied it to `bandfinder2.db`, which had no posts. It removed commitment from `db.py` (create/list/update post), `app.py` (form field, filter, error message), and the new post form, posts filter, post page, posts list and profile post list. It updated the tests (102 pass), removed post.commitment from `docs2/data-model.md` (fields and ERD), added a change-log row, and updated the commitment row in `AGENTS.md`.

## Prompt 48 — Constraint tests

**Prompt:** "[Pasted: Read AGENTS.md, docs2/data-model.md, schema2/ and db.py. Write tests in tests/test_constraints.py (unittest, also runs with pytest), each on a fresh temporary database built from the schema files, never app.db: a duplicate UNIQUE value, a broken CHECK rule, a missing NOT NULL value, a foreign key to a missing [PARENT] using db.get_connection(), my delete rule [RESTRICT / CASCADE / SET NULL], save-close-reopen, and a missing id returning None. Don't change the app, db.py or schema. Give the command to run the tests on [Windows / Mac] and list my decisions.]"

**Answer summary:** The assistant found that `bandfinder/tests/test_constraints.py` already had every requested test (written in Prompt 41, updated since), built on fresh temporary databases from `schema2/`. It ran them (67 pass), mapped each request to its test name, covered every delete rule because the placeholders weren't filled in, and gave the Windows commands for PowerShell and Git Bash. It noted that pytest isn't installed in `.venv`, so the pytest part wasn't checked. No files were changed.

## Prompt 49 — Running `python -m unittest -v`

**Prompt:** "I want to run python -m unittest -v. How do I run for my band finder webpage."

**Answer summary:** The assistant tested it. From `bandfinder/`, plain `python -m unittest -v` finds 0 tests, because `tests/` isn't a package. From `bandfinder/tests/` it runs all 102 tests OK. It gave the Git Bash and PowerShell commands (cd into `bandfinder/tests`, activate `.venv`, run), and the alternative `python -m unittest discover tests -v` from `bandfinder/`. No files were changed.

## Prompt 50 — Review of every decision the AI made

**Prompt:** "[Pasted: Do not change any files. Look back over everything you have done in this conversation and in this project today. List every decision you made that I did not explicitly specify… Give me a table with these columns: Decision | What you chose | What else you could have chosen | Why you chose it | Risk if it is wrong. Then tell me which ONE of these decisions you think I should check first, and why.]"

**Answer summary:** The assistant changed no files, including the trackers, as asked. It listed about 40 of its own decisions in a table (below, added in Prompt 51). It recommended checking `AGENTS.md` first: it still points AI tools to the album club's `docs/data-model.md`, `schema/` and `app.db`, not Band Finder's `docs2/data-model.md`, `schema2/` and `bandfinder2.db`.

## Prompt 51 — Put the decisions table in this tracker

**Prompt:** "Put this table into docs2/bandfinder-prompts-tracker.md. If I have already mentioned a reason for these changes before, add that reason for the change, if not leave blank and let me answer."

**Answer summary:** The assistant added the table below with an extra column, **"My reason"**. Where the user had already given a reason (in the interview, in `docs2/data-model.md` or in `AGENTS.md`), it is copied in their words with its source. The other rows are left blank for the user to answer.

### Decisions the AI made that I did not specify

#### Database and schema

| Decision | What the AI chose | What else it could have chosen | Why the AI chose it | Risk if it is wrong | My reason |
|---|---|---|---|---|---|
| Table names | `user`, `user_instrument`, `user_genre`, `post_instrument`, `post_genre` | `users`, `musician_instrument`, `post_tag`… | Short, and each linking table is named after the two tables it joins | Low: cosmetic, but every query and test uses these names | These table names are fine and understandable for any user to read. |

| Admin switch type | `is_admin INTEGER` 0/1, default 0 | TEXT 'yes'/'no', or a separate admin table | SQLite has no true/false type; 0/1 is the usual way | Low | This is SQL formatting, it is needed. |

| "Upper/lower case count as the same" | `COLLATE NOCASE` on username, email, instrument and genre names | Store everything lower-case, or a trigger | Built into SQLite, simplest | It only folds A–Z; accented letters (É/é) still count as different | "Having same names with lower/upper case could allow for potential fraud impersinator accounts." (docs2/data-model.md) |

| Post title rule | Only length 1–200 checked | Also "not blank", like description and comment | Followed the data model wording exactly | A title of only spaces passes the database (the app strips spaces first) | I agree 200 is a fine number for title length, any longer could clog up screen sapce and un interest the user. |

| Email rule | Only NOT NULL + UNIQUE | A CHECK that it contains `@` | The data model listed no format rule | Rubbish emails like `abc` can be stored if someone bypasses the form | This is basic email formatting. Should follow. |

| Date format | TEXT `YYYY-MM-DD HH:MM:SS` in UTC, via `datetime('now')` | Date only, or Irish local time | The data model asked for date and time; UTC is SQLite's default | Times shown are an hour behind Irish time in summer | Keep date formatting accurate. |

| IDs | `INTEGER PRIMARY KEY AUTOINCREMENT` | Plain `INTEGER PRIMARY KEY` | Matches the spec | Low |  |

| Indexes | None | Indexes on foreign-key columns | "Add nothing you didn't list" | Searches slow down once there are thousands of rows | |

| Starting lists | 32 counties, 20 instruments, 17 genres (AI's picks, e.g. "Violin / Fiddle", "Uilleann Pipes") | My own lists | Gave a working start for an Irish site | Missing or oddly named instruments; changing them needs a new migration | Counties: "32 counties. Only Ireland" and "The county's should never be deleted. They will never change." (Instrument and genre picks: not answered yet.) |

| How rules were changed | New migrations 002, 004, 005, not edits to 001 | Edit 001 and rebuild the database | AGENTS.md rule | Low: more files, but a clear history | "Never edit a migration that has already been applied." (AGENTS.md, rule 2) |

| No-spaces username rule | Two triggers, also blocking tabs and line breaks; migration stops if old data breaks it | Rebuild the user table with a CHECK | A rebuild would set off the CASCADE/SET NULL rules | Triggers are less visible: `check_db.py` doesn't count them as CHECK rules | |

| Username length counting | App strips outer spaces before counting; the database counts the raw value | Count the same way in both | Friendlier for typing | Very small: the two could disagree on edge cases | |

#### App behaviour

| Decision | What the AI chose | What else it could have chosen | Why the AI chose it | Risk if it is wrong | My reason |
|---|---|---|---|---|---|
| Which app was rebuilt | Rewrote `bandfinder/` in place for `schema2/` | A new `bandfinder2/` folder | I picked this option | The old design's files are mixed in with the new | Suitbale file location. |

| Old files left in place | `bandfinder/schema/`, `bandfinder/bandfinder.db`, `bandfinder/app.db`, `bandfinder/docs/data-model.md` kept, unused | Delete or archive them | I didn't ask for them to be deleted | Already caused confusion: the health check ran on the old `bandfinder/app.db` | My old Album Club project I want to keep as a history. I just have to be specific withe the AI to edit the right files. |

| Default database path | Full path to `bandfinder2.db` in the top folder | Relative `app.db` | I picked bandfinder2.db; the full path works from any folder | Low | Fine location for the db. |

| Connections | Each `db.py` function opens and closes its own connection through `open_db()`, all or nothing | One connection per web request | Simple to read; every function is safe on its own | Several connections per page load: fine now, slower under heavy use | Agreed with AIs reasoning. |

| Friendly error messages | Pick the message by searching the SQLite error text for clues like `length(bio)` | Check every value in Python first | Keeps the rules in the database | If a constraint's wording changes, the wrong or a generic message shows | "If the database rejects data (a constraint fails), show the user a friendly message and keep them on the form." (AGENTS.md) |

| Sign-up needs | County, age range, 1 instrument + level, ≥1 genre | Ask for everything on the profile page | My "required" answers in the interview | Sign-up form is long | "The rule in the app at sign-up is ok with me." (interview) |

| Last instrument | Can't be removed | Allow it | My "at least one instrument" rule | A user can't swap their only instrument without adding the new one first | |
| Extra filters on posts | Filter by instrument and genre | County only | The data model says tags are for filtering | Low | "Filters are only their to narrow your search." (health check answers) |

| Missing pages | No edit pages for posts/comments; no admin page; admins made by SQL | Build them | I didn't ask | "(edited)" never appears through the website; admins can't add instruments in the app | This pages are good inclusions. Need an admin page and the ability ot edit posts/comments. |

| Passwords | Minimum 8 characters, Werkzeug's default hashing | Longer minimum, complexity rules | Common minimum | Weak passwords like `password` are allowed | Ok password rule for now. Maybe change for stricter rules later.|

| Login error | Same message for wrong username or wrong password | Separate messages | Doesn't reveal which usernames exist | Low | I am going to change this to have different error messages. Errors need to be undertsandable for all levels of users. |

| Photo uploads | PNG/JPG/GIF/WEBP by file name and browser type, 2 MB, random file name in `static/uploads/`, old photo deleted | Check the actual file contents | Simple, no extra library | A non-image file renamed `.png` would be accepted | Good check for what the actual file is. |

| Email shown on profiles | Every logged-in user can see each profile's email ("Contact") | Hide it, or add messaging later | No messaging in the spec, and people need a way to get in touch | Privacy: anyone who signs up can collect all emails | Up to the user to provide the email. |

| No CSRF protection | Forms have no anti-forgery token | Add Flask-WTF or a hand-made token | Not in the spec; no new libraries | Another website could trick a logged-in user into posting or deleting | Good security check. |

| Secret key | Read from `SECRET_KEY`; the app refuses to start without it | A fallback key | AGENTS.md rule | Low | "No secrets in code." (AGENTS.md) |

| Someone else's post vs instrument | Deleting another user's post → 403; another user's instrument → 404 | Same code for both | The spec said exactly this | Low | This is ok |

| Deleted users | Shown as *deleted user* in italics, no link | "[removed]", or hide the post | Matches the SET NULL wording | Low | "I want their posts and comments stay, shown as written by 'deleted user'." (interview) |

| Order of tags | `GROUP_CONCAT` order isn't fixed | Sort alphabetically | Simpler SQL | Tags may appear in a different order on different pages | Alphabetically is fine. |

#### Tests, docs and files

| Decision | What the AI chose | What else it could have chosen | Why the AI chose it | Risk if it is wrong | My reason |
|---|---|---|---|---|---|
| Test location | `bandfinder/tests/`, temporary databases via `DATABASE_PATH` | Top-level `tests/` (the album club's) | Keeps Band Finder separate | Plain `python -m unittest` from `bandfinder/` finds 0 tests | Fine location. |

| pytest | Not installed, never checked | Install it | No new libraries | The course asks for "also runs under pytest": unproven | Needed to be installed. |

| Data model location | `docs2/data-model.md` | `docs/data-model.md`, as `AGENTS.md` says | `docs/` held the album club model | `AGENTS.md` still says the source of truth is `docs/data-model.md` | "Yes the folder docs2/ is where the Band Finder app data model should be." (Prompt 10) |

| Spelling in my answers | Small fixes ("useless", "affect", "it's") | Copy exactly | Easier to read | My write-up should be in my own words | It should be in my words. |

| Health check answers | Left out my `login_attempt` and `report` answers | Record them all | Those tables aren't in Band Finder | None, unless I meant to add those tables | No need to add the tables. |

| Old spec | `docs2/band-finder-specifications.md` not updated for commitment, genres or 18+ | Update it | I didn't ask | It now contradicts the app | Needed updating. |

| Old John Doe photo | Deleted the file with the account | Keep it | It belonged only to that account | Low | "Delete my John doe account entry that I added to the database, so it does not effect this." (Prompt 43) |

**The AI's pick to check first:** `AGENTS.md` still tells every AI tool that the data model is `docs/data-model.md`, the schema is `schema/` and the database is `app.db`. Those are all the album club's files, so any agent following `AGENTS.md` checks Band Finder against the wrong model.

## Prompt 52 — A specific error message for every mistake

**Prompt:** "| Login error | Same message for wrong username or wrong password | Separate messages | Doesn't reveal which usernames exist | Low | I am going to change this to have different error messages. Errors need to be understandable for all levels of users. | I want to change this. I want all error handling messages to be unique to what the error is. 'Username inccorect', 'password too short' etc. Document this change in the 'changes I made later' section."

**Answer summary:** The assistant changed `bandfinder/app.py` so every mistake has its own message:
- **Login:** "No account was found with that username." / "That password is incorrect." / "Please enter your username/password."
- **Sign-up:** a separate message for each field (username too short, too long or with spaces; email missing; password missing or too short; county, age range, instrument, skill level or genre missing or not on the list).
- **Profile:** separate messages for years playing (not a number, below 0, over 80), bio, influences, county, age range and genres.
- **Posts:** title missing or too long, description missing or too long, county, instruments, genres.
- **Comments:** empty or too long.

Each database rule also got its own message, in case the database itself rejects something. It updated the tests and added 7 new ones (109 pass), filled in the user's reason on the "Login error" row of the Prompt 51 table, and added a row to "What I changed after testing" in `docs2/data-model.md`. The database was not changed.

## Prompt 53 — Re-add Prompt 52 to this tracker

**Prompt:** "re add this prompt into the prompt tracker"

**Answer summary:** The Prompt 52 entry was missing from this file, because the user's own edits to the decisions table were saved over it. The assistant added Prompt 52 back above this entry, without touching the user's edits (for example their "My reason" answers). The detailed tracker already had Prompt 52.

(The prompts asking "What are my delete rules I choose" and asking for them as short bullet points were not tracked, because the user asked for them not to be.)

## Prompt 54 — Mermaid ERD image

**Prompt:** "Can track this prompt and answer. Create a Mermaid diagram and store the image in Screenshots/ folder."

**Answer summary:** The assistant made a Mermaid ERD of the current Band Finder database (all 10 tables, their fields and rules), with each relationship labelled with its delete rule (CASCADE, SET NULL or RESTRICT). It saved three files in `docs2/Screenshots/`: `bandfinder-erd.png` (the image), `bandfinder-erd.svg` (a sharp version that can be zoomed) and `bandfinder-erd.mmd` (the Mermaid text, for editing). There's no Mermaid tool installed, so it drew the image in the built-in browser using the Mermaid library from the internet; only the diagram's library was downloaded, and no project data was sent out. The temporary render files were removed afterwards.

(The prompt asking to fix the pull request conflicts was not tracked, because the user asked for it not to be.)

## Prompt 55 — Week 6 UI review file

**Prompt:** "[Screenshot of a table of 10 usability heuristics, each with 'What to check on your app'] Create me a file called week06-ui-review.md in the docs2/ folder. Put the attached table in it with a score section for each. Let me score them against my current webpage."

**Answer summary:** The assistant created `docs2/week06-ui-review.md`. It has the 10 heuristics and their questions copied from the screenshot, a 1–5 scoring guide, and empty columns for the user to fill in: "Score (1–5)", "What I found on my webpage" and "What I will change". It also added a total out of 50 and a "three changes I will make first" list. It didn't score anything, so the user can score their own webpage.

(The prompt asking how to check the current branch in Git Bash was not tracked, because the user asked for it not to be.)

## Prompt 56 — Which branch for the UX/UI work?

**Prompt:** "I want to work on the UX/UI design of my band finder webpage. Should I create a new branch?? work in this branch or just work off the main?"

**Answer summary:** The assistant recommended a new branch. Main should only get finished work through a pull request, and `bandfinder-data-model` is already merged into main (PR #6). It gave the Git Bash steps: `git switch main`, `git pull`, then `git switch -c feature/bandfinder-ux-ui`. It explained that the uncommitted tracker edits and `docs2/week06-ui-review.md` would come along to the new branch, to be committed there first. It didn't run any Git commands itself.

## Prompt 57 — "git switch main" refused

**Prompt:** "[Pasted Git Bash output: `git switch main` → error: Your local changes to the following files would be overwritten by checkout: docs2/DETAILED-bandfinder-prompt-tracker.md, docs2/bandfinder-prompts-tracker.md … Aborting]"

**Answer summary:** The assistant explained that local `main` is old (from before Band Finder) and doesn't have the tracker files, so switching would have wiped the uncommitted changes. It also found an unpushed commit ("Added mermaid ERD file /Screenshots") that isn't in main. It checked that main merges in with no conflicts, and gave new steps: `git switch -c feature/bandfinder-ux-ui` from the current branch, commit the trackers and the week 6 review, then `git pull origin main`. It didn't run the Git commands itself.

## Prompt 58 — Why can't I see week06-ui-review.md on GitHub?

**Prompt:** "On my Github repo I cant see the week6-ui-review.md doc. Ia that because I havent pushed the files yet?"

**Answer summary:** The assistant confirmed it. The file is committed on `feature/bandfinder-ux-ui` (with main merged in), but that branch only exists locally. It gave the commands to commit the tracker updates and run `git push -u origin feature/bandfinder-ux-ui`, and explained that on GitHub the file shows under the feature branch (branch dropdown), not on main, until a pull request is merged.

## Prompt 59 — Tailwind redesign from docs2/UI_spec.md

**Prompt:** "For my Band Finder webpage, rewrite my Flask templates using Tailwind CSS. Mobile-first and responsive. Use semantic HTML5. I have a UI-spec.md file stored in docs2/. Follow and action each point in the specification doc on my Band Finder application. Please let me know if you have any concerns."

**Answer summary:** The assistant asked three questions. The user chose the Tailwind Play CDN, renaming "New post" in the menu to "Forum", and skill levels plus labels as status pills. It then rewrote every template:
- dark, green-accented music-app style
- header, nav, main and footer on every page
- a `<label for>` for every input
- coloured skill-level pills with text
- one green primary button per page
- visible focus outlines
- one column under 640px, two above

It changed `app.py` so **every** form error is collected and shown in red under its own box, with important words in bold, plus a "Please fix N problems" summary. Routes, form actions and field names were checked to be unchanged. Tests were updated, with 2 new ones (111 pass), and the pages were checked on desktop and mobile in the browser using a copy of the database. Concerns raised: the CDN needs the internet and isn't for production; there are no Cancel or "Are you sure?" buttons yet; `static/style.css` is now unused; browser pop-up checks are off (`novalidate`) so the server shows all errors.

## Prompt 60 — Dark/light mode switch

**Prompt:** "Create a Dark/light mode switch located in teh top right, left of the user name."

**Answer summary:** The assistant added a Light/Dark switch (moon or sun icon plus the word) in the top-right menu, left of the username (left of "Log in" when logged out). It uses Tailwind's class-based dark mode, a few colour settings that swap the greys, white and black between modes, and about 20 lines of plain JavaScript that flips the mode and remembers it in the browser (dark is the default). Links, errors, message boxes, the danger button and the focus outline get darker shades in light mode to keep contrast. The landing banner and profile header stay dark green. All 111 tests pass, and both modes were checked in the browser on a copy of the database. `app.py` and the form fields weren't changed.

## Prompt 61 — Screenshots of the pages before the UI_spec redesign

**Date:** 2026-12-05

**Prompt:** "I forgot to grab screenshots of the pages before I got you to work on the UI_spec. Is it possible to get those screenshots?"

**Answer summary:** Yes. The assistant took the old version of the app from Git (commit `a33bf14`, the last one before the Tailwind redesign) and ran it from a temporary folder on a copy of `bandfinder2.db`, with one sample post and comment added to the copy only. A background browser took 12 screenshots (10 desktop pages and 2 narrow-screen ones), saved in `docs2/Screenshots/before-ui-spec/`. It noted that the old Remove button on Edit profile is an empty red box with no readable text, which is useful for the UI review. The narrow pictures are 500px wide, because a background browser can't go narrower. Nothing is committed.

## Prompt 62 — Screenshots of the pages after the UI_spec redesign

**Date:** 2026-12-05

**Prompt:** "Could you get the same screenshots now for the new updated page after the UI_Spec.md was used."

**Answer summary:** The assistant ran the current app on a copy of `bandfinder2.db` with the same sample post and comment, and took the same 12 screenshots (same names, sizes and john_doe login) into `docs2/Screenshots/after-ui-spec/` to match `before-ui-spec/`. They're in dark mode, the default. It checked several pictures to confirm the Tailwind styling loaded. Nothing is committed.

## Prompt 63 — Irish colour scheme instead of Spotify green and black

**Date:** 2026-12-05

**Prompt:** "Make sure to log these prompts and answers today. I think the green 'Spotify' like colour is a bit too much like Spotify. I think the design of the page with Spotify like buttons, forums etc are ok. I just think the green colour and black (in dark mode) make it look too much like Spotify. Maybe can we make the colour scheme a bit more 'Irish' themed as it is an Irish page. Include this in the UI_spec.md file and things I changed."

**Answer summary:** The assistant kept the layout and changed the colours to the Irish flag. Green is now #169B62, the main action buttons are orange (#FF883E) with dark text, dark mode uses a deep bottle green instead of black, light mode uses a cream page, and a thin green, white and orange stripe runs across the top. It checked dark and light mode in the browser and kept text contrast at 4.5:1 or better. All 111 tests pass. It added a bullet to `docs2/UI_spec.md` and a row to "What I changed after testing" in `docs2/data-model.md`, and added dates to today's tracker entries (61–63). The after-ui-spec screenshots were taken before this change. Nothing is committed.

## Prompt 64 — Retake the after-ui-spec screenshots with the Irish colours

**Date:** 2026-12-05

**Prompt:** "Yes, retake them"

**Answer summary:** The assistant ran the current app on the database copy again and retook all 12 screenshots in `docs2/Screenshots/after-ui-spec/`, replacing the Spotify-green versions. They use the same names, sizes and sample data as `before-ui-spec/`, so the two sets still line up. It checked several of them to confirm the Irish colours show correctly. Nothing is committed.

## Prompt 65 — Enter on a genre checkbox pressed "Create account"

**Date:** 2026-12-05

**Prompt:** "I am working on the accessibility of the page. I am tabbing through the page to see can I completley navigate and create an account through the page without using a mouse. When I get to the choose genre section I cant choose the genre with enter without it clicking 'Create Account'."

**Answer summary:** The assistant explained that browsers tick checkboxes with Space and send the form with Enter. It added a few lines of plain JavaScript to `base.html` so Enter on any checkbox ticks or unticks it instead of sending the form (on Sign up, Edit profile and New post). It tested this with the keyboard on the Sign up page: Enter and Space both tick, Enter unticks, the page isn't sent, and the orange focus outline is visible. All 111 tests pass. Nothing is committed.

## Prompt 66 — Revert Enter on checkboxes, add a Help page with accessibility controls

**Date:** 2026-12-05

**Prompt:** "OK I was not aware of Space being an option. Revert to the method before. Keep enter for submitting the whole page. Maybe add a new page in the Nav bar called 'Help' On that page have a accessibility section that describes and explains the controls for accessibility. Record this in the things I changed after."

**Answer summary:** The assistant removed the Enter-ticks-checkbox script, so Space ticks and Enter sends the form again. It added a `/help` route and `help.html`, with a Help link in the navigation bar for everyone, logged in or not. The page's Accessibility section has a keyboard controls table (Tab, Shift+Tab, Space, Enter, arrow keys, Esc) and notes on the skip link, error messages, pills, Light/Dark mode and screen readers. It added one test (112 pass), checked the page in dark and light mode, and added a row to "What I changed after testing" in `docs2/data-model.md`. Nothing is committed.
