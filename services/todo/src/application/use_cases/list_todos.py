from typing import Callable
from uuid import UUID

from src.application.dto.todo_dto import TodoOutput
from src.application.ports.uow import TodoUnitOfWork


class ListTodosUseCase:
    def __init__(self, uow_factory: Callable[[], TodoUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    async def execute(self, user_id: UUID) -> list[TodoOutput]:
        async with self._uow_factory() as uow:
            items = await uow.todos.list_all_for_user(user_id)

        return [
            TodoOutput(
                id=str(item.id),
                user_id=str(item.user_id),
                title=item.title,
                completed=item.completed,
            )
            for item in items
        ]
