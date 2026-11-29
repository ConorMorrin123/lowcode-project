-- Band Finder: the first version of every table.
-- ON DELETE choices were made by the project owner (see docs/data-model.md).

CREATE TABLE county (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    county_name TEXT NOT NULL COLLATE NOCASE UNIQUE
                CHECK (length(trim(county_name)) > 0)
);

CREATE TABLE genre (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name TEXT NOT NULL COLLATE NOCASE UNIQUE
               CHECK (length(trim(genre_name)) > 0)
);

CREATE TABLE user (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL COLLATE NOCASE UNIQUE
                  CHECK (length(trim(username)) > 0 AND length(username) <= 200),
    email         TEXT NOT NULL COLLATE NOCASE UNIQUE
                  CHECK (email LIKE '%_@_%'),
    password_hash TEXT NOT NULL CHECK (length(password_hash) > 0),
    bio           TEXT,
    photo         TEXT,
    genre_id      INTEGER REFERENCES genre(id) ON DELETE RESTRICT,
    age_range     TEXT CHECK (age_range IN ('under 18', '18-25', '26-35', '36-45', '46+')),
    years_playing INTEGER CHECK (years_playing IS NULL
                                 OR (typeof(years_playing) = 'integer' AND years_playing >= 0)),
    influences    TEXT,
    county_id     INTEGER REFERENCES county(id) ON DELETE RESTRICT,
    commitment    TEXT CHECK (commitment IN ('casual', 'serious'))
);

CREATE TABLE post (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL REFERENCES user(id) ON DELETE CASCADE,
    title       TEXT NOT NULL CHECK (length(trim(title)) > 0 AND length(title) <= 200),
    description TEXT NOT NULL CHECK (length(trim(description)) > 0),
    county_id   INTEGER NOT NULL REFERENCES county(id) ON DELETE RESTRICT,
    commitment  TEXT NOT NULL CHECK (commitment IN ('casual', 'serious')),
    created_at  TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE comment (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id    INTEGER NOT NULL REFERENCES post(id) ON DELETE CASCADE,
    user_id    INTEGER NOT NULL REFERENCES user(id) ON DELETE CASCADE,
    body       TEXT NOT NULL CHECK (length(trim(body)) > 0),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE user_instrument (
    id                     INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id                INTEGER NOT NULL REFERENCES user(id) ON DELETE CASCADE,
    instrument_name        TEXT NOT NULL COLLATE NOCASE
                           CHECK (length(trim(instrument_name)) > 0),
    instrument_skill_level TEXT NOT NULL
                           CHECK (instrument_skill_level IN ('beginner', 'intermediate', 'advanced', 'professional')),
    UNIQUE (user_id, instrument_name)
);

CREATE INDEX idx_post_user ON post(user_id);
CREATE INDEX idx_post_county ON post(county_id);
CREATE INDEX idx_comment_post ON comment(post_id);
CREATE INDEX idx_user_instrument_user ON user_instrument(user_id);
