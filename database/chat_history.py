import sqlite3
import uuid
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "chat_history.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def get_connection():
    return sqlite3.connect(str(DB_PATH), timeout=30)


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                chat_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


def create_chat():

    chat_id = str(uuid.uuid4())

    with get_connection() as conn:

        conn.execute(
            "INSERT INTO chats (chat_id, title) VALUES (?, ?)",
            (chat_id, "New Chat")
        )

        conn.commit()

    return chat_id


def get_all_chats():

    with get_connection() as conn:

        return conn.execute("""
            SELECT chat_id, title
            FROM chats
            ORDER BY created_at DESC
        """).fetchall()


def update_chat_title(chat_id, title):

    with get_connection() as conn:

        conn.execute(
            "UPDATE chats SET title = ? WHERE chat_id = ?",
            (title, chat_id)
        )

        conn.commit()


def delete_chat(chat_id):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM chats WHERE chat_id = ?",
            (chat_id,)
        )

        conn.commit()