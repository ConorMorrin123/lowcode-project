"""Shared set-up for the tests: a fresh temporary database for every test.

The real bandfinder2.db is never touched: each test points DATABASE_PATH
at its own temporary file, built from the migrations in schema2/.
"""
import os
import secrets
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(HERE)
PROJECT_DIR = os.path.dirname(APP_DIR)
TOOLS_DIR = os.path.join(PROJECT_DIR, "tools")
SCHEMA_DIR = os.path.join(PROJECT_DIR, "schema2")

sys.path.insert(0, APP_DIR)
sys.path.insert(0, TOOLS_DIR)
os.environ.setdefault("SECRET_KEY", secrets.token_hex(16))

from migrate import migrate  # noqa: E402


def make_temp_database():
    """Create a temporary database with every schema2 migration applied, and point
    DATABASE_PATH at it. Returns (folder, path); call folder.cleanup() when done."""
    folder = tempfile.TemporaryDirectory()
    path = os.path.join(folder.name, "test.db")
    migrate(path, SCHEMA_DIR, quiet=True)
    os.environ["DATABASE_PATH"] = path
    return folder, path
