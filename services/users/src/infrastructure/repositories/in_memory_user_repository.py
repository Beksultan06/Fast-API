from uuid import UUID

from src.domain.entities.user import User
from src.domain.repositories.user_repository import UserRepository


class InMemoryUserRepository(UserRepository):
    def __init__(self, storage: dict[UUID, User]) -> None:
        self._storage = storage

    async def list_all(self) -> list[User]:
        return list(self._storage.values())

    async def add(self, user: User) -> None:
        self._storage[user.id] = user

    async def get_by_id(self, user_id: UUID) -> User | None:
        return self._storage.get(user_id)
