import sqlite3
from pathlib import Path
import os


def get_db_path() -> Path:
    configured = os.getenv("APP_SQLITE_PATH")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parents[5] / "data" / "app.db"


def init_todos_schema(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            '''
            CREATE TABLE IF NOT EXISTS todos (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
            '''
        )
        conn.commit()
    finally:
        conn.close()
