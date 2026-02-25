from typing import Callable
from uuid import uuid4

from src.application.dto.user_dto import CreateUserInput, UserOutput
from src.application.ports.uow import UserUnitOfWork
from src.domain.entities.user import User


class CreateUserUseCase:
    def __init__(self, uow_factory: Callable[[], UserUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    async def execute(self, data: CreateUserInput) -> UserOutput:
        async with self._uow_factory() as uow:
            user = User(id=uuid4(), name=data.name, email=data.email)
            await uow.users.add(user)
            await uow.commit()

        return UserOutput(id=str(user.id), name=user.name, email=user.email)
