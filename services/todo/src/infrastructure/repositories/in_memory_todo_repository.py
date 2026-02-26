from uuid import UUID

from src.domain.entities.todo_item import TodoItem
from src.domain.repositories.todo_repository import TodoRepository


class InMemoryTodoRepository(TodoRepository):
    def __init__(self, storage: dict) -> None:
        self._storage: dict = storage

    async def list_all_for_user(self, user_id: UUID) -> list[TodoItem]:
        return [item for item in self._storage.values() if item.user_id == user_id]

    async def add(self, item: TodoItem) -> None:
        self._storage[item.id] = item
