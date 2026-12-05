"""Tests that use the web pages the way a visitor would."""
import io
import os
import re
import tempfile
import unittest

from helpers import make_temp_database

import app as bandfinder
import db


class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.folder, self.path = make_temp_database()
        self.uploads = tempfile.TemporaryDirectory()
        bandfinder.app.config.update(TESTING=True, UPLOAD_FOLDER=self.uploads.name)
        self.client = bandfinder.app.test_client()
        self.dublin = self.one("SELECT id FROM county WHERE county_name = 'Dublin'")
        self.cork = self.one("SELECT id FROM county WHERE county_name = 'Cork'")
        self.drums = self.one("SELECT id FROM instrument WHERE instrument_name = 'Drums'")
        self.bass = self.one("SELECT id FROM instrument WHERE instrument_name = 'Bass'")
        self.rock = self.one("SELECT id FROM genre WHERE genre_name = 'Rock'")
        self.jazz = self.one("SELECT id FROM genre WHERE genre_name = 'Jazz'")

    def tearDown(self):
        self.uploads.cleanup()
        self.folder.cleanup()

    def text(self, response):
        """The page without HTML tags, so messages with bold words can be checked as plain text."""
        return re.sub(rb"<[^>]+>", b"", response.data)

    def query(self, sql, params=()):
        conn = db.get_connection()
        rows = conn.execute(sql, params).fetchall()
        conn.close()
        return rows

    def one(self, sql, params=()):
        return self.query(sql, params)[0][0]

    def register(self, username="ana", password="password123", county=None, instrument=None,
                 skill="advanced", genres=None, age_range="18-25", client=None):
        return (client or self.client).post("/register", data={
            "username": username,
            "email": username + "@example.com",
            "password": password,
            "county_id": county or self.dublin,
            "age_range": age_range,
            "instrument_id": instrument or self.drums,
            "skill_level": skill,
            "genre_ids": genres if genres is not None else [self.rock],
        })

    def make_post(self, title="Drummer wanted", county=None, instruments=None, genres=None):
        return self.client.post("/posts", data={
            "title": title,
            "description": "Need a drummer for gigs.",
            "county_id": county or self.dublin,
            "instrument_ids": instruments if instruments is not None else [self.drums],
            "genre_ids": genres or [],
        })


class RegisterAndLoginTests(AppTestCase):
    def test_landing_page_for_visitors(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_help_page_explains_keyboard_controls(self):
        response = self.client.get("/help")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Accessibility", response.data)
        self.assertIn(b"Space", response.data)
        # The Help link is in the menu for visitors too.
        self.assertIn(b'href="/help"', self.client.get("/").data)

    def test_register_saves_user_instrument_and_genres(self):
        response = self.register(genres=[self.rock, self.jazz])
        self.assertTrue(response.headers["Location"].endswith("/profile/edit"))
        self.assertEqual(self.one("SELECT COUNT(*) FROM user_instrument"), 1)
        self.assertEqual(self.one("SELECT COUNT(*) FROM user_genre"), 2)
        self.assertNotEqual(self.one("SELECT password_hash FROM user"), "password123")

    def test_register_without_genre_stays_on_form(self):
        response = self.register(genres=[])
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"at least one genre", self.text(response))
        self.assertEqual(self.one("SELECT COUNT(*) FROM user"), 0)

    def test_register_without_instrument_stays_on_form(self):
        response = self.client.post("/register", data={
            "username": "ana", "email": "ana@example.com", "password": "password123",
            "county_id": self.dublin, "age_range": "18-25", "genre_ids": [self.rock]})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Please choose your main instrument.", self.text(response))

    def test_under_18_stays_on_form(self):
        response = self.register(age_range="under 18")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"age range", self.text(response))

    def test_duplicate_username_shows_friendly_message(self):
        self.register("ana")
        other = bandfinder.app.test_client()
        response = other.post("/register", data={
            "username": "ANA", "email": "different@example.com", "password": "password123",
            "county_id": self.dublin, "age_range": "18-25", "instrument_id": self.drums,
            "skill_level": "advanced", "genre_ids": [self.rock]})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"already taken", self.text(response))

    def test_too_short_username_stays_on_form(self):
        response = self.register("ab")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Your username is too short", self.text(response))

    def test_too_long_username_has_its_own_message(self):
        response = self.register("a" * 31)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Your username is too long", self.text(response))

    def test_short_password_has_its_own_message(self):
        response = self.register(password="short")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Your password is too short", self.text(response))

    def test_missing_email_has_its_own_message(self):
        response = self.client.post("/register", data={
            "username": "ana", "email": "", "password": "password123", "county_id": self.dublin,
            "age_range": "18-25", "instrument_id": self.drums, "skill_level": "advanced",
            "genre_ids": [self.rock]})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Please enter your email address.", self.text(response))

    def test_unknown_county_has_its_own_message(self):
        response = self.register(county=999)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"That county is not on the list", self.text(response))

    def test_username_with_space_stays_on_form(self):
        response = self.register("John Doe")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"one word, with no spaces", self.text(response))
        self.assertEqual(self.one("SELECT COUNT(*) FROM user"), 0)

    def test_login_and_wrong_password(self):
        self.register()
        self.client.post("/logout")
        bad = self.client.post("/login", data={"username": "ana", "password": "wrong-password"})
        self.assertEqual(bad.status_code, 400)
        self.assertIn(b"That password is incorrect", self.text(bad))
        unknown = self.client.post("/login", data={"username": "nobody", "password": "password123"})
        self.assertEqual(unknown.status_code, 400)
        self.assertIn(b"No account was found with that username.", self.text(unknown))
        empty = self.client.post("/login", data={"username": "ana", "password": ""})
        self.assertIn(b"Please enter your password.", self.text(empty))
        good = self.client.post("/login", data={"username": "ana", "password": "password123"})
        self.assertTrue(good.headers["Location"].endswith("/posts"))

    def test_pages_need_login(self):
        for path in ["/posts", "/musicians", "/posts/new", "/profile/edit", "/users/1"]:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 302, path)
            self.assertIn("/login", response.headers["Location"])


class ProfileTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register()

    def profile_data(self, **changes):
        data = {"county_id": self.cork, "age_range": "26-35", "years_playing": "6",
                "bio": "Drummer", "influences": "Radiohead", "genre_ids": [self.jazz]}
        data.update(changes)
        return data

    def test_save_profile_replaces_genres(self):
        response = self.client.post("/profile/edit", data=self.profile_data())
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.one("SELECT county_id FROM user"), self.cork)
        self.assertEqual([row[0] for row in self.query("SELECT genre_id FROM user_genre")], [self.jazz])

    def test_profile_without_genre_stays_on_form(self):
        response = self.client.post("/profile/edit", data=self.profile_data(genre_ids=[]))
        self.assertEqual(response.status_code, 400)

    def test_years_playing_over_80_shows_friendly_message(self):
        response = self.client.post("/profile/edit", data=self.profile_data(years_playing="81"))
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Years playing can be at most 80.", self.text(response))

    def test_negative_years_playing_has_its_own_message(self):
        response = self.client.post("/profile/edit", data=self.profile_data(years_playing="-1"))
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Years playing can&#39;t be less than 0.", self.text(response))

    def test_long_bio_shows_friendly_message(self):
        response = self.client.post("/profile/edit", data=self.profile_data(bio="b" * 1001))
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"1,000 characters", self.text(response))

    def test_photo_upload(self):
        data = self.profile_data(photo=(io.BytesIO(b"fake image"), "me.png", "image/png"))
        response = self.client.post("/profile/edit", data=data, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 302)
        photo = self.one("SELECT photo FROM user")
        self.assertTrue(os.path.isfile(os.path.join(self.uploads.name, photo)))

    def test_unknown_user_is_404(self):
        self.assertEqual(self.client.get("/users/9999").status_code, 404)

    def test_add_duplicate_instrument_shows_message(self):
        response = self.client.post("/profile/instruments", data={
            "instrument_id": self.drums, "skill_level": "beginner"}, follow_redirects=True)
        self.assertIn(b"already listed", self.text(response))

    def test_remove_instrument_but_not_the_last_one(self):
        self.client.post("/profile/instruments", data={"instrument_id": self.bass, "skill_level": "beginner"})
        rows = self.query("SELECT id FROM user_instrument ORDER BY id")
        self.client.post(f"/profile/instruments/{rows[1]['id']}/delete")
        self.assertEqual(self.one("SELECT COUNT(*) FROM user_instrument"), 1)
        response = self.client.post(f"/profile/instruments/{rows[0]['id']}/delete", follow_redirects=True)
        self.assertIn(b"at least one instrument", self.text(response))
        self.assertEqual(self.one("SELECT COUNT(*) FROM user_instrument"), 1)

    def test_deleting_someone_elses_instrument_is_404(self):
        instrument_id = self.one("SELECT id FROM user_instrument")
        self.client.post("/logout")
        self.register("ben")
        self.assertEqual(self.client.post(f"/profile/instruments/{instrument_id}/delete").status_code, 404)


class MusicianFilterTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register("ana", county=self.dublin, instrument=self.drums, skill="advanced", genres=[self.rock])
        self.client.post("/logout")
        self.register("ben", county=self.cork, instrument=self.bass, skill="beginner", genres=[self.jazz])
        self.client.post("/logout")
        self.register("cara", county=self.cork, instrument=self.bass, skill="beginner", genres=[self.jazz])

    def test_filter_by_county(self):
        page = self.client.get(f"/musicians?county={self.dublin}").data
        self.assertIn(b">ana<", page)
        self.assertNotIn(b">ben<", page)

    def test_filter_by_instrument_and_skill(self):
        page = self.client.get(f"/musicians?instrument={self.drums}&skill=advanced").data
        self.assertIn(b">ana<", page)
        self.assertNotIn(b">ben<", page)

    def test_filter_by_genre(self):
        page = self.client.get(f"/musicians?genre={self.jazz}").data
        self.assertIn(b">ben<", page)
        self.assertNotIn(b">ana<", page)


class PostTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register()

    def test_create_post_with_tags(self):
        response = self.make_post(instruments=[self.drums, self.bass], genres=[self.rock])
        page = self.client.get(response.headers["Location"]).data
        self.assertIn(b"Drummer wanted", page)
        self.assertEqual(self.one("SELECT COUNT(*) FROM post_instrument"), 2)
        self.assertEqual(self.one("SELECT COUNT(*) FROM post_genre"), 1)

    def test_post_without_instrument_stays_on_form(self):
        response = self.make_post(instruments=[])
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"at least one instrument", self.text(response))
        self.assertEqual(self.one("SELECT COUNT(*) FROM post"), 0)

    def test_post_without_county_stays_on_form(self):
        response = self.client.post("/posts", data={
            "title": "Hi", "description": "Text", "county_id": "", "instrument_ids": [self.drums]})
        self.assertEqual(response.status_code, 400)

    def test_unknown_post_is_404(self):
        self.assertEqual(self.client.get("/posts/9999").status_code, 404)

    def test_posts_newest_first_and_filters(self):
        self.make_post("First post", county=self.dublin, instruments=[self.drums])
        self.make_post("Second post", county=self.cork, instruments=[self.bass])
        page = self.client.get("/posts").data
        self.assertLess(page.index(b"Second post"), page.index(b"First post"))
        by_instrument = self.client.get(f"/posts?instrument={self.bass}").data
        self.assertIn(b"Second post", by_instrument)
        self.assertNotIn(b"First post", by_instrument)

    def test_comments_oldest_first(self):
        location = self.make_post().headers["Location"]
        self.client.post(location + "/comments", data={"body": "First comment"})
        self.client.post(location + "/comments", data={"body": "Second comment"})
        page = self.client.get(location).data
        self.assertLess(page.index(b"First comment"), page.index(b"Second comment"))

    def test_empty_comment_stays_on_page(self):
        location = self.make_post().headers["Location"]
        response = self.client.post(location + "/comments", data={"body": "   "})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Your comment can&#39;t be empty.", self.text(response))

    def test_too_long_comment_has_its_own_message(self):
        location = self.make_post().headers["Location"]
        response = self.client.post(location + "/comments", data={"body": "c" * 1501})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Your comment is too long", self.text(response))

    def test_missing_title_and_description_have_their_own_messages(self):
        no_title = self.client.post("/posts", data={
            "title": "", "description": "Text", "county_id": self.dublin, "instrument_ids": [self.drums]})
        self.assertIn(b"Please give your post a title.", self.text(no_title))
        no_description = self.client.post("/posts", data={
            "title": "Hi", "description": "", "county_id": self.dublin, "instrument_ids": [self.drums]})
        self.assertIn(b"Please write a description for your post.", self.text(no_description))

    def test_every_missing_field_is_shown_under_its_own_box(self):
        response = self.client.post("/posts", data={"title": "", "description": "", "county_id": ""})
        self.assertEqual(response.status_code, 400)
        page = response.data
        self.assertIn(b'id="title-error"', page)
        self.assertIn(b'id="description-error"', page)
        self.assertIn(b'id="county_id-error"', page)
        self.assertIn(b'id="instrument_ids-error"', page)
        self.assertIn(b"Please give your post a <strong>title</strong>.", page)
        self.assertIn(b"Please fix 4 problems", page)

    def test_register_shows_all_problems_at_once(self):
        response = self.client.post("/register", data={"username": "a b", "email": "", "password": "x"})
        self.assertEqual(response.status_code, 400)
        for field in [b"username", b"email", b"password", b"county_id", b"age_range", b"instrument_id", b"genre_ids"]:
            self.assertIn(b'id="' + field + b'-error"', response.data)

    def test_comment_on_unknown_post_is_404(self):
        self.assertEqual(self.client.post("/posts/9999/comments", data={"body": "Hi"}).status_code, 404)

    def test_delete_own_post(self):
        location = self.make_post().headers["Location"]
        self.client.post(location + "/delete")
        self.assertEqual(self.client.get(location).status_code, 404)

    def test_delete_someone_elses_post_is_403(self):
        location = self.make_post().headers["Location"]
        self.client.post("/logout")
        self.register("ben")
        self.assertEqual(self.client.post(location + "/delete").status_code, 403)

    def test_post_by_deleted_user_shows_deleted_user(self):
        location = self.make_post().headers["Location"]
        user_id = self.one("SELECT id FROM user")
        self.client.post("/logout")
        db.delete_user(user_id)
        self.register("ben")
        page = self.client.get(location).data
        self.assertIn(b"deleted user", page)

    def test_edited_post_shows_edited(self):
        location = self.make_post().headers["Location"]
        post_id = int(location.rsplit("/", 1)[1])
        db.update_post(post_id, "Changed", "Text", self.dublin, [self.drums], [])
        self.assertIn(b"Edited", self.text(self.client.get(location)))


class AdminLabelTests(AppTestCase):
    def test_admin_shows_admin_label(self):
        self.register("ana")
        conn = db.get_connection()
        conn.execute("UPDATE user SET is_admin = 1 WHERE username = ?", ("ana",))
        conn.commit()
        conn.close()
        user_id = self.one("SELECT id FROM user")
        self.assertIn(b'<span class="pill bg-white text-black">Admin</span>', self.client.get(f"/users/{user_id}").data)


if __name__ == "__main__":
    unittest.main()
