from fastapi import APIRouter, Depends
from uuid import UUID

from src.application.dto.todo_dto import CreateTodoInput, TodoOutput
from src.application.use_cases.create_todo import CreateTodoUseCase
from src.application.use_cases.list_todos import ListTodosUseCase
from src.infrastructure.di.container import Container
from src.presentation.api.dependencies import get_authorized_user_id, get_container

router = APIRouter(prefix="/api/v1/todos", tags=["todos"])


@router.get("", response_model=list[TodoOutput])
async def list_todos(
    user_id: UUID = Depends(get_authorized_user_id),
    container: Container = Depends(get_container),
) -> list[TodoOutput]:
    use_case: ListTodosUseCase = container.list_todos_use_case()
    return await use_case.execute(user_id)


@router.post("", response_model=TodoOutput)
async def create_todo(
    payload: CreateTodoInput,
    user_id: UUID = Depends(get_authorized_user_id),
    container: Container = Depends(get_container),
) -> TodoOutput:
    use_case: CreateTodoUseCase = container.create_todo_use_case()
    return await use_case.execute(user_id=user_id, data=payload)
