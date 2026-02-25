from src.domain.entities.todo_item import TodoItem
from src.domain.repositories.todo_repository import TodoRepository


class InMemoryTodoRepository(TodoRepository):
    def __init__(self, storage: dict) -> None:
        self._storage: dict = storage

    async def list_all(self) -> list[TodoItem]:
        return list(self._storage.values())

    async def add(self, item: TodoItem) -> None:
        self._storage[item.id] = item
