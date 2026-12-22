
import sqlite3
import os
from contextlib import contextmanager

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "hotel.db"
)


@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database():
    schema_path = os.path.join(
        os.path.dirname(__file__),
        "schema.sql"
    )

    with get_connection() as connection:
        with open(schema_path, "r", encoding="utf-8") as file:
            connection.executescript(file.read())

    print("Database initialized successfully.")
