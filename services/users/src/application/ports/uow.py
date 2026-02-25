from abc import ABC, abstractmethod

from src.domain.repositories.user_repository import UserRepository


class UserUnitOfWork(ABC):
    users: UserRepository

    @abstractmethod
    async def __aenter__(self) -> "UserUnitOfWork":
        raise NotImplementedError

    @abstractmethod
    async def __aexit__(self, exc_type, exc, tb) -> None:
        raise NotImplementedError

    @abstractmethod
    async def commit(self) -> None:
        raise NotImplementedError

    @abstractmethod
    async def rollback(self) -> None:
        raise NotImplementedError
