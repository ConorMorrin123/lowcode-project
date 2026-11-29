"""Band Finder: a Flask web app for finding musicians to play with in Ireland."""
import os
import sqlite3
import uuid
from functools import wraps

from flask import (
    Flask,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from db import get_connection

HERE = os.path.dirname(os.path.abspath(__file__))

AGE_RANGES = ["under 18", "18-25", "26-35", "36-45", "46+"]
COMMITMENTS = ["casual", "serious"]
SKILL_LEVELS = ["beginner", "intermediate", "advanced", "professional"]
PHOTO_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MIN_PASSWORD_LENGTH = 8
MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 30

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["DATABASE"] = os.environ.get("BANDFINDER_DB", os.path.join(HERE, "bandfinder.db"))
app.config["UPLOAD_FOLDER"] = os.path.join(HERE, "static", "uploads")
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

if not app.config["SECRET_KEY"]:
    raise RuntimeError("Set the SECRET_KEY environment variable before starting Band Finder.")


# ---------- Database helpers ----------

def get_db():
    if "db" not in g:
        g.db = get_connection(app.config["DATABASE"])
    return g.db


@app.teardown_appcontext
def close_db(error):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


FRIENDLY_ERRORS = [
    ("user.username", "That username is already taken."),
    ("username must be 3-30 characters", "Usernames must be 3-30 characters."),
    ("user.email", "An account with that email address already exists."),
    ("user_instrument.user_id, user_instrument.instrument_name", "You have already listed that instrument."),
    ("FOREIGN KEY", "Please choose an option from the list."),
    ("NOT NULL", "Please fill in every required field."),
    ("CHECK", "One of the values is not allowed. Please check the form."),
]


def friendly_message(error):
    text = str(error)
    for clue, message in FRIENDLY_ERRORS:
        if clue in text:
            return message
    return "Those details could not be saved. Please check the form."


def clean(value):
    """Strip spaces and turn an empty answer into None."""
    if value is None:
        return None
    value = value.strip()
    return value or None


def to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def lookups():
    conn = get_db()
    return {
        "counties": conn.execute("SELECT id, county_name FROM county ORDER BY county_name").fetchall(),
        "genres": conn.execute("SELECT id, genre_name FROM genre ORDER BY genre_name").fetchall(),
        "age_ranges": AGE_RANGES,
        "commitments": COMMITMENTS,
        "skill_levels": SKILL_LEVELS,
    }


# ---------- Login helpers ----------

@app.before_request
def load_logged_in_user():
    g.user = None
    user_id = session.get("user_id")
    if user_id is not None:
        g.user = get_db().execute(
            "SELECT id, username FROM user WHERE id = ?", (user_id,)
        ).fetchone()
        if g.user is None:
            session.clear()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            flash("Please log in first.")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


# ---------- Error pages ----------

@app.errorhandler(403)
def forbidden(error):
    return render_template("error.html", code=403, message="You are not allowed to do that."), 403


@app.errorhandler(404)
def not_found(error):
    return render_template("error.html", code=404, message="That page does not exist."), 404


@app.errorhandler(413)
def too_large(error):
    return render_template("error.html", code=413, message="That file is too big. The limit is 2 MB."), 413


# ---------- Landing, register, login, logout ----------

@app.route("/")
def index():
    if g.user is not None:
        return redirect(url_for("posts_list"))
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html", form={})

    username = clean(request.form.get("username"))
    email = clean(request.form.get("email"))
    password = request.form.get("password", "")

    error = None
    if not username or not email or not password:
        error = "Please fill in a username, email and password."
    elif len(username) < MIN_USERNAME_LENGTH or len(username) > MAX_USERNAME_LENGTH:
        error = f"Usernames must be {MIN_USERNAME_LENGTH}-{MAX_USERNAME_LENGTH} characters."
    elif len(password) < MIN_PASSWORD_LENGTH:
        error = f"Passwords must be at least {MIN_PASSWORD_LENGTH} characters."

    if error is None:
        conn = get_db()
        try:
            cursor = conn.execute(
                "INSERT INTO user (username, email, password_hash) VALUES (?, ?, ?)",
                (username, email, generate_password_hash(password)),
            )
            conn.commit()
        except sqlite3.IntegrityError as exc:
            conn.rollback()
            error = friendly_message(exc)

    if error is not None:
        return render_template("register.html", form=request.form, error=error), 400

    session.clear()
    session["user_id"] = cursor.lastrowid
    flash("Welcome to Band Finder! Tell other musicians about yourself.")
    return redirect(url_for("profile_edit"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html", form={})

    username = clean(request.form.get("username")) or ""
    password = request.form.get("password", "")
    user = get_db().execute(
        "SELECT id, password_hash FROM user WHERE username = ?", (username,)
    ).fetchone()

    if user is None or not check_password_hash(user["password_hash"], password):
        return render_template(
            "login.html", form=request.form, error="Incorrect username or password."
        ), 400

    session.clear()
    session["user_id"] = user["id"]
    return redirect(url_for("posts_list"))


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("index"))


# ---------- Musicians and profiles ----------

@app.route("/musicians")
@login_required
def musicians():
    filters = {
        "instrument": clean(request.args.get("instrument")),
        "skill": clean(request.args.get("skill")),
        "genre": to_int(request.args.get("genre")),
        "county": to_int(request.args.get("county")),
        "age_range": clean(request.args.get("age_range")),
        "commitment": clean(request.args.get("commitment")),
    }
    f = filters
    rows = get_db().execute(
        """
        SELECT u.id, u.username, u.photo, u.age_range, u.commitment, u.years_playing,
               c.county_name, gn.genre_name,
               (SELECT GROUP_CONCAT(ui.instrument_name || ' (' || ui.instrument_skill_level || ')', ', ')
                  FROM user_instrument ui WHERE ui.user_id = u.id) AS instruments
          FROM user u
          LEFT JOIN county c ON c.id = u.county_id
          LEFT JOIN genre gn ON gn.id = u.genre_id
         WHERE (? IS NULL OR u.county_id = ?)
           AND (? IS NULL OR u.genre_id = ?)
           AND (? IS NULL OR u.age_range = ?)
           AND (? IS NULL OR u.commitment = ?)
           AND ((? IS NULL AND ? IS NULL)
                OR EXISTS (SELECT 1 FROM user_instrument ui
                            WHERE ui.user_id = u.id
                              AND (? IS NULL OR ui.instrument_name LIKE '%' || ? || '%')
                              AND (? IS NULL OR ui.instrument_skill_level = ?)))
         ORDER BY u.username
        """,
        (
            f["county"], f["county"],
            f["genre"], f["genre"],
            f["age_range"], f["age_range"],
            f["commitment"], f["commitment"],
            f["instrument"], f["skill"],
            f["instrument"], f["instrument"],
            f["skill"], f["skill"],
        ),
    ).fetchall()
    return render_template("musicians.html", musicians=rows, filters=filters, **lookups())


@app.route("/users/<int:user_id>")
@login_required
def user_profile(user_id):
    conn = get_db()
    user = conn.execute(
        """
        SELECT u.*, c.county_name, gn.genre_name
          FROM user u
          LEFT JOIN county c ON c.id = u.county_id
          LEFT JOIN genre gn ON gn.id = u.genre_id
         WHERE u.id = ?
        """,
        (user_id,),
    ).fetchone()
    if user is None:
        abort(404)
    instruments = conn.execute(
        "SELECT * FROM user_instrument WHERE user_id = ? ORDER BY instrument_name", (user_id,)
    ).fetchall()
    posts = conn.execute(
        """
        SELECT p.id, p.title, p.commitment, p.created_at, c.county_name
          FROM post p JOIN county c ON c.id = p.county_id
         WHERE p.user_id = ?
         ORDER BY p.created_at DESC, p.id DESC
        """,
        (user_id,),
    ).fetchall()
    return render_template("user.html", profile=user, instruments=instruments, posts=posts)


def render_profile_edit(error=None, form=None, status=200):
    conn = get_db()
    user = conn.execute("SELECT * FROM user WHERE id = ?", (g.user["id"],)).fetchone()
    instruments = conn.execute(
        "SELECT * FROM user_instrument WHERE user_id = ? ORDER BY instrument_name", (g.user["id"],)
    ).fetchall()
    return render_template(
        "profile_edit.html",
        user=user,
        form=form if form is not None else user,
        instruments=instruments,
        error=error,
        **lookups(),
    ), status


def photo_extension(file):
    if "." not in file.filename:
        return None
    extension = file.filename.rsplit(".", 1)[1].lower()
    if extension not in PHOTO_EXTENSIONS or not (file.mimetype or "").startswith("image/"):
        return None
    return extension


@app.route("/profile/edit", methods=["GET", "POST"])
@login_required
def profile_edit():
    if request.method == "GET":
        return render_profile_edit()

    form = request.form
    years_text = clean(form.get("years_playing"))
    years_playing = to_int(years_text)
    if years_text is not None and (years_playing is None or years_playing < 0):
        return render_profile_edit("Years playing must be a whole number, 0 or more.", form, 400)

    photo = request.files.get("photo")
    new_photo_name = None
    if photo is not None and photo.filename:
        extension = photo_extension(photo)
        if extension is None:
            return render_profile_edit("Photos must be PNG, JPG, GIF or WEBP images.", form, 400)
        new_photo_name = f"{uuid.uuid4().hex}.{extension}"
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        photo.save(os.path.join(app.config["UPLOAD_FOLDER"], new_photo_name))

    conn = get_db()
    old_photo = conn.execute("SELECT photo FROM user WHERE id = ?", (g.user["id"],)).fetchone()["photo"]
    try:
        conn.execute(
            """
            UPDATE user
               SET bio = ?, genre_id = ?, age_range = ?, years_playing = ?,
                   influences = ?, county_id = ?, commitment = ?, photo = ?
             WHERE id = ?
            """,
            (
                clean(form.get("bio")),
                to_int(form.get("genre_id")),
                clean(form.get("age_range")),
                years_playing,
                clean(form.get("influences")),
                to_int(form.get("county_id")),
                clean(form.get("commitment")),
                new_photo_name or old_photo,
                g.user["id"],
            ),
        )
        conn.commit()
    except sqlite3.IntegrityError as exc:
        conn.rollback()
        if new_photo_name:
            remove_photo(new_photo_name)
        return render_profile_edit(friendly_message(exc), form, 400)

    if new_photo_name and old_photo:
        remove_photo(old_photo)
    flash("Your profile has been saved.")
    return redirect(url_for("user_profile", user_id=g.user["id"]))


def remove_photo(name):
    path = os.path.join(app.config["UPLOAD_FOLDER"], name)
    if os.path.isfile(path):
        os.remove(path)


@app.route("/profile/instruments", methods=["POST"])
@login_required
def instrument_add():
    conn = get_db()
    try:
        conn.execute(
            """
            INSERT INTO user_instrument (user_id, instrument_name, instrument_skill_level)
            VALUES (?, ?, ?)
            """,
            (
                g.user["id"],
                clean(request.form.get("instrument_name")),
                clean(request.form.get("instrument_skill_level")),
            ),
        )
        conn.commit()
        flash("Instrument added.")
    except sqlite3.IntegrityError as exc:
        conn.rollback()
        flash(friendly_message(exc))
    return redirect(url_for("profile_edit"))


@app.route("/profile/instruments/<int:instrument_id>/delete", methods=["POST"])
@login_required
def instrument_delete(instrument_id):
    conn = get_db()
    cursor = conn.execute(
        "DELETE FROM user_instrument WHERE id = ? AND user_id = ?", (instrument_id, g.user["id"])
    )
    conn.commit()
    if cursor.rowcount == 0:
        abort(404)
    flash("Instrument removed.")
    return redirect(url_for("profile_edit"))


# ---------- Posts and comments ----------

@app.route("/posts", methods=["GET"])
@login_required
def posts_list():
    filters = {
        "county": to_int(request.args.get("county")),
        "commitment": clean(request.args.get("commitment")),
    }
    rows = get_db().execute(
        """
        SELECT p.id, p.title, p.description, p.commitment, p.created_at,
               u.id AS user_id, u.username, c.county_name,
               (SELECT COUNT(*) FROM comment cm WHERE cm.post_id = p.id) AS comment_count
          FROM post p
          JOIN user u ON u.id = p.user_id
          JOIN county c ON c.id = p.county_id
         WHERE (? IS NULL OR p.county_id = ?)
           AND (? IS NULL OR p.commitment = ?)
         ORDER BY p.created_at DESC, p.id DESC
        """,
        (filters["county"], filters["county"], filters["commitment"], filters["commitment"]),
    ).fetchall()
    return render_template("posts.html", posts=rows, filters=filters, **lookups())


@app.route("/posts/new")
@login_required
def post_new():
    return render_template("post_new.html", form={}, **lookups())


@app.route("/posts", methods=["POST"])
@login_required
def post_create():
    form = request.form
    title = clean(form.get("title"))
    description = clean(form.get("description"))

    error = None
    if not title or not description:
        error = "Please give your post a title and a description."
    elif len(title) > 200:
        error = "Titles can be at most 200 characters."

    if error is None:
        conn = get_db()
        try:
            cursor = conn.execute(
                """
                INSERT INTO post (user_id, title, description, county_id, commitment)
                VALUES (?, ?, ?, ?, ?)
                """,
                (g.user["id"], title, description, to_int(form.get("county_id")), clean(form.get("commitment"))),
            )
            conn.commit()
        except sqlite3.IntegrityError as exc:
            conn.rollback()
            error = friendly_message(exc)

    if error is not None:
        return render_template("post_new.html", form=form, error=error, **lookups()), 400

    flash("Your post is live.")
    return redirect(url_for("post_detail", post_id=cursor.lastrowid))


def find_post(post_id):
    return get_db().execute(
        """
        SELECT p.*, u.username, c.county_name
          FROM post p
          JOIN user u ON u.id = p.user_id
          JOIN county c ON c.id = p.county_id
         WHERE p.id = ?
        """,
        (post_id,),
    ).fetchone()


def render_post(post, error=None, body="", status=200):
    comments = get_db().execute(
        """
        SELECT cm.id, cm.body, cm.created_at, u.id AS user_id, u.username
          FROM comment cm JOIN user u ON u.id = cm.user_id
         WHERE cm.post_id = ?
         ORDER BY cm.created_at ASC, cm.id ASC
        """,
        (post["id"],),
    ).fetchall()
    return render_template("post.html", post=post, comments=comments, error=error, body=body), status


@app.route("/posts/<int:post_id>")
@login_required
def post_detail(post_id):
    post = find_post(post_id)
    if post is None:
        abort(404)
    return render_post(post)


@app.route("/posts/<int:post_id>/comments", methods=["POST"])
@login_required
def comment_add(post_id):
    post = find_post(post_id)
    if post is None:
        abort(404)
    body = request.form.get("body", "")
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO comment (post_id, user_id, body) VALUES (?, ?, ?)",
            (post_id, g.user["id"], body.strip()),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        return render_post(post, "Your comment cannot be empty.", body, 400)
    return redirect(url_for("post_detail", post_id=post_id))


@app.route("/posts/<int:post_id>/delete", methods=["POST"])
@login_required
def post_delete(post_id):
    conn = get_db()
    post = conn.execute("SELECT id, user_id FROM post WHERE id = ?", (post_id,)).fetchone()
    if post is None:
        abort(404)
    if post["user_id"] != g.user["id"]:
        abort(403)
    conn.execute("DELETE FROM post WHERE id = ?", (post_id,))
    conn.commit()
    flash("Your post has been deleted.")
    return redirect(url_for("posts_list"))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
