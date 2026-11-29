"""The one place where Band Finder opens the database."""
import sqlite3


def get_connection(db_path):
    """Open the database with foreign keys switched on and rows readable by column name."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
