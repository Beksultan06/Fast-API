from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.todo_item import TodoItem


class TodoRepository(ABC):
    @abstractmethod
    async def list_all_for_user(self, user_id: UUID) -> list[TodoItem]:
        raise NotImplementedError

    @abstractmethod
    async def add(self, item: TodoItem) -> None:
        raise NotImplementedError
