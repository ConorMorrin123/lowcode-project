"""Tests that use the web pages the way a visitor would."""
import io
import os
import tempfile
import unittest

from helpers import make_temp_database
import app as bandfinder
from db import get_connection


class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.folder, self.path = make_temp_database()
        self.uploads = tempfile.TemporaryDirectory()
        bandfinder.app.config.update(
            TESTING=True, DATABASE=self.path, UPLOAD_FOLDER=self.uploads.name
        )
        self.client = bandfinder.app.test_client()
        conn = get_connection(self.path)
        self.dublin = conn.execute("SELECT id FROM county WHERE county_name = 'Dublin'").fetchone()["id"]
        self.cork = conn.execute("SELECT id FROM county WHERE county_name = 'Cork'").fetchone()["id"]
        self.rock = conn.execute("SELECT id FROM genre WHERE genre_name = 'Rock'").fetchone()["id"]
        conn.close()

    def tearDown(self):
        self.uploads.cleanup()
        self.folder.cleanup()

    def register(self, username="ana", password="password123", client=None):
        return (client or self.client).post("/register", data={
            "username": username, "email": username + "@example.com", "password": password,
        })

    def make_post(self, title="Drummer wanted", county=None, commitment="casual"):
        return self.client.post("/posts", data={
            "title": title, "description": "Need a drummer for gigs.",
            "county_id": county or self.dublin, "commitment": commitment,
        })

    def query(self, sql, params=()):
        conn = get_connection(self.path)
        rows = conn.execute(sql, params).fetchall()
        conn.close()
        return rows


class LoginTests(AppTestCase):
    def test_landing_page_for_visitors(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Find musicians", response.data)

    def test_landing_redirects_when_logged_in(self):
        self.register()
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].endswith("/posts"))

    def test_register_logs_in_and_goes_to_profile_edit(self):
        response = self.register()
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].endswith("/profile/edit"))

    def test_password_is_hashed(self):
        self.register(password="password123")
        stored = self.query("SELECT password_hash FROM user")[0]["password_hash"]
        self.assertNotEqual(stored, "password123")

    def test_duplicate_username_shows_friendly_message(self):
        self.register("ana")
        other = bandfinder.app.test_client()
        response = other.post("/register", data={
            "username": "ana", "email": "different@example.com", "password": "password123"})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"already taken", response.data)

    def test_duplicate_email_shows_friendly_message(self):
        self.register("ana")
        other = bandfinder.app.test_client()
        response = other.post("/register", data={
            "username": "someone", "email": "ana@example.com", "password": "password123"})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"email address already exists", response.data)

    def test_too_short_username_stays_on_form(self):
        response = self.register("ab")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Usernames must be 3-30 characters", response.data)

    def test_too_long_username_stays_on_form(self):
        response = self.register("a" * 31)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Usernames must be 3-30 characters", response.data)

    def test_short_password_rejected(self):
        response = self.register(password="short")
        self.assertEqual(response.status_code, 400)

    def test_login_and_wrong_password(self):
        self.register()
        self.client.post("/logout")
        bad = self.client.post("/login", data={"username": "ana", "password": "wrong-password"})
        self.assertEqual(bad.status_code, 400)
        self.assertIn(b"Incorrect username or password", bad.data)
        good = self.client.post("/login", data={"username": "ana", "password": "password123"})
        self.assertTrue(good.headers["Location"].endswith("/posts"))

    def test_pages_need_login(self):
        for path in ["/posts", "/musicians", "/posts/new", "/profile/edit", "/users/1"]:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 302, path)
            self.assertIn("/login", response.headers["Location"])

    def test_logout(self):
        self.register()
        response = self.client.post("/logout")
        self.assertTrue(response.headers["Location"].endswith("/"))
        self.assertEqual(self.client.get("/posts").status_code, 302)


class ProfileTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register()

    def test_save_profile(self):
        response = self.client.post("/profile/edit", data={
            "bio": "Bassist", "genre_id": self.rock, "age_range": "18-25", "years_playing": "4",
            "influences": "Radiohead", "county_id": self.dublin, "commitment": "serious",
        })
        self.assertEqual(response.status_code, 302)
        user = self.query("SELECT * FROM user")[0]
        self.assertEqual(user["years_playing"], 4)
        self.assertEqual(user["commitment"], "serious")

    def test_bad_years_playing_stays_on_form(self):
        response = self.client.post("/profile/edit", data={"years_playing": "-3"})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Years playing", response.data)

    def test_bad_age_range_stays_on_form(self):
        response = self.client.post("/profile/edit", data={"age_range": "100+"})
        self.assertEqual(response.status_code, 400)

    def test_unknown_county_stays_on_form(self):
        response = self.client.post("/profile/edit", data={"county_id": "9999"})
        self.assertEqual(response.status_code, 400)

    def test_photo_upload(self):
        response = self.client.post("/profile/edit", data={
            "photo": (io.BytesIO(b"fake image bytes"), "me.png", "image/png"),
        }, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 302)
        photo = self.query("SELECT photo FROM user")[0]["photo"]
        self.assertTrue(os.path.isfile(os.path.join(self.uploads.name, photo)))

    def test_non_image_photo_rejected(self):
        response = self.client.post("/profile/edit", data={
            "photo": (io.BytesIO(b"text"), "notes.txt", "text/plain"),
        }, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)

    def test_unknown_user_is_404(self):
        self.assertEqual(self.client.get("/users/9999").status_code, 404)

    def test_add_and_remove_instrument(self):
        self.client.post("/profile/instruments", data={
            "instrument_name": "Bass", "instrument_skill_level": "advanced"})
        rows = self.query("SELECT id FROM user_instrument")
        self.assertEqual(len(rows), 1)
        response = self.client.post(f"/profile/instruments/{rows[0]['id']}/delete")
        self.assertTrue(response.headers["Location"].endswith("/profile/edit"))
        self.assertEqual(self.query("SELECT id FROM user_instrument"), [])

    def test_duplicate_instrument_shows_message(self):
        data = {"instrument_name": "Bass", "instrument_skill_level": "advanced"}
        self.client.post("/profile/instruments", data=data)
        response = self.client.post("/profile/instruments", data=data, follow_redirects=True)
        self.assertIn(b"already listed", response.data)

    def test_deleting_someone_elses_instrument_is_404(self):
        self.client.post("/profile/instruments", data={
            "instrument_name": "Bass", "instrument_skill_level": "advanced"})
        instrument_id = self.query("SELECT id FROM user_instrument")[0]["id"]
        self.client.post("/logout")
        self.register("ben")
        response = self.client.post(f"/profile/instruments/{instrument_id}/delete")
        self.assertEqual(response.status_code, 404)


class MusicianFilterTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register("ana")
        self.client.post("/profile/edit", data={"county_id": self.dublin, "commitment": "serious"})
        self.client.post("/profile/instruments", data={
            "instrument_name": "Drums", "instrument_skill_level": "advanced"})
        self.client.post("/logout")
        self.register("ben")
        self.client.post("/profile/edit", data={"county_id": self.cork, "commitment": "casual"})
        self.client.post("/logout")
        self.register("cara")

    def test_filter_by_county(self):
        response = self.client.get(f"/musicians?county={self.dublin}")
        self.assertIn(b">ana<", response.data)
        self.assertNotIn(b">ben<", response.data)

    def test_filter_by_commitment(self):
        response = self.client.get("/musicians?commitment=casual")
        self.assertIn(b">ben<", response.data)
        self.assertNotIn(b">ana<", response.data)

    def test_filter_by_instrument_and_skill(self):
        match = self.client.get("/musicians?instrument=drum&skill=advanced")
        self.assertIn(b">ana<", match.data)
        no_match = self.client.get("/musicians?instrument=drum&skill=beginner")
        self.assertNotIn(b">ana<", no_match.data)


class PostTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.register()

    def test_create_post_redirects_to_it(self):
        response = self.make_post()
        self.assertEqual(response.status_code, 302)
        page = self.client.get(response.headers["Location"])
        self.assertIn(b"Drummer wanted", page.data)

    def test_post_without_county_stays_on_form(self):
        response = self.client.post("/posts", data={
            "title": "Hi", "description": "Text", "county_id": "", "commitment": "casual"})
        self.assertEqual(response.status_code, 400)

    def test_post_with_bad_commitment_stays_on_form(self):
        response = self.make_post(commitment="whenever")
        self.assertEqual(response.status_code, 400)

    def test_unknown_post_is_404(self):
        self.assertEqual(self.client.get("/posts/9999").status_code, 404)

    def test_posts_newest_first_and_filters(self):
        self.make_post("First post", county=self.dublin)
        self.make_post("Second post", county=self.cork, commitment="serious")
        page = self.client.get("/posts").data
        self.assertLess(page.index(b"Second post"), page.index(b"First post"))
        filtered = self.client.get("/posts?commitment=serious").data
        self.assertIn(b"Second post", filtered)
        self.assertNotIn(b"First post", filtered)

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
        self.assertIn(b"cannot be empty", response.data)

    def test_comment_on_unknown_post_is_404(self):
        response = self.client.post("/posts/9999/comments", data={"body": "Hi"})
        self.assertEqual(response.status_code, 404)

    def test_delete_own_post(self):
        location = self.make_post().headers["Location"]
        response = self.client.post(location + "/delete")
        self.assertTrue(response.headers["Location"].endswith("/posts"))
        self.assertEqual(self.client.get(location).status_code, 404)

    def test_delete_someone_elses_post_is_403(self):
        location = self.make_post().headers["Location"]
        self.client.post("/logout")
        self.register("ben")
        self.assertEqual(self.client.post(location + "/delete").status_code, 403)

    def test_delete_unknown_post_is_404(self):
        self.assertEqual(self.client.post("/posts/9999/delete").status_code, 404)


if __name__ == "__main__":
    unittest.main()
