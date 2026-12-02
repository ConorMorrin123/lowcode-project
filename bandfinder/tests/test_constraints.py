"""Every database rule in schema2/ gets a test that tries to break it."""
import sqlite3
import unittest

from helpers import make_temp_database

import db


class DatabaseTestCase(unittest.TestCase):
    def setUp(self):
        self.folder, self.path = make_temp_database()
        self.conn = db.get_connection()
        self.dublin = self.lookup("SELECT id FROM county WHERE county_name = ?", "Dublin")
        self.cork = self.lookup("SELECT id FROM county WHERE county_name = ?", "Cork")
        self.drums = self.lookup("SELECT id FROM instrument WHERE instrument_name = ?", "Drums")
        self.guitar = self.lookup("SELECT id FROM instrument WHERE instrument_name = ?", "Guitar")
        self.rock = self.lookup("SELECT id FROM genre WHERE genre_name = ?", "Rock")

    def tearDown(self):
        self.conn.close()
        self.folder.cleanup()

    def lookup(self, sql, value):
        return self.conn.execute(sql, (value,)).fetchone()["id"]

    def add_user(self, username="ana", email=None, county_id="dublin", age_range="18-25",
                 password_hash="hash", is_admin=0, years_playing=None, bio=None, influences=None):
        if county_id == "dublin":
            county_id = self.dublin
        cursor = self.conn.execute(
            """
            INSERT INTO user (username, email, password_hash, is_admin, county_id, age_range,
                              years_playing, bio, influences)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (username, email or username + "@example.com", password_hash, is_admin, county_id,
             age_range, years_playing, bio, influences),
        )
        return cursor.lastrowid

    def add_post(self, user_id, title="Drummer wanted", description="Need a drummer.",
                 county_id="dublin"):
        if county_id == "dublin":
            county_id = self.dublin
        cursor = self.conn.execute(
            "INSERT INTO post (user_id, title, description, county_id) VALUES (?, ?, ?, ?)",
            (user_id, title, description, county_id),
        )
        return cursor.lastrowid

    def add_comment(self, post_id, user_id, body="Interested!"):
        return self.conn.execute(
            "INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)", (post_id, user_id, body)
        ).lastrowid

    def assertRejected(self, sql, params):
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(sql, params)

    def count(self, sql, params=()):
        return self.conn.execute(sql, params).fetchone()[0]


class ConnectionTests(DatabaseTestCase):
    def test_get_connection_turns_foreign_keys_on(self):
        self.assertEqual(self.conn.execute("PRAGMA foreign_keys").fetchone()[0], 1)

    def test_starting_lists_are_filled_in(self):
        self.assertEqual(self.count("SELECT COUNT(*) FROM county"), 32)
        self.assertGreater(self.count("SELECT COUNT(*) FROM instrument"), 0)
        self.assertGreater(self.count("SELECT COUNT(*) FROM genre"), 0)


class UserTests(DatabaseTestCase):
    def test_valid_user_is_saved(self):
        self.add_user(years_playing=6, bio="Drummer", influences="Radiohead")

    def test_is_admin_starts_as_no(self):
        self.conn.execute(
            "INSERT INTO user (username, email, password_hash, county_id, age_range) VALUES (?, ?, ?, ?, ?)",
            ("ana", "ana@example.com", "hash", self.dublin, "18-25"),
        )
        self.assertEqual(self.count("SELECT is_admin FROM user"), 0)

    def test_duplicate_username_ignoring_case_rejected(self):
        self.add_user("ana", "ana@example.com")
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ANA", "other@example.com")

    def test_duplicate_email_ignoring_case_rejected(self):
        self.add_user("ana", "ana@example.com")
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ben", "ANA@example.com")

    def test_username_too_short_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("ab")

    def test_username_too_long_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("a" * 31)

    def test_username_of_3_and_30_characters_allowed(self):
        self.add_user("abc")
        self.add_user("a" * 30)

    def test_username_with_space_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("John Doe", "john@example.com")

    def test_username_with_tab_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user("John\tDoe", "john@example.com")

    def test_changing_username_to_include_space_rejected(self):
        user_id = self.add_user("john_doe")
        self.assertRejected("UPDATE user SET username = ? WHERE id = ?", ("John Doe", user_id))

    def test_one_word_username_allowed(self):
        self.add_user("john_doe")

    def test_missing_username_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(None, "x@example.com")

    def test_missing_password_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(password_hash=None)

    def test_missing_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(county_id=None)

    def test_unknown_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(county_id=999)

    def test_under_18_age_range_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(age_range="under 18")

    def test_missing_age_range_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(age_range=None)

    def test_is_admin_must_be_0_or_1(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(is_admin=2)

    def test_years_playing_over_80_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(years_playing=81)

    def test_negative_years_playing_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(years_playing=-1)

    def test_bio_over_1000_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(bio="b" * 1001)

    def test_influences_over_500_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_user(influences="i" * 501)

    def test_user_has_no_commitment_column(self):
        columns = [row["name"] for row in self.conn.execute("PRAGMA table_info(user)")]
        self.assertNotIn("commitment", columns)


class LookupTests(DatabaseTestCase):
    def test_duplicate_county_rejected(self):
        self.assertRejected("INSERT INTO county (county_name) VALUES (?)", ("Dublin",))

    def test_missing_county_name_rejected(self):
        self.assertRejected("INSERT INTO county (county_name) VALUES (?)", (None,))

    def test_duplicate_instrument_ignoring_case_rejected(self):
        self.assertRejected("INSERT INTO instrument (instrument_name) VALUES (?)", ("drums",))

    def test_missing_instrument_name_rejected(self):
        self.assertRejected("INSERT INTO instrument (instrument_name) VALUES (?)", (None,))

    def test_duplicate_genre_ignoring_case_rejected(self):
        self.assertRejected("INSERT INTO genre (genre_name) VALUES (?)", ("ROCK",))

    def test_missing_genre_name_rejected(self):
        self.assertRejected("INSERT INTO genre (genre_name) VALUES (?)", (None,))


class UserPickTests(DatabaseTestCase):
    INSTRUMENT_SQL = "INSERT INTO user_instrument (user_id, instrument_id, skill_level) VALUES (?, ?, ?)"
    GENRE_SQL = "INSERT INTO user_genre (user_id, genre_id) VALUES (?, ?)"

    def setUp(self):
        super().setUp()
        self.user = self.add_user()

    def test_same_instrument_twice_rejected(self):
        self.conn.execute(self.INSTRUMENT_SQL, (self.user, self.drums, "beginner"))
        self.assertRejected(self.INSTRUMENT_SQL, (self.user, self.drums, "advanced"))

    def test_bad_skill_level_rejected(self):
        self.assertRejected(self.INSTRUMENT_SQL, (self.user, self.drums, "godlike"))

    def test_missing_skill_level_rejected(self):
        self.assertRejected(self.INSTRUMENT_SQL, (self.user, self.drums, None))

    def test_unknown_instrument_rejected(self):
        self.assertRejected(self.INSTRUMENT_SQL, (self.user, 999, "beginner"))

    def test_instrument_for_unknown_user_rejected(self):
        self.assertRejected(self.INSTRUMENT_SQL, (999, self.drums, "beginner"))

    def test_same_genre_twice_rejected(self):
        self.conn.execute(self.GENRE_SQL, (self.user, self.rock))
        self.assertRejected(self.GENRE_SQL, (self.user, self.rock))

    def test_unknown_genre_rejected(self):
        self.assertRejected(self.GENRE_SQL, (self.user, 999))


class PostTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.user = self.add_user()

    def test_created_at_filled_in_and_updated_at_empty(self):
        post_id = self.add_post(self.user)
        row = self.conn.execute("SELECT created_at, updated_at FROM post WHERE id = ?", (post_id,)).fetchone()
        self.assertRegex(row["created_at"], r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")
        self.assertIsNone(row["updated_at"])

    def test_missing_title_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, title=None)

    def test_title_over_200_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, title="t" * 201)

    def test_blank_description_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, description="   ")

    def test_description_over_5000_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, description="d" * 5001)

    def test_missing_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, county_id=None)

    def test_unknown_county_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(self.user, county_id=999)

    def test_unknown_user_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_post(999)

    def test_post_has_no_commitment_column(self):
        columns = [row["name"] for row in self.conn.execute("PRAGMA table_info(post)")]
        self.assertNotIn("commitment", columns)

    def test_same_instrument_twice_on_a_post_rejected(self):
        post_id = self.add_post(self.user)
        sql = "INSERT INTO post_instrument (post_id, instrument_id) VALUES (?, ?)"
        self.conn.execute(sql, (post_id, self.drums))
        self.assertRejected(sql, (post_id, self.drums))

    def test_tag_on_unknown_post_rejected(self):
        self.assertRejected("INSERT INTO post_genre (post_id, genre_id) VALUES (?, ?)", (999, self.rock))


class CommentTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.user = self.add_user()
        self.post = self.add_post(self.user)

    def test_blank_body_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_comment(self.post, self.user, "   ")

    def test_body_over_1500_characters_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_comment(self.post, self.user, "c" * 1501)

    def test_unknown_post_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_comment(999, self.user)

    def test_unknown_user_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add_comment(self.post, 999)


class DeleteRuleTests(DatabaseTestCase):
    def test_deleting_user_keeps_posts_and_comments_as_deleted_user(self):
        ana = self.add_user("ana")
        ben = self.add_user("ben")
        ana_post = self.add_post(ana)
        ben_post = self.add_post(ben)
        self.add_comment(ben_post, ana)

        self.conn.execute("DELETE FROM user WHERE id = ?", (ana,))

        self.assertIsNone(self.conn.execute("SELECT user_id FROM post WHERE id = ?", (ana_post,)).fetchone()[0])
        self.assertIsNone(self.conn.execute("SELECT user_id FROM comment").fetchone()[0])
        self.assertEqual(self.count("SELECT COUNT(*) FROM post"), 2)

    def test_deleting_user_deletes_their_instrument_and_genre_picks(self):
        ana = self.add_user()
        self.conn.execute(UserPickTests.INSTRUMENT_SQL, (ana, self.drums, "advanced"))
        self.conn.execute(UserPickTests.GENRE_SQL, (ana, self.rock))
        self.conn.execute("DELETE FROM user WHERE id = ?", (ana,))
        self.assertEqual(self.count("SELECT COUNT(*) FROM user_instrument"), 0)
        self.assertEqual(self.count("SELECT COUNT(*) FROM user_genre"), 0)

    def test_deleting_post_deletes_its_comments_and_tags(self):
        ana = self.add_user()
        post = self.add_post(ana)
        self.add_comment(post, ana)
        self.conn.execute("INSERT INTO post_instrument (post_id, instrument_id) VALUES (?, ?)", (post, self.drums))
        self.conn.execute("INSERT INTO post_genre (post_id, genre_id) VALUES (?, ?)", (post, self.rock))
        self.conn.execute("DELETE FROM post WHERE id = ?", (post,))
        self.assertEqual(self.count("SELECT COUNT(*) FROM comment"), 0)
        self.assertEqual(self.count("SELECT COUNT(*) FROM post_instrument"), 0)
        self.assertEqual(self.count("SELECT COUNT(*) FROM post_genre"), 0)

    def test_instrument_someone_plays_cannot_be_deleted(self):
        ana = self.add_user()
        self.conn.execute(UserPickTests.INSTRUMENT_SQL, (ana, self.drums, "advanced"))
        self.assertRejected("DELETE FROM instrument WHERE id = ?", (self.drums,))

    def test_instrument_a_post_wants_cannot_be_deleted(self):
        post = self.add_post(self.add_user())
        self.conn.execute("INSERT INTO post_instrument (post_id, instrument_id) VALUES (?, ?)", (post, self.guitar))
        self.assertRejected("DELETE FROM instrument WHERE id = ?", (self.guitar,))

    def test_genre_in_use_cannot_be_deleted(self):
        ana = self.add_user()
        self.conn.execute(UserPickTests.GENRE_SQL, (ana, self.rock))
        self.assertRejected("DELETE FROM genre WHERE id = ?", (self.rock,))

    def test_county_with_users_cannot_be_deleted(self):
        self.add_user(county_id=self.cork)
        self.assertRejected("DELETE FROM county WHERE id = ?", (self.cork,))

    def test_county_with_posts_cannot_be_deleted(self):
        self.add_post(self.add_user(), county_id=self.cork)
        self.assertRejected("DELETE FROM county WHERE id = ?", (self.cork,))

    def test_unused_instrument_can_be_deleted(self):
        self.conn.execute("DELETE FROM instrument WHERE id = ?", (self.drums,))


class DbFunctionTests(DatabaseTestCase):
    def test_create_user_is_all_or_nothing(self):
        with self.assertRaises(sqlite3.IntegrityError):
            db.create_user("ana", "ana@example.com", "hash", self.dublin, "18-25",
                           self.drums, "advanced", [self.rock, 999])
        self.assertEqual(self.count("SELECT COUNT(*) FROM user"), 0)

    def test_missing_things_return_none(self):
        self.assertIsNone(db.get_user(999))
        self.assertIsNone(db.get_post(999))
        self.assertIsNone(db.get_comment(999))

    def test_update_post_marks_it_as_edited(self):
        user_id = db.create_user("ana", "ana@example.com", "hash", self.dublin, "18-25",
                                 self.drums, "advanced", [self.rock])
        post_id = db.create_post(user_id, "Title", "Text", self.dublin, [self.drums], [])
        self.assertTrue(db.update_post(post_id, "New title", "Text", self.dublin, [self.guitar], []))
        post = db.get_post(post_id)
        self.assertEqual(post["title"], "New title")
        self.assertEqual(post["instruments"], "Guitar")
        self.assertIsNotNone(post["updated_at"])

    def test_update_comment_marks_it_as_edited(self):
        user_id = db.create_user("ana", "ana@example.com", "hash", self.dublin, "18-25",
                                 self.drums, "advanced", [self.rock])
        post_id = db.create_post(user_id, "Title", "Text", self.dublin, [self.drums], [])
        comment_id = db.create_comment(post_id, user_id, "First")
        self.assertTrue(db.update_comment(comment_id, "Changed"))
        comment = db.get_comment(comment_id)
        self.assertEqual(comment["body"], "Changed")
        self.assertIsNotNone(comment["updated_at"])


class PersistenceTests(DatabaseTestCase):
    def test_data_survives_closing_and_reopening(self):
        self.add_user("ana")
        self.conn.commit()
        self.conn.close()

        self.conn = db.get_connection()
        row = self.conn.execute("SELECT username FROM user WHERE username = ?", ("ana",)).fetchone()
        self.assertIsNotNone(row)


if __name__ == "__main__":
    unittest.main()
