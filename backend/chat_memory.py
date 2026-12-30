import sqlite3
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver


# Create database folder if it does not exist
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "chat_memory.db"


# Create SQLite connection
connection = sqlite3.connect(
    str(DB_PATH),
    check_same_thread=False
)

# Create LangGraph memory checkpointer
memory = SqliteSaver(connection)


def get_chat_config(chat_id):
    """
    Each chat gets its own conversation memory.
    """

    return {
        "configurable": {
            "thread_id": str(chat_id)
        }
    }