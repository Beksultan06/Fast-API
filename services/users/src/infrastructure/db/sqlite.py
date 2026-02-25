import sqlite3
from pathlib import Path
import os


def get_db_path() -> Path:
    configured = os.getenv("APP_SQLITE_PATH")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parents[5] / "data" / "app.db"


def init_users_schema(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            '''
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            '''
        )
        conn.commit()
    finally:
        conn.close()
