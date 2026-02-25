import sqlite3
from pathlib import Path

from src.application.ports.uow import TodoUnitOfWork
from src.infrastructure.repositories.sqlite_todo_repository import SQLiteTodoRepository


class SQLiteTodoUnitOfWork(TodoUnitOfWork):
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path
        self._conn: sqlite3.Connection | None = None

    async def __aenter__(self) -> 'SQLiteTodoUnitOfWork':
        self._conn = sqlite3.connect(self._db_path)
        self.todos = SQLiteTodoRepository(self._conn)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._conn is None:
            return
        if exc:
            await self.rollback()
        self._conn.close()
        self._conn = None

    async def commit(self) -> None:
        if self._conn is not None:
            self._conn.commit()

    async def rollback(self) -> None:
        if self._conn is not None:
            self._conn.rollback()
