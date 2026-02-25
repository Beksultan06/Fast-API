import sqlite3
from uuid import UUID

from src.domain.entities.user import User
from src.domain.repositories.user_repository import UserRepository


class SQLiteUserRepository(UserRepository):
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn

    async def list_all(self) -> list[User]:
        rows = self._conn.execute('SELECT id, name, email FROM users ORDER BY name').fetchall()
        return [User(id=UUID(row[0]), name=row[1], email=row[2]) for row in rows]

    async def add(self, user: User) -> None:
        self._conn.execute(
            'INSERT INTO users(id, name, email) VALUES (?, ?, ?)',
            (str(user.id), user.name, user.email),
        )

    async def get_by_id(self, user_id: UUID) -> User | None:
        row = self._conn.execute(
            'SELECT id, name, email FROM users WHERE id = ?',
            (str(user_id),),
        ).fetchone()
        if row is None:
            return None
        return User(id=UUID(row[0]), name=row[1], email=row[2])
