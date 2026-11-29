# Week 3 — AI Code Review
 
Reviewed by: Google Gemini    Date: 29/11/2026
 
## Findings
 
| # | File:line | What it says is wrong | Is it real? | Action |
|---|---|---|---|---|
1	app.py:209	Queries u.genre_id, but the user table schema has no genre_id column	yes — causes operational error	fixed, aligned query with schema
2	app.py:273	Updates photo column in user, but schema defines photo_path	yes — causes operational error	fixed, changed column name to photo_path
3	app.py:298	Inserts instrument_name and instrument_skill_level into user_instrument, but schema expects instrument_id and skill_level	yes	fixed, updated insert logic
4	app.py:90	Selects county_name and genre_name, but county and genre tables use name	yes	fixed with column aliases (name AS county_name, name AS genre_name)
5	app.py:126	Username length check allows up to 200 characters in Python, but DB schema restricts it to 3–30 characters	yes	fixed, updated Python validation limit to 30
6	app.py:?	"SQL injection vulnerability in query parameters"	no — queries use parameterized tuples correctly

## What I fixed, and why
5. Updating to align with the DB schema. 3-30 characters is a more accurate number of restricted characters. 
 
## What I am knowingly leaving, and why
2. This error is a false hallucination.
- I dont full understand the erros 1, 3, 4 and 6.
 
## What the reviewer got wrong
2. I tested by creating a new account and uploading a PNG file as a profile photo. It updated correctly, saving the photo on the profile. No error was found. 
