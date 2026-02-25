from abc import ABC, abstractmethod

from src.domain.repositories.todo_repository import TodoRepository


class TodoUnitOfWork(ABC):
    todos: TodoRepository

    @abstractmethod
    async def __aenter__(self) -> "TodoUnitOfWork":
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
