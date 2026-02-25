from pydantic import BaseModel


class CreateTodoInput(BaseModel):
    user_id: str
    title: str


class TodoOutput(BaseModel):
    id: str
    user_id: str
    title: str
    completed: bool
