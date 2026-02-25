from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True)
class TodoItem:
    id: UUID
    user_id: UUID
    title: str
    completed: bool = False
