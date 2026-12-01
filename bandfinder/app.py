"""Band Finder: a Flask web app for finding musicians to play with in Ireland.

All data lives in the SQLite database. Every database access goes through db.py.
"""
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

import db

HERE = os.path.dirname(os.path.abspath(__file__))

AGE_RANGES = ["18-25", "26-35", "36-45", "46+"]
SKILL_LEVELS = ["beginner", "intermediate", "advanced", "professional"]
PHOTO_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MIN_PASSWORD_LENGTH = 8
MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 30

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["UPLOAD_FOLDER"] = os.path.join(HERE, "static", "uploads")
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

if not app.config["SECRET_KEY"]:
    raise RuntimeError("Set the SECRET_KEY environment variable before starting Band Finder.")


# ---------- Helpers ----------

# When the database rejects data, the error text contains one of these clues.
# The first clue that matches decides the message shown on the form.
# Each rule has its own message, so the user knows exactly what to fix.
FRIENDLY_ERRORS = [
    ("UNIQUE constraint failed: user.username", "That username is already taken. Please choose another one."),
    ("UNIQUE constraint failed: user.email", "An account with that email address already exists."),
    ("UNIQUE constraint failed: user_instrument.user_id, user_instrument.instrument_id",
     "You have already listed that instrument."),
    ("username must not contain spaces", "Usernames must be one word, with no spaces."),
    ("length(username)", "Usernames must be between 3 and 30 characters."),
    ("NOT NULL constraint failed: user.username", "Please enter a username."),
    ("NOT NULL constraint failed: user.email", "Please enter your email address."),
    ("NOT NULL constraint failed: user.county_id", "Please choose your county."),
    ("NOT NULL constraint failed: user.age_range", "Please choose your age range."),
    ("NOT NULL constraint failed: user_instrument.instrument_id", "Please choose an instrument."),
    ("NOT NULL constraint failed: user_instrument.skill_level", "Please choose a skill level."),
    ("NOT NULL constraint failed: post.title", "Please give your post a title."),
    ("NOT NULL constraint failed: post.description", "Please write a description for your post."),
    ("NOT NULL constraint failed: post.county_id", "Please choose a county for your post."),
    ("NOT NULL constraint failed: comment.body", "Your comment can't be empty."),
    ("age_range IN", "Please choose an age range from the list (18-25, 26-35, 36-45 or 46+)."),
    ("years_playing", "Years playing must be between 0 and 80."),
    ("length(bio)", "Your bio is too long. It can be at most 1,000 characters."),
    ("length(influences)", "Your influences are too long. They can be at most 500 characters."),
    ("length(title)", "Your title is too long. It can be at most 200 characters."),
    ("length(description)", "Your description is too long. It can be at most 5,000 characters."),
    ("length(body)", "Your comment is too long. It can be at most 1,500 characters."),
    ("skill_level IN", "Please choose a skill level from the list."),
    ("FOREIGN KEY", "One of the options you chose is not on the list. Please choose again."),
]


def friendly_message(error):
    text = str(error)
    for clue, message in FRIENDLY_ERRORS:
        if clue in text:
            return message
    return "Those details could not be saved. Please check the form."


# ---------- Checks that give each mistake its own message ----------
# Each check returns a message describing the first problem it finds, or None if all is well.
# The database still checks everything again when the data is saved.

def check_username(username):
    if not username:
        return "Please enter a username."
    if len(username) < MIN_USERNAME_LENGTH:
        return f"Your username is too short. It must be at least {MIN_USERNAME_LENGTH} characters."
    if len(username) > MAX_USERNAME_LENGTH:
        return f"Your username is too long. It can be at most {MAX_USERNAME_LENGTH} characters."
    if any(character.isspace() for character in username):
        return "Usernames must be one word, with no spaces."
    return None


def check_password(password):
    if not password:
        return "Please enter a password."
    if len(password) < MIN_PASSWORD_LENGTH:
        return f"Your password is too short. It must be at least {MIN_PASSWORD_LENGTH} characters."
    return None


def check_county(county_id, missing_message):
    if county_id is None:
        return missing_message
    if county_id not in [county["id"] for county in db.list_counties()]:
        return "That county is not on the list. Please choose one from the list."
    return None


def check_age_range(age_range):
    if age_range is None:
        return "Please choose your age range."
    if age_range not in AGE_RANGES:
        return "Please choose an age range from the list (18-25, 26-35, 36-45 or 46+)."
    return None


def check_instrument(instrument_id, missing_message):
    if instrument_id is None:
        return missing_message
    if instrument_id not in [instrument["id"] for instrument in db.list_instruments()]:
        return "That instrument is not on the list. Please choose one from the list."
    return None


def check_skill_level(skill_level):
    if skill_level is None:
        return "Please choose a skill level."
    if skill_level not in SKILL_LEVELS:
        return "Please choose a skill level from the list (beginner, intermediate, advanced or professional)."
    return None


def check_genres(genre_ids, required):
    if required and not genre_ids:
        return "Please choose at least one genre."
    known = [genre["id"] for genre in db.list_genres()]
    if any(genre_id not in known for genre_id in genre_ids):
        return "One of the genres you chose is not on the list. Please choose again."
    return None


def check_instruments_wanted(instrument_ids):
    if not instrument_ids:
        return "Please choose at least one instrument you are looking for."
    known = [instrument["id"] for instrument in db.list_instruments()]
    if any(instrument_id not in known for instrument_id in instrument_ids):
        return "One of the instruments you chose is not on the list. Please choose again."
    return None


def check_length(value, limit, too_long_message):
    if value is not None and len(value) > limit:
        return too_long_message
    return None


def first_problem(*messages):
    """The first message that is not None, or None if every check passed."""
    for message in messages:
        if message is not None:
            return message
    return None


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


def id_list(name):
    """All the ticked ids from a group of checkboxes, as whole numbers."""
    ids = []
    for value in request.form.getlist(name):
        number = to_int(value)
        if number is not None and number not in ids:
            ids.append(number)
    return ids


def lookups():
    return {
        "counties": db.list_counties(),
        "instruments": db.list_instruments(),
        "genres": db.list_genres(),
        "age_ranges": AGE_RANGES,
        "skill_levels": SKILL_LEVELS,
    }


# ---------- Login helpers ----------

@app.before_request
def load_logged_in_user():
    g.user = None
    user_id = session.get("user_id")
    if user_id is not None:
        g.user = db.get_user(user_id)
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


def render_register(error=None, status=200):
    return render_template(
        "register.html",
        form=request.form,
        selected_genres=id_list("genre_ids"),
        error=error,
        **lookups(),
    ), status


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_register()

    username = clean(request.form.get("username"))
    email = clean(request.form.get("email"))
    password = request.form.get("password", "")
    instrument_id = to_int(request.form.get("instrument_id"))
    genre_ids = id_list("genre_ids")

    county_id = to_int(request.form.get("county_id"))
    age_range = clean(request.form.get("age_range"))
    skill_level = clean(request.form.get("skill_level"))

    problem = first_problem(
        check_username(username),
        None if email else "Please enter your email address.",
        check_password(password),
        check_county(county_id, "Please choose your county."),
        check_age_range(age_range),
        check_instrument(instrument_id, "Please choose your main instrument."),
        check_skill_level(skill_level),
        check_genres(genre_ids, required=True),
    )
    if problem:
        return render_register(problem, 400)

    try:
        user_id = db.create_user(
            username,
            email,
            generate_password_hash(password),
            county_id,
            age_range,
            instrument_id,
            skill_level,
            genre_ids,
        )
    except sqlite3.IntegrityError as exc:
        return render_register(friendly_message(exc), 400)

    session.clear()
    session["user_id"] = user_id
    flash("Welcome to Band Finder! Tell other musicians more about yourself.")
    return redirect(url_for("profile_edit"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html", form={})

    username = clean(request.form.get("username"))
    password = request.form.get("password", "")

    if not username:
        return render_template("login.html", form=request.form, error="Please enter your username."), 400
    if not password:
        return render_template("login.html", form=request.form, error="Please enter your password."), 400

    user = db.get_user_by_username(username)
    if user is None:
        return render_template(
            "login.html", form=request.form, error="No account was found with that username."
        ), 400
    if not check_password_hash(user["password_hash"], password):
        return render_template(
            "login.html", form=request.form, error="That password is incorrect. Please try again."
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
        "instrument": to_int(request.args.get("instrument")),
        "skill": clean(request.args.get("skill")),
        "genre": to_int(request.args.get("genre")),
        "county": to_int(request.args.get("county")),
        "age_range": clean(request.args.get("age_range")),
    }
    rows = db.list_musicians(
        county_id=filters["county"],
        age_range=filters["age_range"],
        genre_id=filters["genre"],
        instrument_id=filters["instrument"],
        skill_level=filters["skill"],
    )
    return render_template("musicians.html", musicians=rows, filters=filters, **lookups())


@app.route("/users/<int:user_id>")
@login_required
def user_profile(user_id):
    user = db.get_user(user_id)
    if user is None:
        abort(404)
    return render_template(
        "user.html",
        profile=user,
        instruments=db.list_user_instruments(user_id),
        genres=db.list_user_genres(user_id),
        posts=db.list_posts(user_id=user_id),
    )


def render_profile_edit(error=None, form=None, selected_genres=None, status=200):
    user_id = g.user["id"]
    if selected_genres is None:
        selected_genres = [genre["id"] for genre in db.list_user_genres(user_id)]
    return render_template(
        "profile_edit.html",
        user=g.user,
        form=form if form is not None else g.user,
        selected_genres=selected_genres,
        my_instruments=db.list_user_instruments(user_id),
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


def remove_photo(name):
    path = os.path.join(app.config["UPLOAD_FOLDER"], name)
    if os.path.isfile(path):
        os.remove(path)


@app.route("/profile/edit", methods=["GET", "POST"])
@login_required
def profile_edit():
    if request.method == "GET":
        return render_profile_edit()

    form = request.form
    genre_ids = id_list("genre_ids")
    county_id = to_int(form.get("county_id"))
    age_range = clean(form.get("age_range"))
    bio = clean(form.get("bio"))
    influences = clean(form.get("influences"))

    years_text = clean(form.get("years_playing"))
    years_playing = to_int(years_text)
    years_problem = None
    if years_text is not None:
        if years_playing is None:
            years_problem = "Years playing must be a whole number, for example 5."
        elif years_playing < 0:
            years_problem = "Years playing can't be less than 0."
        elif years_playing > 80:
            years_problem = "Years playing can be at most 80."

    problem = first_problem(
        check_county(county_id, "Please choose your county."),
        check_age_range(age_range),
        years_problem,
        check_length(bio, 1000, "Your bio is too long. It can be at most 1,000 characters."),
        check_length(influences, 500, "Your influences are too long. They can be at most 500 characters."),
        check_genres(genre_ids, required=True),
    )
    if problem:
        return render_profile_edit(problem, form, genre_ids, 400)

    photo = request.files.get("photo")
    new_photo_name = None
    if photo is not None and photo.filename:
        extension = photo_extension(photo)
        if extension is None:
            return render_profile_edit(
                "That photo is not a supported image. Please upload a PNG, JPG, GIF or WEBP file.",
                form, genre_ids, 400,
            )
        new_photo_name = f"{uuid.uuid4().hex}.{extension}"
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        photo.save(os.path.join(app.config["UPLOAD_FOLDER"], new_photo_name))

    old_photo = g.user["photo"]
    try:
        db.update_user_profile(
            g.user["id"],
            county_id=county_id,
            age_range=age_range,
            years_playing=years_playing,
            bio=bio,
            photo=new_photo_name or old_photo,
            influences=influences,
            genre_ids=genre_ids,
        )
    except sqlite3.IntegrityError as exc:
        if new_photo_name:
            remove_photo(new_photo_name)
        return render_profile_edit(friendly_message(exc), form, genre_ids, 400)

    if new_photo_name and old_photo:
        remove_photo(old_photo)
    flash("Your profile has been saved.")
    return redirect(url_for("user_profile", user_id=g.user["id"]))


@app.route("/profile/instruments", methods=["POST"])
@login_required
def instrument_add():
    instrument_id = to_int(request.form.get("instrument_id"))
    skill_level = clean(request.form.get("skill_level"))
    problem = first_problem(
        check_instrument(instrument_id, "Please choose an instrument to add."),
        check_skill_level(skill_level),
    )
    if problem:
        flash(problem)
        return redirect(url_for("profile_edit"))
    try:
        db.add_user_instrument(g.user["id"], instrument_id, skill_level)
        flash("Instrument added.")
    except sqlite3.IntegrityError as exc:
        flash(friendly_message(exc))
    return redirect(url_for("profile_edit"))


@app.route("/profile/instruments/<int:instrument_id>/delete", methods=["POST"])
@login_required
def instrument_delete(instrument_id):
    mine = [row["id"] for row in db.list_user_instruments(g.user["id"])]
    if instrument_id not in mine:
        abort(404)
    if len(mine) == 1:
        flash("You must keep at least one instrument on your profile.")
        return redirect(url_for("profile_edit"))
    db.delete_user_instrument(instrument_id, g.user["id"])
    flash("Instrument removed.")
    return redirect(url_for("profile_edit"))


# ---------- Posts and comments ----------

@app.route("/posts", methods=["GET"])
@login_required
def posts_list():
    filters = {
        "county": to_int(request.args.get("county")),
        "instrument": to_int(request.args.get("instrument")),
        "genre": to_int(request.args.get("genre")),
    }
    rows = db.list_posts(
        county_id=filters["county"],
        instrument_id=filters["instrument"],
        genre_id=filters["genre"],
    )
    return render_template("posts.html", posts=rows, filters=filters, **lookups())


def render_post_new(error=None, status=200):
    return render_template(
        "post_new.html",
        form=request.form,
        selected_instruments=id_list("instrument_ids"),
        selected_genres=id_list("genre_ids"),
        error=error,
        **lookups(),
    ), status


@app.route("/posts/new")
@login_required
def post_new():
    return render_post_new()


@app.route("/posts", methods=["POST"])
@login_required
def post_create():
    title = clean(request.form.get("title"))
    description = clean(request.form.get("description"))
    county_id = to_int(request.form.get("county_id"))
    instrument_ids = id_list("instrument_ids")
    genre_ids = id_list("genre_ids")

    problem = first_problem(
        None if title else "Please give your post a title.",
        check_length(title, 200, "Your title is too long. It can be at most 200 characters."),
        None if description else "Please write a description for your post.",
        check_length(description, 5000, "Your description is too long. It can be at most 5,000 characters."),
        check_county(county_id, "Please choose a county for your post."),
        check_instruments_wanted(instrument_ids),
        check_genres(genre_ids, required=False),
    )
    if problem:
        return render_post_new(problem, 400)

    try:
        post_id = db.create_post(
            g.user["id"],
            title,
            description,
            county_id,
            instrument_ids,
            genre_ids,
        )
    except sqlite3.IntegrityError as exc:
        return render_post_new(friendly_message(exc), 400)

    flash("Your post is live.")
    return redirect(url_for("post_detail", post_id=post_id))


def render_post(post, error=None, body="", status=200):
    return render_template(
        "post.html", post=post, comments=db.list_comments(post["id"]), error=error, body=body
    ), status


@app.route("/posts/<int:post_id>")
@login_required
def post_detail(post_id):
    post = db.get_post(post_id)
    if post is None:
        abort(404)
    return render_post(post)


@app.route("/posts/<int:post_id>/comments", methods=["POST"])
@login_required
def comment_add(post_id):
    post = db.get_post(post_id)
    if post is None:
        abort(404)
    body = request.form.get("body", "")
    problem = first_problem(
        None if body.strip() else "Your comment can't be empty.",
        check_length(body.strip(), 1500, "Your comment is too long. It can be at most 1,500 characters."),
    )
    if problem:
        return render_post(post, problem, body, 400)
    try:
        db.create_comment(post_id, g.user["id"], body.strip())
    except sqlite3.IntegrityError as exc:
        return render_post(post, friendly_message(exc), body, 400)
    return redirect(url_for("post_detail", post_id=post_id))


@app.route("/posts/<int:post_id>/delete", methods=["POST"])
@login_required
def post_delete(post_id):
    post = db.get_post(post_id)
    if post is None:
        abort(404)
    if post["user_id"] != g.user["id"]:
        abort(403)
    db.delete_post(post_id)
    flash("Your post has been deleted.")
    return redirect(url_for("posts_list"))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
