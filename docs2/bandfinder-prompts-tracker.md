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
