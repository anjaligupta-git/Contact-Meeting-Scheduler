import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "app.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_connection()
    try:
        with connection:
            connection.execute("""CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE, password TEXT)""")
            connection.execute("""CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL, phone TEXT, email TEXT, address TEXT)""")
            columns = {row[1] for row in connection.execute("PRAGMA table_info(contacts)")}
            if "address" not in columns:
                connection.execute("ALTER TABLE contacts ADD COLUMN address TEXT")
            connection.execute("""CREATE TABLE IF NOT EXISTS meetings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL, contact_id INTEGER NOT NULL,
                date TEXT NOT NULL, time TEXT NOT NULL,
                reminded INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(contact_id) REFERENCES contacts(id) ON DELETE CASCADE)""")
    finally:
        connection.close()

