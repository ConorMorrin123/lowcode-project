"""Every database rule gets a test that tries to break it."""
import sqlite3
import unittest

from helpers import make_temp_database
from db import get_connection


class DatabaseTestCase(unittest.TestCase):
    def setUp(self):
        self.folder, self.path = make_temp_database()
        self.conn = get_connection(self.path)
        self.dublin = self.conn.execute("SELECT id FROM county WHERE county_name = 'Dublin'").fetchone()["id"]
        self.rock = self.conn.execute("SELECT id FROM genre WHERE genre_name = 'Rock'").fetchone()["id"]

    def tearDown(self):
        self.conn.close()
        self.folder.cleanup()

    def add_user(self, username="ana", email=None, age_range=None, years_playing=None,
                 commitment=None, county_id=None, genre_id=None):
        cursor = self.conn.execute(
            """
            INSERT INTO user (username, email, password_hash, age_range, years_playing,
                              commitment, county_id, genre_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (username, email or username + "@example.com", "hash", age_range, years_playing,
             commitment, county_id, genre_id),
        )
        return cursor.lastrowid

    def add_post(self, user_id, title="Drummer wanted", county_id=None, commitment="casual"):
        cursor = self.conn.execute(
            "INSERT INTO post (user_id, title, description, county_id, commitment) VALUES (?, ?, ?, ?, ?)",
            (user_id, title, "Looking for a drummer.", county_id or self.dublin, commitment),
        )
        return cursor.lastrowid

    def assertRejected(self, sql, params):
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(sql, params)


class ForeignKeysOnTests(DatabaseTestCase):
    def test_get_connection_turns_foreign_keys_on(self):
        self.assertEqual(self.conn.execute("PRAGMA foreign_keys").fetchone()[0], 1)

    def test_counties_and_genres_are_seeded(self):
        self.assertEqual(self.conn.execute("SELECT COUNT(*) FROM county").fetchone()[0], 32)
        self.assertGreater(self.conn.execute("SELECT COUNT(*) FROM genre").fetchone()[0], 0)


class UserTests(DatabaseTestCase):
    def test_valid_user_is_saved(self):
        self.add_user(age_range="18-25", years_playing=3, commitment="serious",
                      county_id=self.dublin, genre_id=self.rock)

    def test_duplicate_username_rejected(self):
        self.add_user("ana", "ana@example.com")
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ana", "other@example.com")

    def test_duplicate_username_different_case_rejected(self):
        self.add_user("ana", "ana@example.com")
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ANA", "other@example.com")

    def test_duplicate_email_rejected(self):
        self.add_user("ana", "same@example.com")
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ben", "same@example.com")

    def test_missing_username_rejected(self):
        self.assertRejected("INSERT INTO user (username, email, password_hash) VALUES (?, ?, ?)",
                            (None, "a@example.com", "hash"))

    def test_blank_username_rejected(self):
        self.assertRejected("INSERT INTO user (username, email, password_hash) VALUES (?, ?, ?)",
                            ("   ", "a@example.com", "hash"))

    def test_username_over_30_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("a" * 31)

    def test_username_under_3_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ab")

    def test_usernames_of_3_and_30_characters_allowed(self):
        self.add_user("abc")
        self.add_user("a" * 30)

    def test_changing_username_to_too_short_rejected(self):
        user_id = self.add_user("ana")
        self.assertRejected("UPDATE user SET username = ? WHERE id = ?", ("x", user_id))

    def test_changing_username_to_too_long_rejected(self):
        user_id = self.add_user("ana")
        self.assertRejected("UPDATE user SET username = ? WHERE id = ?", ("x" * 31, user_id))

    def test_missing_email_rejected(self):
        self.assertRejected("INSERT INTO user (username, email, password_hash) VALUES (?, ?, ?)",
                            ("ana", None, "hash"))

    def test_email_without_at_sign_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ana", "not-an-email")

    def test_missing_password_hash_rejected(self):
        self.assertRejected("INSERT INTO user (username, email, password_hash) VALUES (?, ?, ?)",
                            ("ana", "a@example.com", None))

    def test_bad_age_range_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(age_range="30-40")

    def test_negative_years_playing_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(years_playing=-1)

    def test_text_years_playing_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(years_playing="lots")

    def test_bad_commitment_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(commitment="sometimes")

    def test_unknown_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(county_id=9999)

    def test_unknown_genre_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(genre_id=9999)


class PostTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.user = self.add_user()

    def test_created_at_is_filled_in(self):
        post_id = self.add_post(self.user)
        created = self.conn.execute("SELECT created_at FROM post WHERE id = ?", (post_id,)).fetchone()[0]
        self.assertRegex(created, r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")

    def test_missing_title_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, title=None)

    def test_title_over_200_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, title="t" * 201)

    def test_missing_description_rejected(self):
        self.assertRejected(
            "INSERT INTO post (user_id, title, description, county_id, commitment) VALUES (?, ?, ?, ?, ?)",
            (self.user, "Title", None, self.dublin, "casual"),
        )

    def test_missing_county_rejected(self):
        self.assertRejected(
            "INSERT INTO post (user_id, title, description, county_id, commitment) VALUES (?, ?, ?, ?, ?)",
            (self.user, "Title", "Text", None, "casual"),
        )

    def test_unknown_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, county_id=9999)

    def test_unknown_user_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(9999)

    def test_bad_commitment_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, commitment="maybe")

    def test_missing_commitment_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, commitment=None)


class CommentTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.user = self.add_user()
        self.post = self.add_post(self.user)

    def test_valid_comment_saved(self):
        self.conn.execute("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                          (self.post, self.user, "Sounds good!"))

    def test_empty_body_rejected(self):
        self.assertRejected("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                            (self.post, self.user, ""))

    def test_spaces_only_body_rejected(self):
        self.assertRejected("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                            (self.post, self.user, "   "))

    def test_missing_body_rejected(self):
        self.assertRejected("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                            (self.post, self.user, None))

    def test_unknown_post_rejected(self):
        self.assertRejected("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                            (9999, self.user, "Hi"))

    def test_unknown_user_rejected(self):
        self.assertRejected("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
                            (self.post, 9999, "Hi"))


class LookupTests(DatabaseTestCase):
    def test_duplicate_county_rejected(self):
        self.assertRejected("INSERT INTO county (county_name) VALUES (?)", ("Dublin",))

    def test_missing_county_name_rejected(self):
        self.assertRejected("INSERT INTO county (county_name) VALUES (?)", (None,))

    def test_duplicate_genre_rejected(self):
        self.assertRejected("INSERT INTO genre (genre_name) VALUES (?)", ("rock",))

    def test_missing_genre_name_rejected(self):
        self.assertRejected("INSERT INTO genre (genre_name) VALUES (?)", (None,))


class InstrumentTests(DatabaseTestCase):
    SQL = "INSERT INTO user_instrument (user_id, instrument_name, instrument_skill_level) VALUES (?, ?, ?)"

    def setUp(self):
        super().setUp()
        self.user = self.add_user()

    def test_same_instrument_twice_rejected(self):
        self.conn.execute(self.SQL, (self.user, "Guitar", "beginner"))
        self.assertRejected(self.SQL, (self.user, "Guitar", "advanced"))

    def test_same_instrument_different_case_rejected(self):
        self.conn.execute(self.SQL, (self.user, "Guitar", "beginner"))
        self.assertRejected(self.SQL, (self.user, "guitar", "advanced"))

    def test_two_users_can_play_the_same_instrument(self):
        other = self.add_user("ben")
        self.conn.execute(self.SQL, (self.user, "Guitar", "beginner"))
        self.conn.execute(self.SQL, (other, "Guitar", "beginner"))

    def test_bad_skill_level_rejected(self):
        self.assertRejected(self.SQL, (self.user, "Guitar", "godlike"))

    def test_missing_skill_level_rejected(self):
        self.assertRejected(self.SQL, (self.user, "Guitar", None))

    def test_missing_instrument_name_rejected(self):
        self.assertRejected(self.SQL, (self.user, None, "beginner"))

    def test_unknown_user_rejected(self):
        self.assertRejected(self.SQL, (9999, "Guitar", "beginner"))


class DeleteRuleTests(DatabaseTestCase):
    COUNT_QUERIES = {
        "post": "SELECT COUNT(*) FROM post",
        "comment": "SELECT COUNT(*) FROM comment",
        "user_instrument": "SELECT COUNT(*) FROM user_instrument",
    }

    def count(self, table):
        return self.conn.execute(self.COUNT_QUERIES[table]).fetchone()[0]

    def test_deleting_user_deletes_their_posts_comments_and_instruments(self):
        ana = self.add_user("ana")
        ben = self.add_user("ben")
        ana_post = self.add_post(ana)
        ben_post = self.add_post(ben)
        self.conn.execute("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)", (ben_post, ana, "Hi"))
        self.conn.execute("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)", (ana_post, ben, "Hey"))
        self.conn.execute(InstrumentTests.SQL, (ana, "Bass", "advanced"))

        self.conn.execute("DELETE FROM user WHERE id = ?", (ana,))

        self.assertEqual(self.count("post"), 1)
        self.assertEqual(self.count("comment"), 0)
        self.assertEqual(self.count("user_instrument"), 0)

    def test_deleting_post_deletes_its_comments(self):
        ana = self.add_user()
        post = self.add_post(ana)
        self.conn.execute("INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)", (post, ana, "Hi"))
        self.conn.execute("DELETE FROM post WHERE id = ?", (post,))
        self.assertEqual(self.count("comment"), 0)

    def test_county_used_by_a_user_cannot_be_deleted(self):
        self.add_user(county_id=self.dublin)
        self.assertRejected("DELETE FROM county WHERE id = ?", (self.dublin,))

    def test_county_used_by_a_post_cannot_be_deleted(self):
        self.add_post(self.add_user())
        self.assertRejected("DELETE FROM county WHERE id = ?", (self.dublin,))

    def test_genre_used_by_a_user_cannot_be_deleted(self):
        self.add_user(genre_id=self.rock)
        self.assertRejected("DELETE FROM genre WHERE id = ?", (self.rock,))

    def test_unused_county_can_be_deleted(self):
        self.conn.execute("DELETE FROM county WHERE id = ?", (self.dublin,))


class PersistenceTests(DatabaseTestCase):
    def test_data_survives_closing_and_reopening(self):
        self.add_user("ana")
        self.conn.commit()
        self.conn.close()

        self.conn = get_connection(self.path)
        row = self.conn.execute("SELECT username FROM user WHERE username = ?", ("ana",)).fetchone()
        self.assertIsNotNone(row)


if __name__ == "__main__":
    unittest.main()
