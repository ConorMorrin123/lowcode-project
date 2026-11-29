# Band Finder — Data model

The tables are created by the migration files in `schema/`. This file is the source of truth for what they mean.

## Tables

| Table | What it stores |
|---|---|
| `user` | One account: login details plus the optional profile (bio, photo, genre, age range, years playing, influences, county, commitment) |
| `user_instrument` | One instrument a user plays and their skill level on it |
| `post` | A forum post looking for musicians, in one county, casual or serious |
| `comment` | A reply on a post |
| `county` | The 32 counties of Ireland (fixed list, seeded by `002_seed_counties_and_genres.sql`) |
| `genre` | The genres a user can pick as their main genre (fixed list, seeded by the same file) |

## Relationships

- A **user** has many **user_instrument** rows, many **posts** and many **comments**.
- A **post** belongs to one user and one county, and has many comments.
- A **comment** belongs to one post and one user.
- A **user** may point at one county and one genre (both optional).

## Rules held by the database

| Rule | Where |
|---|---|
| Username: required, unique (ignoring upper/lower case), 3–30 characters | `user.username` (length held by two triggers added in `003_username_length.sql`) |
| Email: required, unique (ignoring case), must contain `@` | `user.email` |
| Age range is one of `under 18`, `18-25`, `26-35`, `36-45`, `46+` | `user.age_range` |
| Years playing is a whole number, 0 or more | `user.years_playing` |
| Commitment is `casual` or `serious` | `user.commitment`, `post.commitment` |
| Post title: required, 1–200 characters; description required | `post` |
| Comment body cannot be empty or only spaces | `comment.body` |
| Skill level is `beginner`, `intermediate`, `advanced` or `professional` | `user_instrument.instrument_skill_level` |
| A user cannot list the same instrument twice (ignoring case) | `UNIQUE (user_id, instrument_name)` |
| County and genre names are unique | `county`, `genre` |

## ON DELETE decisions (made by the project owner)

| Foreign key | Behaviour | Reason |
|---|---|---|
| `post.user_id` → `user` | CASCADE | When an account is deleted, its posts have no owner, so they go too. |
| `comment.user_id` → `user` | CASCADE | Same reason: a deleted user's comments are removed with the account. |
| `user_instrument.user_id` → `user` | CASCADE | Instruments only describe that user, so they are removed with the account. |
| `comment.post_id` → `post` | CASCADE | When a post is deleted its comments are deleted with it, so users can delete their own posts. |
| `user.county_id` → `county` | RESTRICT | A county that is still in use cannot be deleted, so no profile silently loses data. |
| `user.genre_id` → `genre` | RESTRICT | Same reason for genres. |
| `post.county_id` → `county` | RESTRICT | A post must always have a county. |
