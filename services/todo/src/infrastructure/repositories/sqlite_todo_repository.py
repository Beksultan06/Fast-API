import sqlite3
from uuid import UUID

from src.domain.entities.todo_item import TodoItem
from src.domain.repositories.todo_repository import TodoRepository


class SQLiteTodoRepository(TodoRepository):
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn

    async def list_all_for_user(self, user_id: UUID) -> list[TodoItem]:
        rows = self._conn.execute(
            'SELECT id, user_id, title, completed FROM todos WHERE user_id = ? ORDER BY rowid DESC',
            (str(user_id),),
        ).fetchall()
        return [
            TodoItem(
                id=UUID(row[0]),
                user_id=UUID(row[1]),
                title=row[2],
                completed=bool(row[3]),
            )
            for row in rows
        ]

    async def add(self, item: TodoItem) -> None:
        self._conn.execute(
            'INSERT INTO todos(id, user_id, title, completed) VALUES (?, ?, ?, ?)',
            (str(item.id), str(item.user_id), item.title, int(item.completed)),
        )
