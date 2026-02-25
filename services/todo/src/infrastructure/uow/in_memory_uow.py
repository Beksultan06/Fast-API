from src.application.ports.uow import TodoUnitOfWork
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class InMemoryTodoUnitOfWork(TodoUnitOfWork):
    def __init__(self, storage: dict) -> None:
        self._storage: dict = storage
        self.todos = InMemoryTodoRepository(self._storage)

    async def __aenter__(self) -> "InMemoryTodoUnitOfWork":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if exc:
            await self.rollback()

    async def commit(self) -> None:
        return None

    async def rollback(self) -> None:
        return None
