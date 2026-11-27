import hashlib
import sqlite3
from pathlib import Path

DB_PATH = Path.home() / ".student_portal" / "portal.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def init_db():
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                student_id TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS calendar_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_date TEXT NOT NULL,
                title TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        conn.execute(
            """
            INSERT OR IGNORE INTO users (username, password_hash, full_name, student_id)
            VALUES (?, ?, ?, ?)
            """,
            ("Ramatlapeng", hash_password("18855105"), "Lebohang Ramatlapeng", "18855105"),
        )


def check_login(username, password):
    init_db()
    with get_connection() as conn:
        row = conn.execute(
            "SELECT username, full_name, student_id FROM users WHERE username = ? AND password_hash = ?",
            (username.strip(), hash_password(password)),
        ).fetchone()
    return dict(row) if row else None


def get_events(iso_date):
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, title FROM calendar_events WHERE event_date = ? ORDER BY id ASC",
            (iso_date,),
        ).fetchall()
    return [dict(row) for row in rows]


def add_event(iso_date, title):
    init_db()
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO calendar_events (event_date, title) VALUES (?, ?)",
            (iso_date, title.strip()),
        )


def delete_event(event_id):
    init_db()
    with get_connection() as conn:
        conn.execute("DELETE FROM calendar_events WHERE id = ?", (event_id,))