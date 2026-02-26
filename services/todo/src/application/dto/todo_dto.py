from pydantic import BaseModel


class CreateTodoInput(BaseModel):
    title: str


class TodoOutput(BaseModel):
    id: str
    user_id: str
    title: str
    completed: bool
