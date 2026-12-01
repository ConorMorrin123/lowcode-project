# Band Finder

The app uses the database `bandfinder2.db` in the project's top folder, built from the migrations in `schema2/`.
To use a different database file, set the `DATABASE_PATH` environment variable.

Run these from the `bandfinder` folder (Windows PowerShell).

1. Install Flask: `pip install -r requirements.txt`
2. Create or update the database: `python ../tools/migrate.py ../bandfinder2.db --schema ../schema2`
3. Set a secret key: `$env:SECRET_KEY = "any-long-random-text"`
4. Start the app: `python app.py`, then open http://127.0.0.1:5000

Run the tests: `python -m unittest discover tests` (or `pytest`). The tests use temporary databases, never `bandfinder2.db`.

The old files in `bandfinder/schema/` and `bandfinder/bandfinder.db` belong to the first design and are no longer used.
