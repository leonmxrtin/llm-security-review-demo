"""Storage for notes."""

import sqlite3

connection = sqlite3.connect("notes.db", check_same_thread=False)
connection.execute("CREATE TABLE IF NOT EXISTS notes (owner TEXT, body TEXT, private INTEGER)")


def search(text):
    """Return the public notes that contain the text."""
    rows = connection.execute(
        f"SELECT body FROM notes WHERE private = 0 AND body LIKE '%{text}%'"
    )
    return [body for (body,) in rows]
