from src.infrastructure.db.sqlite import get_db_path
from src.infrastructure.di.container import Container

container = Container(db_path=get_db_path())


def get_container() -> Container:
    return container
