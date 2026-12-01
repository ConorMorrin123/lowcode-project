# Band Finder — Rules test

Testing the database rules in `schema2/001_initial.sql` with bad data.
Run on a test copy of the database (`test.db`), with foreign-key checking on (`--fk`).

Good rows added first (one in each parent table): county `Galway`, instrument `Drums`, genre `Indie`, user `drummer_dave`, and a post by that user.

## Your predictions

Fill this in before you press Enter on each one.

| Test | What I tried | I predict | What happened | Surprised? Why? |
|---|---|---|---|---|
| **A** Duplicate | A second user with the same username `drummer_dave` (different email): `INSERT INTO user (username, email, password_hash, county_id, age_range) VALUES ('drummer_dave', 'another@example.com', 'scrambled-hash', 1, '26-35')` | **accept**: it should work, all values match | Accepted: it was inserted. | No, it was not a duplicate value. |
| **B** Breaks a CHECK | A user with the age range `under 18`: `INSERT INTO user (username, email, password_hash, county_id, age_range) VALUES ('young_sam', 'sam@example.com', 'scrambled-hash', 1, 'under 18')` | **reject**: it should fail, because my application shouldn't allow an under 18 value | Rejected: it failed (CHECK rule). | No, because 'under 18' is not an age_range value option. |
| **C** Points at id 999 | A comment on post 999, which doesn't exist: `INSERT INTO comment (post_id, user_id, body) VALUES (999, 1, 'Is this still available?')` | **accept**: it will work | Rejected: it didn't work (FOREIGN KEY rule). | Yes, but now I understand that it was looking for a post that did not exist. |

**Note on test A:** `test.db` showed only one user, `drummer_dave` with `another@example.com`, which is the row from test A. The good user row (`drummer_dave` / `dave@example.com`) had not been inserted first. So in this run, test A was the first `drummer_dave` and there was nothing to duplicate. To really test the UNIQUE rule, run test A again now that `drummer_dave` exists, and record the result as test A2.

**Note on test C:** the comment points at two things, the post (`post_id = 999`) and the user (`user_id = 1`). User 1 does exist (`drummer_dave`, added by test A). The link that broke is **post 999**, which doesn't exist. So the FOREIGN KEY rule stopped a comment on a post that isn't there.
