from typing import Callable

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
