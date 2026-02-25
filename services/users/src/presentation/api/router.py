from fastapi import APIRouter, Depends

from src.application.dto.user_dto import CreateUserInput, UserOutput
from src.application.use_cases.create_user import CreateUserUseCase
from src.application.use_cases.list_users import ListUsersUseCase
from src.infrastructure.di.container import Container
from src.presentation.api.dependencies import get_container

router = APIRouter(prefix="/api/v1/users", tags=["users"])


@router.get("", response_model=list[UserOutput])
async def list_users(container: Container = Depends(get_container)) -> list[UserOutput]:
    use_case: ListUsersUseCase = container.list_users_use_case()
    return await use_case.execute()


@router.post("", response_model=UserOutput)
async def create_user(
    payload: CreateUserInput,
    container: Container = Depends(get_container),
) -> UserOutput:
    use_case: CreateUserUseCase = container.create_user_use_case()
    return await use_case.execute(payload)
