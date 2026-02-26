from pathlib import Path
import os

from src.application.use_cases.create_todo import CreateTodoUseCase
from src.application.use_cases.list_todos import ListTodosUseCase
from src.infrastructure.clients.users_client import UsersServiceClient
from src.infrastructure.uow.sqlite_uow import SQLiteTodoUnitOfWork


class Container:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path
        self._users_service_url = os.getenv("USERS_SERVICE_URL", "http://localhost:8001")
        self._todo_api_token = os.getenv("TODO_API_TOKEN", "dev-token")

    def todo_uow_factory(self) -> SQLiteTodoUnitOfWork:
        return SQLiteTodoUnitOfWork(db_path=self._db_path)

    def create_todo_use_case(self) -> CreateTodoUseCase:
        return CreateTodoUseCase(uow_factory=self.todo_uow_factory)

    def list_todos_use_case(self) -> ListTodosUseCase:
        return ListTodosUseCase(uow_factory=self.todo_uow_factory)

    def users_client(self) -> UsersServiceClient:
        return UsersServiceClient(base_url=self._users_service_url)

    @property
    def todo_api_token(self) -> str:
        return self._todo_api_token
