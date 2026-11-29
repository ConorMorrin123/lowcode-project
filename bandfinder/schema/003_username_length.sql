-- Band Finder: usernames must be 3 to 30 characters long (was 1 to 200).
--
-- SQLite cannot change a CHECK rule on an existing table. Rebuilding the user
-- table is not safe here: with foreign keys on, dropping the old table would
-- CASCADE-delete every post, comment and instrument. So the new rule is held by
-- two triggers instead, one for new users and one for changed usernames.

-- If any existing username breaks the new rule, this sets it to NULL, which the
-- NOT NULL rule rejects. The whole migration then stops and nothing is changed,
-- so bad old data is never silently kept.
UPDATE user SET username = NULL
 WHERE length(username) < 3 OR length(username) > 30;

CREATE TRIGGER user_username_length_insert
BEFORE INSERT ON user
WHEN length(NEW.username) < 3 OR length(NEW.username) > 30
BEGIN
    SELECT RAISE(ABORT, 'username must be 3-30 characters');
END;

CREATE TRIGGER user_username_length_update
BEFORE UPDATE OF username ON user
WHEN length(NEW.username) < 3 OR length(NEW.username) > 30
BEGIN
    SELECT RAISE(ABORT, 'username must be 3-30 characters');
END;
