-- Band Finder: remove "commitment" from the user table.
-- Reason (see docs2/data-model.md, "What I changed after testing"): everyone would
-- say they are serious, which gives other users false hope. Posts keep their
-- commitment field; only the user profile loses it.

ALTER TABLE user DROP COLUMN commitment;
