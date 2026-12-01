"""Every database access in Band Finder goes through this file.

The tables themselves are created by the migration files in schema2/,
using tools/migrate.py. This file never creates or changes tables.
"""
import os
import sqlite3
from contextlib import contextmanager

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATABASE = os.path.join(PROJECT_DIR, "bandfinder2.db")


def get_connection():
    """Open the database with foreign keys on and rows readable by column name."""
    conn = sqlite3.connect(os.environ.get("DATABASE_PATH", DEFAULT_DATABASE))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@contextmanager
def open_db():
    """Use as `with open_db() as conn:`. Saves the changes if everything worked,
    undoes all of them if anything failed, and always closes the connection."""
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ---------- Fixed lists ----------

def list_counties():
    with open_db() as conn:
        return conn.execute("SELECT id, county_name FROM county ORDER BY county_name").fetchall()


def list_instruments():
    with open_db() as conn:
        return conn.execute("SELECT id, instrument_name FROM instrument ORDER BY instrument_name").fetchall()


def list_genres():
    with open_db() as conn:
        return conn.execute("SELECT id, genre_name FROM genre ORDER BY genre_name").fetchall()


# ---------- Users ----------

def create_user(username, email, password_hash, county_id, age_range,
                instrument_id, skill_level, genre_ids):
    """Create a user with their first instrument and their genres, all or nothing.
    Returns the new user's id. Raises sqlite3.IntegrityError if a rule is broken."""
    with open_db() as conn:
        cursor = conn.execute(
            """
            INSERT INTO user (username, email, password_hash, county_id, age_range)
            VALUES (?, ?, ?, ?, ?)
            """,
            (username, email, password_hash, county_id, age_range),
        )
        user_id = cursor.lastrowid
        conn.execute(
            "INSERT INTO user_instrument (user_id, instrument_id, skill_level) VALUES (?, ?, ?)",
            (user_id, instrument_id, skill_level),
        )
        for genre_id in genre_ids:
            conn.execute(
                "INSERT INTO user_genre (user_id, genre_id) VALUES (?, ?)", (user_id, genre_id)
            )
        return user_id


def get_user(user_id):
    """One user with their county name, or None if there is no such user."""
    with open_db() as conn:
        return conn.execute(
            """
            SELECT u.*, c.county_name
              FROM user u JOIN county c ON c.id = u.county_id
             WHERE u.id = ?
            """,
            (user_id,),
        ).fetchone()


def get_user_by_username(username):
    """The user with this username (upper/lower case ignored), or None."""
    with open_db() as conn:
        return conn.execute(
            "SELECT id, username, password_hash FROM user WHERE username = ?", (username,)
        ).fetchone()


def list_musicians(county_id=None, age_range=None, genre_id=None, instrument_id=None, skill_level=None):
    """Every user who matches all the filters given. A filter left as None is ignored."""
    with open_db() as conn:
        return conn.execute(
            """
            SELECT u.id, u.username, u.is_admin, u.photo, u.age_range, u.years_playing, c.county_name,
                   (SELECT GROUP_CONCAT(i.instrument_name || ' (' || ui.skill_level || ')', ', ')
                      FROM user_instrument ui JOIN instrument i ON i.id = ui.instrument_id
                     WHERE ui.user_id = u.id) AS instruments,
                   (SELECT GROUP_CONCAT(g.genre_name, ', ')
                      FROM user_genre ug JOIN genre g ON g.id = ug.genre_id
                     WHERE ug.user_id = u.id) AS genres
              FROM user u JOIN county c ON c.id = u.county_id
             WHERE (? IS NULL OR u.county_id = ?)
               AND (? IS NULL OR u.age_range = ?)
               AND (? IS NULL OR EXISTS (SELECT 1 FROM user_genre ug
                                          WHERE ug.user_id = u.id AND ug.genre_id = ?))
               AND ((? IS NULL AND ? IS NULL)
                    OR EXISTS (SELECT 1 FROM user_instrument ui
                                WHERE ui.user_id = u.id
                                  AND (? IS NULL OR ui.instrument_id = ?)
                                  AND (? IS NULL OR ui.skill_level = ?)))
             ORDER BY u.username
            """,
            (
                county_id, county_id,
                age_range, age_range,
                genre_id, genre_id,
                instrument_id, skill_level,
                instrument_id, instrument_id,
                skill_level, skill_level,
            ),
        ).fetchall()


def update_user_profile(user_id, county_id, age_range, years_playing, bio, photo, influences, genre_ids):
    """Save the profile and replace the user's genres, all or nothing.
    Returns False if there is no such user."""
    with open_db() as conn:
        cursor = conn.execute(
            """
            UPDATE user
               SET county_id = ?, age_range = ?, years_playing = ?, bio = ?, photo = ?, influences = ?
             WHERE id = ?
            """,
            (county_id, age_range, years_playing, bio, photo, influences, user_id),
        )
        if cursor.rowcount == 0:
            return False
        conn.execute("DELETE FROM user_genre WHERE user_id = ?", (user_id,))
        for genre_id in genre_ids:
            conn.execute(
                "INSERT INTO user_genre (user_id, genre_id) VALUES (?, ?)", (user_id, genre_id)
            )
        return True


def delete_user(user_id):
    """Delete an account. Their posts and comments stay as "deleted user".
    Returns False if there is no such user."""
    with open_db() as conn:
        return conn.execute("DELETE FROM user WHERE id = ?", (user_id,)).rowcount > 0


# ---------- A user's instruments and genres ----------

def list_user_instruments(user_id):
    with open_db() as conn:
        return conn.execute(
            """
            SELECT ui.id, ui.skill_level, i.instrument_name
              FROM user_instrument ui JOIN instrument i ON i.id = ui.instrument_id
             WHERE ui.user_id = ?
             ORDER BY i.instrument_name
            """,
            (user_id,),
        ).fetchall()


def list_user_genres(user_id):
    with open_db() as conn:
        return conn.execute(
            """
            SELECT g.id, g.genre_name
              FROM user_genre ug JOIN genre g ON g.id = ug.genre_id
             WHERE ug.user_id = ?
             ORDER BY g.genre_name
            """,
            (user_id,),
        ).fetchall()


def add_user_instrument(user_id, instrument_id, skill_level):
    with open_db() as conn:
        return conn.execute(
            "INSERT INTO user_instrument (user_id, instrument_id, skill_level) VALUES (?, ?, ?)",
            (user_id, instrument_id, skill_level),
        ).lastrowid


def update_user_instrument(user_instrument_id, user_id, skill_level):
    """Change the level of one of this user's instruments. Returns False if it is not theirs."""
    with open_db() as conn:
        return conn.execute(
            "UPDATE user_instrument SET skill_level = ? WHERE id = ? AND user_id = ?",
            (skill_level, user_instrument_id, user_id),
        ).rowcount > 0


def delete_user_instrument(user_instrument_id, user_id):
    """Remove one of this user's instruments. Returns False if it is not theirs."""
    with open_db() as conn:
        return conn.execute(
            "DELETE FROM user_instrument WHERE id = ? AND user_id = ?",
            (user_instrument_id, user_id),
        ).rowcount > 0


# ---------- Posts ----------

def create_post(user_id, title, description, county_id, instrument_ids, genre_ids):
    """Create a post with the instruments it wants and its genres, all or nothing.
    Returns the new post's id."""
    with open_db() as conn:
        post_id = conn.execute(
            """
            INSERT INTO post (user_id, title, description, county_id)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, title, description, county_id),
        ).lastrowid
        save_post_tags(conn, post_id, instrument_ids, genre_ids)
        return post_id


def save_post_tags(conn, post_id, instrument_ids, genre_ids):
    """Replace a post's instruments and genres (used inside create_post and update_post)."""
    conn.execute("DELETE FROM post_instrument WHERE post_id = ?", (post_id,))
    conn.execute("DELETE FROM post_genre WHERE post_id = ?", (post_id,))
    for instrument_id in instrument_ids:
        conn.execute(
            "INSERT INTO post_instrument (post_id, instrument_id) VALUES (?, ?)", (post_id, instrument_id)
        )
    for genre_id in genre_ids:
        conn.execute("INSERT INTO post_genre (post_id, genre_id) VALUES (?, ?)", (post_id, genre_id))


def get_post(post_id):
    """One post with its writer, county and tags, or None if there is no such post."""
    with open_db() as conn:
        return conn.execute(
            """
            SELECT p.*, u.username, u.is_admin, c.county_name,
                   (SELECT GROUP_CONCAT(i.instrument_name, ', ')
                      FROM post_instrument pi JOIN instrument i ON i.id = pi.instrument_id
                     WHERE pi.post_id = p.id) AS instruments,
                   (SELECT GROUP_CONCAT(g.genre_name, ', ')
                      FROM post_genre pg JOIN genre g ON g.id = pg.genre_id
                     WHERE pg.post_id = p.id) AS genres
              FROM post p
              LEFT JOIN user u ON u.id = p.user_id
              JOIN county c ON c.id = p.county_id
             WHERE p.id = ?
            """,
            (post_id,),
        ).fetchone()


def list_posts(county_id=None, instrument_id=None, genre_id=None, user_id=None):
    """Every post that matches all the filters given, newest first. A filter left as None is ignored."""
    with open_db() as conn:
        return conn.execute(
            """
            SELECT p.id, p.title, p.description, p.created_at, p.updated_at,
                   p.user_id, u.username, u.is_admin, c.county_name,
                   (SELECT COUNT(*) FROM comment cm WHERE cm.post_id = p.id) AS comment_count,
                   (SELECT GROUP_CONCAT(i.instrument_name, ', ')
                      FROM post_instrument pi JOIN instrument i ON i.id = pi.instrument_id
                     WHERE pi.post_id = p.id) AS instruments,
                   (SELECT GROUP_CONCAT(g.genre_name, ', ')
                      FROM post_genre pg JOIN genre g ON g.id = pg.genre_id
                     WHERE pg.post_id = p.id) AS genres
              FROM post p
              LEFT JOIN user u ON u.id = p.user_id
              JOIN county c ON c.id = p.county_id
             WHERE (? IS NULL OR p.county_id = ?)
               AND (? IS NULL OR EXISTS (SELECT 1 FROM post_instrument pi
                                          WHERE pi.post_id = p.id AND pi.instrument_id = ?))
               AND (? IS NULL OR EXISTS (SELECT 1 FROM post_genre pg
                                          WHERE pg.post_id = p.id AND pg.genre_id = ?))
               AND (? IS NULL OR p.user_id = ?)
             ORDER BY p.created_at DESC, p.id DESC
            """,
            (county_id, county_id,
             instrument_id, instrument_id, genre_id, genre_id, user_id, user_id),
        ).fetchall()


def update_post(post_id, title, description, county_id, instrument_ids, genre_ids):
    """Save changes to a post and mark when it was edited. Returns False if there is no such post."""
    with open_db() as conn:
        cursor = conn.execute(
            """
            UPDATE post
               SET title = ?, description = ?, county_id = ?,
                   updated_at = datetime('now')
             WHERE id = ?
            """,
            (title, description, county_id, post_id),
        )
        if cursor.rowcount == 0:
            return False
        save_post_tags(conn, post_id, instrument_ids, genre_ids)
        return True


def delete_post(post_id):
    """Delete a post. Its comments and tags go with it. Returns False if there is no such post."""
    with open_db() as conn:
        return conn.execute("DELETE FROM post WHERE id = ?", (post_id,)).rowcount > 0


# ---------- Comments ----------

def create_comment(post_id, user_id, body):
    with open_db() as conn:
        return conn.execute(
            "INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
            (post_id, user_id, body),
        ).lastrowid


def get_comment(comment_id):
    """One comment, or None if there is no such comment."""
    with open_db() as conn:
        return conn.execute("SELECT * FROM comment WHERE id = ?", (comment_id,)).fetchone()


def list_comments(post_id):
    """A post's comments, oldest first, with each writer (or None for "deleted user")."""
    with open_db() as conn:
        return conn.execute(
            """
            SELECT cm.id, cm.body, cm.created_at, cm.updated_at, cm.user_id, u.username, u.is_admin
              FROM comment cm LEFT JOIN user u ON u.id = cm.user_id
             WHERE cm.post_id = ?
             ORDER BY cm.created_at ASC, cm.id ASC
            """,
            (post_id,),
        ).fetchall()


def update_comment(comment_id, body):
    """Change a comment's text and mark when it was edited. Returns False if there is no such comment."""
    with open_db() as conn:
        return conn.execute(
            "UPDATE comment SET body = ?, updated_at = datetime('now') WHERE id = ?",
            (body, comment_id),
        ).rowcount > 0


def delete_comment(comment_id):
    with open_db() as conn:
        return conn.execute("DELETE FROM comment WHERE id = ?", (comment_id,)).rowcount > 0
