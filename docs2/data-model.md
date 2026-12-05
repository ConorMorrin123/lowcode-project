# Data model: Band Finder

> Write this BEFORE you ask an AI to generate a schema, and commit it first.
> Prompt 01 (`prompts/01-interview-me.md`) helps you draft it. You then correct it.
> Anything marked "(GUESS: please check)" was not decided in the interview. Check it, then delete the mark.

## The app in one sentence

Musicians in Ireland (18+) use it to build a profile showing what they play, how well, and where they are, and to post on a forum and filter to find similar players to play with.

## Entities (the things the app stores)

| Entity | One row means... |
|---|---|
| user | one person's account and musician profile (admins are normal users with the admin switch on) |
| county | one of the 32 counties on the island of Ireland (fixed list) |
| instrument | one instrument on the fixed list, for example Guitar (only an admin adds new ones) |
| genre | one genre on the fixed list, for example Rock (only an admin adds new ones) |
| user_instrument | one instrument that one user plays, with their playing level on it |
| user_genre | one genre that one user plays |
| post | one forum post looking for musicians |
| post_instrument | one instrument that one post is looking for |
| post_genre | one genre that one post is about |
| comment | one reply on a post |

The four "linking" tables (user_instrument, user_genre, post_instrument, post_genre) exist because a user can play many instruments and genres, and a post can ask for many instruments and genres.

## Fields

### user

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| username | TEXT | yes | NOT NULL, UNIQUE (upper/lower case count as the same), CHECK 3–30 characters, one word with no spaces | drummer_dave |
| email | TEXT | yes | NOT NULL, UNIQUE (upper/lower case count as the same) | dave@example.com |
| password_hash | TEXT | yes | NOT NULL. The password is stored scrambled, never as plain text | (scrambled text) |
| is_admin | INTEGER | yes | NOT NULL, CHECK 0 (no) or 1 (yes), default 0. Admins show "(admin)" beside their username | 0 |
| county_id | INTEGER | yes | NOT NULL, FOREIGN KEY to county(id) | 10 |
| age_range | TEXT | yes | NOT NULL, CHECK one of `18-25`, `26-35`, `36-45`, `46+` (18+ only) | 18-25 |
| years_playing | INTEGER | no | CHECK 0 to 80 | 6 |
| bio | TEXT | no | CHECK up to 1,000 characters | I've played in two covers bands… |
| photo | TEXT | no | the file name of the profile picture | 3f9a1c.png |
| influences | TEXT | no | CHECK 1-500 characters | Radiohead, The Cure |

The user must also pick **at least one instrument** and **at least one genre**. The app checks this on the sign-up form, because the database can't easily require rows in another table.

### county

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 10 |
| county_name | TEXT | yes | NOT NULL, UNIQUE. All 32 counties on the island of Ireland, filled in once and never changed. | Dublin |

### instrument

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 3 |
| instrument_name | TEXT | yes | NOT NULL, UNIQUE (upper/lower case count as the same). Having same names with lower/upper case could allow for potential fraud impersinator accounts. | Drums |

### genre

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 7 |
| genre_name | TEXT | yes | NOT NULL, UNIQUE (upper/lower case count as the same) Dont see a rason not to have upper/lower case. | Rock |

### user_instrument

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| user_id | INTEGER | yes | NOT NULL, FOREIGN KEY to user(id) | 1 |
| instrument_id | INTEGER | yes | NOT NULL, FOREIGN KEY to instrument(id) | 3 |
| skill_level | TEXT | yes | NOT NULL, CHECK one of `beginner`, `intermediate`, `advanced`, `professional` | advanced |

UNIQUE (user_id, instrument_id): a user can list each instrument only once.

### user_genre

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| user_id | INTEGER | yes | NOT NULL, FOREIGN KEY to user(id) | 1 |
| genre_id | INTEGER | yes | NOT NULL, FOREIGN KEY to genre(id) | 7 |

UNIQUE (user_id, genre_id): a user can pick each genre only once.

### post

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| user_id | INTEGER | yes when posted, then can become empty | FOREIGN KEY to user(id). Allows NULL, so the post can stay as "deleted user" | 1 |
| title | TEXT | yes | NOT NULL, CHECK 1–200 characters | Drummer wanted for indie band |
| description | TEXT | yes | NOT NULL, CHECK up to 5,000 characters, not blank | We gig around Dublin most weekends… |
| county_id | INTEGER | yes | NOT NULL, FOREIGN KEY to county(id) | 10 |
| created_at | TEXT | yes | NOT NULL, filled in automatically with the date and time (`YYYY-MM-DD HH:MM:SS`) | 2026-11-30 14:05:00 |
| updated_at | TEXT | no | empty until the post is edited, then the date and time of the last edit, shown as "(edited)" | 2026-11-30 16:20:00 |

The post must ask for **at least one instrument**. The app checks this when the post is created. Genres are optional.

### post_instrument

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| post_id | INTEGER | yes | NOT NULL, FOREIGN KEY to post(id) | 1 |
| instrument_id | INTEGER | yes | NOT NULL, FOREIGN KEY to instrument(id) | 3 |

UNIQUE (post_id, instrument_id): a post can ask for each instrument only once.

### post_genre

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| post_id | INTEGER | yes | NOT NULL, FOREIGN KEY to post(id) | 1 |
| genre_id | INTEGER | yes | NOT NULL, FOREIGN KEY to genre(id) | 7 |

UNIQUE (post_id, genre_id): a post can list each genre only once.

### comment

| Field | Type | Required? | Rules (constraints) | Example |
|---|---|---|---|---|
| id | INTEGER | yes | PRIMARY KEY | 1 |
| post_id | INTEGER | yes | NOT NULL, FOREIGN KEY to post(id) | 1 |
| user_id | INTEGER | yes when written, then can become empty | FOREIGN KEY to user(id). Allows NULL, so the comment can stay as "deleted user" | 2 |
| body | TEXT | yes | NOT NULL, CHECK up to 1,500 characters, not blank | I'm a drummer in Swords, interested! |
| created_at | TEXT | yes | NOT NULL, filled in automatically | 2026-11-30 15:00:00 |
| updated_at | TEXT | no | empty until the comment is edited, then shown as "(edited)" | 2026-11-30 15:10:00 |

Tip: SQLite has no date type. Store dates as TEXT in the form `YYYY-MM-DD` so they sort and compare correctly.

## Relationships

- One **county** has many **users**. Each user lives in exactly one county.
- One **county** has many **posts**. Each post is in exactly one county.
- A **user** plays many **instruments**, and an instrument is played by many users (many-to-many, through **user_instrument**, which also holds the playing level).
- A **user** plays many **genres**, and a genre is played by many users (many-to-many, through **user_genre**).
- One **user** writes many **posts**. Each post was written by one user, or by "deleted user" once that account is gone.
- A **post** asks for many **instruments**, and an instrument can be asked for by many posts (many-to-many, through **post_instrument**).
- A **post** has many **genres**, and a genre can be on many posts (many-to-many, through **post_genre**).
- One **post** has many **comments**. Each comment belongs to exactly one post.
- One **user** writes many **comments**. Each comment was written by one user, or by "deleted user" once that account is gone.

## The delete rules (my decisions, with my reasons)

What each choice means:

- **RESTRICT**: block the delete. The parent stays until its children are dealt with.
- **CASCADE**: delete the children too, silently.
- **SET NULL**: keep the children but empty their link (the link column must then allow NULL).

| If someone deletes a... | That still has... | I chose | Because |
|---|---|---|---|
| user | posts | SET NULL | I want their posts and comments stay, shown as written by "deleted user". |
| user | comments | SET NULL | I want their posts and comments stay, shown as written by "deleted user". |
| user | instrument picks (user_instrument) | CASCADE | A deleted user's instrument and genre picks describe a person who is gone. keeping them would only clutter the filter options. |
| user | genre picks (user_genre) | CASCADE | Same reason as instrument picks. |
| post | comments | CASCADE | Comments are replies to the post, so without the post they make no sense. |
| post | instruments wanted and genres (post_instrument, post_genre) | CASCADE | These only describe that one post. |
| instrument | user picks or post picks using it | RESTRICT | Nobody's profile or post should change without them knowing. |
| genre | user picks or post picks using it | RESTRICT | Same as instrument, nobody's profile or post should change without them knowing. |
| county | users or posts in it | RESTRICT | The county's should never be deleted. They will never change. |

## Diagram

GitHub draws this as a picture when you view the file.

```mermaid
erDiagram
    COUNTY ||--o{ USER : "home of"
    COUNTY ||--o{ POST : "location of"
    USER |o--o{ POST : "writes"
    USER |o--o{ COMMENT : "writes"
    POST ||--o{ COMMENT : "has"
    USER ||--o{ USER_INSTRUMENT : "plays"
    INSTRUMENT ||--o{ USER_INSTRUMENT : "played by"
    USER ||--o{ USER_GENRE : "likes"
    GENRE ||--o{ USER_GENRE : "liked by"
    POST ||--o{ POST_INSTRUMENT : "wants"
    INSTRUMENT ||--o{ POST_INSTRUMENT : "wanted in"
    POST ||--o{ POST_GENRE : "tagged"
    GENRE ||--o{ POST_GENRE : "tags"

    USER {
        int id PK
        text username "UNIQUE, 3-30, no spaces"
        text email "UNIQUE"
        text password_hash
        int is_admin "0 or 1"
        int county_id FK
        text age_range "18-25 | 26-35 | 36-45 | 46+"
        int years_playing "0-80, optional"
        text bio "up to 1000, optional"
        text photo "optional"
        text influences "optional"
    }
    COUNTY {
        int id PK
        text county_name "UNIQUE"
    }
    INSTRUMENT {
        int id PK
        text instrument_name "UNIQUE"
    }
    GENRE {
        int id PK
        text genre_name "UNIQUE"
    }
    USER_INSTRUMENT {
        int id PK
        int user_id FK
        int instrument_id FK
        text skill_level "beginner | intermediate | advanced | professional"
    }
    USER_GENRE {
        int id PK
        int user_id FK
        int genre_id FK
    }
    POST {
        int id PK
        int user_id FK "empty if user deleted"
        text title "1-200"
        text description "up to 5000"
        int county_id FK
        text created_at
        text updated_at "optional"
    }
    POST_INSTRUMENT {
        int id PK
        int post_id FK
        int instrument_id FK
    }
    POST_GENRE {
        int id PK
        int post_id FK
        int genre_id FK
    }
    COMMENT {
        int id PK
        int post_id FK
        int user_id FK "empty if user deleted"
        text body "up to 1500"
        text created_at
        text updated_at "optional"
    }
```

## Health check review (`tools/check_db.py`)

My answers to the warnings (⚠) from the health check on `bandfinder2.db`, 2026-12-01. No changes to the database were needed.

| Table | Warning | My answer |
|---|---|---|
| comment | No UNIQUE rule | Each row does not have to be unique. |
| comment | `post_id` → post ON DELETE CASCADE | Yes, deleting a post should delete its comments. The comments would be useless without context. |
| county | No CHECK rule | The county option is from a fixed list. |
| genre | No CHECK rule | There is a fixed list of genres but admins can add or remove different genres. |
| instrument | No CHECK rule | Same again, there is a fixed list of instruments but admins can add or remove different instruments. |
| post | No UNIQUE rule | Title and description can be duplicate. That is up to the user creating the post. |
| post_genre | No CHECK rule | Genres can be added/removed by admin so it's not fixed. Genre is optional for the user to choose in their post, they could be looking for an overall instrument player. Filters are only there to narrow your search. |
| post_genre | `post_id` → post ON DELETE CASCADE | Yes, post genres should be deleted after a post is deleted. Having loose genres could affect other users' search results. |
| post_instrument | No CHECK rule | The same principles as the genres table apply. |
| post_instrument | `post_id` → post ON DELETE CASCADE | The same principles as the genres table apply: post instruments should be deleted after a post is deleted. |
| user_genre | `user_id` → user ON DELETE CASCADE | Yes, my decision. See the delete rules table above. |
| user_instrument | `user_id` → user ON DELETE CASCADE | Yes, my decision. See the delete rules table above. |

## What I changed after testing

Fill this in as you go. It is great material for the "design decisions" section of your CA2 write-up.

| Date | What I changed | Why (what testing showed me) |
|---|---|---|
| 2026-11-30 | Removed the `commitment` field from the **user** table (`schema2/002_remove_user_commitment.sql`). Posts still have their own `commitment` field. | I dont think this information is necessary. People can give false hope to other users about their commitment. Everyone would enter that they are serious rather than casual. |
| 2026-12-01 | Usernames must be one word with no spaces, for example `john_doe` (`schema2/004_username_no_spaces.sql`). The test account "John Doe" and its post were deleted first. | When testing, I created a user with the username 'John Doe'. I think usernames should be one string words, no blank spaces should be included. |
| 2026-12-01 | Removed the `commitment` field from the **post** table as well (`schema2/005_remove_post_commitment.sql`). The post form, the posts filter and the post pages no longer show it. | I asked before to remove the commitment field. It got changed in the profile section but when you are creating a post it is still there. Same reason as before: people can give false hope to other users about their commitment. |
| 2026-12-01 | Every error message is now specific to the mistake, for example 'No account was found with that username.', 'That password is incorrect.', 'Your password is too short. It must be at least 8 characters.' and 'Your username is too long. It can be at most 30 characters.' Login no longer uses one shared 'Incorrect username or password' message. (App change in `bandfinder/app.py`; the database rules are unchanged.) | I am going to change this to have different error messages. Errors need to be understandable for all levels of users. I want all error handling messages to be unique to what the error is. |
| 2026-12-05 | Changed the colour scheme to an **Irish** one (app change in the templates, mainly `bandfinder/templates/base.html`; the database is unchanged). The bright Spotify green became the green of the Irish flag (#169B62), the main action buttons are now Irish orange (#FF883E) with dark text, dark mode uses a deep bottle green instead of black, light mode uses a soft cream page, and a thin green, white and orange stripe sits across the top of every page. Also added to `docs2/UI_spec.md`. | I think the green colour and black (in dark mode) make it look too much like Spotify. The design of the page with Spotify like buttons, forums etc are ok. As it is an Irish page, the colour scheme should be more Irish themed. |
| 2026-12-05 | Added a **Help** page (`/help`, `bandfinder/templates/help.html`) with a link in the navigation bar, shown whether you are logged in or not. Its **Accessibility** section explains the keyboard controls (Tab, Shift+Tab, Space to tick a box, Enter to send a form, arrow keys and Esc for drop-down lists) and the other accessibility features (skip link, red error messages, pills with words, Light/Dark switch, screen readers). A short-lived change that made Enter tick a checkbox was **reverted**: Enter still sends the whole form and Space ticks a box, as in every browser. | While tabbing through the sign-up page without a mouse, pressing Enter on a genre clicked Create Account. I was not aware of Space being an option. Enter should stay for submitting the whole page, and a Help page explains the controls so other users know about them too. |
