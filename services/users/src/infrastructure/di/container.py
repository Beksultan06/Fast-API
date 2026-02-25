from pathlib import Path

from src.application.use_cases.create_user import CreateUserUseCase
from src.application.use_cases.list_users import ListUsersUseCase
from src.infrastructure.uow.sqlite_uow import SQLiteUserUnitOfWork


class Container:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    def user_uow_factory(self) -> SQLiteUserUnitOfWork:
        return SQLiteUserUnitOfWork(db_path=self._db_path)

    def create_user_use_case(self) -> CreateUserUseCase:
        return CreateUserUseCase(uow_factory=self.user_uow_factory)

    def list_users_use_case(self) -> ListUsersUseCase:
        return ListUsersUseCase(uow_factory=self.user_uow_factory)
