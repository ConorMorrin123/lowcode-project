# Band Finder

Run these from the `bandfinder` folder (Windows PowerShell).

1. Install Flask: `pip install -r requirements.txt`
2. Create the database: `python ../tools/migrate.py bandfinder.db`
3. Set a secret key: `$env:SECRET_KEY = "any-long-random-text"`
4. Start the app: `python app.py`, then open http://127.0.0.1:5000

Run the tests: `python -m unittest discover tests` (or `pytest`).
