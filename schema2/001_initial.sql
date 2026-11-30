-- Band Finder: every table, field and rule from docs2/data-model.md.
-- Delete rules (ON DELETE) are the ones written in docs2/data-model.md.

CREATE TABLE county (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    county_name TEXT NOT NULL UNIQUE                          -- required; no county listed twice
);

CREATE TABLE instrument (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    instrument_name TEXT NOT NULL UNIQUE COLLATE NOCASE       -- required; no repeats, "Drums" = "drums"
);

CREATE TABLE genre (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name TEXT NOT NULL UNIQUE COLLATE NOCASE            -- required; no repeats, "Rock" = "rock"
);

CREATE TABLE user (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE COLLATE NOCASE         -- required; no repeats, "Dave" = "dave"
                  CHECK (length(username) BETWEEN 3 AND 30),  -- 3 to 30 characters
    email         TEXT NOT NULL UNIQUE COLLATE NOCASE,        -- required; no repeats, case ignored
    password_hash TEXT NOT NULL,                              -- required; scrambled password only
    is_admin      INTEGER NOT NULL DEFAULT 0
                  CHECK (is_admin IN (0, 1)),                 -- required; 0 = no, 1 = yes, starts at 0
    county_id     INTEGER NOT NULL
                  REFERENCES county(id) ON DELETE RESTRICT,   -- required; a county in use can't be deleted
    age_range     TEXT NOT NULL
                  CHECK (age_range IN ('18-25', '26-35', '36-45', '46+')),  -- required; 18+ only
    years_playing INTEGER
                  CHECK (years_playing BETWEEN 0 AND 80),     -- optional; 0 to 80
    commitment    TEXT
                  CHECK (commitment IN ('casual', 'serious')), -- optional; casual or serious
    bio           TEXT
                  CHECK (length(bio) <= 1000),                -- optional; up to 1,000 characters
    photo         TEXT,
    influences    TEXT
                  CHECK (length(influences) BETWEEN 1 AND 500) -- optional; 1 to 500 characters
);

CREATE TABLE user_instrument (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id       INTEGER NOT NULL
                  REFERENCES user(id) ON DELETE CASCADE,       -- required; deleted with the user
    instrument_id INTEGER NOT NULL
                  REFERENCES instrument(id) ON DELETE RESTRICT, -- required; an instrument in use can't be deleted
    skill_level   TEXT NOT NULL
                  CHECK (skill_level IN ('beginner', 'intermediate', 'advanced', 'professional')), -- required; one of 4 levels
    UNIQUE (user_id, instrument_id)                           -- each instrument once per user
);

CREATE TABLE user_genre (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id  INTEGER NOT NULL
             REFERENCES user(id) ON DELETE CASCADE,           -- required; deleted with the user
    genre_id INTEGER NOT NULL
             REFERENCES genre(id) ON DELETE RESTRICT,         -- required; a genre in use can't be deleted
    UNIQUE (user_id, genre_id)                                -- each genre once per user
);

CREATE TABLE post (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER
                REFERENCES user(id) ON DELETE SET NULL,       -- becomes empty ("deleted user") if the user is deleted
    title       TEXT NOT NULL
                CHECK (length(title) BETWEEN 1 AND 200),      -- required; 1 to 200 characters
    description TEXT NOT NULL
                CHECK (length(trim(description)) > 0 AND length(description) <= 5000), -- required; not blank, up to 5,000
    county_id   INTEGER NOT NULL
                REFERENCES county(id) ON DELETE RESTRICT,     -- required; a county in use can't be deleted
    commitment  TEXT
                CHECK (commitment IN ('casual', 'serious')),  -- optional; casual or serious
    created_at  TEXT NOT NULL DEFAULT (datetime('now')),      -- required; filled in automatically
    updated_at  TEXT                                          -- empty until the post is edited
);

CREATE TABLE post_instrument (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id       INTEGER NOT NULL
                  REFERENCES post(id) ON DELETE CASCADE,       -- required; deleted with the post
    instrument_id INTEGER NOT NULL
                  REFERENCES instrument(id) ON DELETE RESTRICT, -- required; an instrument in use can't be deleted
    UNIQUE (post_id, instrument_id)                           -- each instrument once per post
);

CREATE TABLE post_genre (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id  INTEGER NOT NULL
             REFERENCES post(id) ON DELETE CASCADE,           -- required; deleted with the post
    genre_id INTEGER NOT NULL
             REFERENCES genre(id) ON DELETE RESTRICT,         -- required; a genre in use can't be deleted
    UNIQUE (post_id, genre_id)                                -- each genre once per post
);

CREATE TABLE comment (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id    INTEGER NOT NULL
               REFERENCES post(id) ON DELETE CASCADE,         -- required; deleted with the post
    user_id    INTEGER
               REFERENCES user(id) ON DELETE SET NULL,        -- becomes empty ("deleted user") if the user is deleted
    body       TEXT NOT NULL
               CHECK (length(trim(body)) > 0 AND length(body) <= 1500), -- required; not blank, up to 1,500
    created_at TEXT NOT NULL DEFAULT (datetime('now')),       -- required; filled in automatically
    updated_at TEXT                                           -- empty until the comment is edited
);
