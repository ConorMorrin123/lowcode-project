# Band Finder — Specification

## Purpose
I struggle to find real musicians around my level to play with. I find that current Irish-based "musician search" pages are out of date and hard to use. I want to create a web page where a user can make a clear profile that shows their current musical ability, plus a forum where users can post and filter to find the right musicians to get in contact with, whether serious or casual. Filters help people find the right people to connect with.

## Entities
### User
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| username | TEXT | Required, UNIQUE, 3–30 characters |
| email | TEXT | Required, UNIQUE |
| password_hash | TEXT | Required. Only a hashed password is stored, never the real password |
| bio | TEXT | Optional |
| photo | TEXT | Optional. The file name or path of the profile photo |
| genre_id | INTEGER | Optional, FOREIGN KEY |
| age_range | TEXT | Optional, CHECK one of: `under 18`, `18-25`, `26-35`, `36-45`, `46+` |
| years_playing | INTEGER | Optional, CHECK `>= 0` |
| influences | TEXT | Optional. Free text, for example "Radiohead, The Cure" |
| county_id | INTEGER | Optional, FOREIGN KEY |
| commitment | TEXT | Optional, CHECK one of: `casual`, `serious` |

### Post
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| user_id | INTEGER | Required, FOREIGN KEY |
| title | TEXT | Required, max 200 characters |
| description | TEXT | Required |
| county_id | INTEGER | Required, FOREIGN KEY |
| commitment | TEXT | Required, CHECK one of: `casual`, `serious` |
| created_at | TEXT | Required, defaults to the current date and time |

### Comment
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| post_id | INTEGER | Required, FOREIGN KEY |
| user_id | INTEGER | Required, FOREIGN KEY |
| body | TEXT | Required, cannot be empty |
| created_at | TEXT | Required, defaults to the current date and time |

### County
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| county_name | TEXT | Required, UNIQUE |

### Genre
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| genre_name | TEXT | Required, UNIQUE |

### User Instrument
| Field | Type | Rules |
|---|---|---|
| id | INTEGER | Primary key, AUTOINCREMENT |
| user_id | INTEGER | Required, FOREIGN KEY |
| instrument_name | TEXT | Required |
| instrument_skill_level | TEXT | Required, CHECK one of: `beginner`, `intermediate`, `advanced`, `professional` |

The same user cannot list the same instrument twice: UNIQUE.

## Routes
| Method | Path | Login needed? | Does |
|---|---|---|---|
| GET | / | No | Landing page. Redirects to /posts if already logged in |
| GET | /register | No | Show the sign-up form |
| POST | /register | No | Create a user, log them in, redirect to /profile/edit |
| GET | /login | No | Show the login form |
| POST | /login | No | Check username and password, redirect to /posts |
| POST | /logout | Yes | Log out, redirect to / |
| GET | /musicians | Yes | List musicians. Filters: instrument, skill level, genre, county, age range, commitment |
| GET | /users/<id> | Yes | Show one user's profile, instruments and posts. 404 if not found |
| GET | /profile/edit | Yes | Form to edit your own profile |
| POST | /profile/edit | Yes | Save your profile, redirect to /users/<your id> |
| POST | /profile/instruments | Yes | Add an instrument and skill level to your profile, redirect back |
| POST | /profile/instruments/<id>/delete | Yes | Remove one of your instruments, redirect back. 404 if it is not yours |
| GET | /posts | Yes | List all posts, newest first. Filters: county, commitment |
| GET | /posts/new | Yes | Form to create a post |
| POST | /posts | Yes | Create a post, redirect to /posts/<id> |
| GET | /posts/<id> | Yes | Show one post and its comments, oldest comment first. 404 if not found |
| POST | /posts/<id>/comments | Yes | Add a comment, redirect back to /posts/<id> |
| POST | /posts/<id>/delete | Yes | Delete your own post, redirect to /posts. 404 if not found, 403 if not yours |

## Technical constraints
- Python 3.11+, Flask 3.x
- SQLite via the standard library `sqlite3` (no ORM)
- Every connection runs 'PRAGMA foreign_keys = ON'
- Jinja2 templates in 'templates/', with one base template
- Simple login with username and password. Passwords are hashed with Werkzeug, which comes with Flask
- The secret key comes from an environment variable, never from the code
- No JavaScript framework

## Out of scope (for now)
Private messaging, email notifications, an API (Spotify, Soundcloud etc.)
