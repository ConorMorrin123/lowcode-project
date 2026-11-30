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
