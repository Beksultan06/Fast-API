from typing import Callable
from uuid import UUID

from src.application.dto.user_dto import UserOutput
from src.application.ports.uow import UserUnitOfWork


class ListUsersUseCase:
    def __init__(self, uow_factory: Callable[[], UserUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    async def execute(self) -> list[UserOutput]:
        async with self._uow_factory() as uow:
            users = await uow.users.list_all()

        return [
            UserOutput(id=str(user.id), name=user.name, email=user.email) for user in users
        ]

    async def get_by_id(self, user_id: UUID) -> UserOutput | None:
        async with self._uow_factory() as uow:
            user = await uow.users.get_by_id(user_id)
        if user is None:
            return None
        return UserOutput(id=str(user.id), name=user.name, email=user.email)
