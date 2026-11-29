"""Shared set-up for the tests: a fresh temporary database for every test."""
import os
import secrets
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(HERE)
TOOLS_DIR = os.path.join(os.path.dirname(APP_DIR), "tools")
SCHEMA_DIR = os.path.join(APP_DIR, "schema")

sys.path.insert(0, APP_DIR)
sys.path.insert(0, TOOLS_DIR)
os.environ.setdefault("SECRET_KEY", secrets.token_hex(16))

from migrate import migrate  # noqa: E402


def make_temp_database():
    """Create an empty temporary database with every migration applied. Returns (folder, path)."""
    folder = tempfile.TemporaryDirectory()
    path = os.path.join(folder.name, "test.db")
    migrate(path, SCHEMA_DIR, quiet=True)
    return folder, path
