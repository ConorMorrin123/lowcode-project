-- Band Finder: remove "commitment" from the post table too.
-- Migration 002 removed it from the user profile; posts were still asking for it.
-- Reason (see docs2/data-model.md, "What I changed after testing"): the same as
-- for the profile, everyone would say they are serious, which gives false hope.

ALTER TABLE post DROP COLUMN commitment;
