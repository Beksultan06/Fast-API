from src.application.ports.uow import UserUnitOfWork
from src.domain.entities.user import User
from src.infrastructure.repositories.in_memory_user_repository import InMemoryUserRepository


class InMemoryUserUnitOfWork(UserUnitOfWork):
    def __init__(self, storage: dict) -> None:
        self._storage: dict = storage
        self.users = InMemoryUserRepository(self._storage)

    async def __aenter__(self) -> "InMemoryUserUnitOfWork":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if exc:
            await self.rollback()

    async def commit(self) -> None:
        return None

    async def rollback(self) -> None:
        return None
