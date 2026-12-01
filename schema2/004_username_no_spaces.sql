-- Band Finder: usernames must be one word, with no spaces (for example
-- "john_doe", not "John Doe"). Tabs and line breaks are blocked too.
--
-- SQLite cannot add a CHECK rule to an existing table. Rebuilding the user
-- table is not safe: with foreign keys on, dropping it would run the delete
-- rules on every post, comment and pick. So two triggers hold the rule instead.

-- If any existing username already has a space, this sets it to NULL, which the
-- NOT NULL rule rejects. The whole migration then stops and nothing is changed.
UPDATE user SET username = NULL
 WHERE instr(username, ' ') > 0 OR instr(username, char(9)) > 0
    OR instr(username, char(10)) > 0 OR instr(username, char(13)) > 0;

CREATE TRIGGER user_username_no_spaces_insert
BEFORE INSERT ON user
WHEN instr(NEW.username, ' ') > 0 OR instr(NEW.username, char(9)) > 0
  OR instr(NEW.username, char(10)) > 0 OR instr(NEW.username, char(13)) > 0
BEGIN
    SELECT RAISE(ABORT, 'username must not contain spaces');
END;

CREATE TRIGGER user_username_no_spaces_update
BEFORE UPDATE OF username ON user
WHEN instr(NEW.username, ' ') > 0 OR instr(NEW.username, char(9)) > 0
  OR instr(NEW.username, char(10)) > 0 OR instr(NEW.username, char(13)) > 0
BEGIN
    SELECT RAISE(ABORT, 'username must not contain spaces');
END;
