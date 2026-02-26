from typing import Callable
from uuid import UUID, uuid4

from src.application.dto.todo_dto import CreateTodoInput, TodoOutput
from src.application.ports.uow import TodoUnitOfWork
from src.domain.entities.todo_item import TodoItem


class CreateTodoUseCase:
    def __init__(self, uow_factory: Callable[[], TodoUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    async def execute(self, user_id: UUID, data: CreateTodoInput) -> TodoOutput:
        async with self._uow_factory() as uow:
            item = TodoItem(id=uuid4(), user_id=user_id, title=data.title)
            await uow.todos.add(item)
            await uow.commit()

        return TodoOutput(
            id=str(item.id),
            user_id=str(item.user_id),
            title=item.title,
            completed=item.completed,
        )
