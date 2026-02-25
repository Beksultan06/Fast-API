from abc import ABC, abstractmethod

from src.domain.entities.todo_item import TodoItem


class TodoRepository(ABC):
    @abstractmethod
    async def list_all(self) -> list[TodoItem]:
        raise NotImplementedError

    @abstractmethod
    async def add(self, item: TodoItem) -> None:
        raise NotImplementedError
