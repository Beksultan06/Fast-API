from pydantic import BaseModel, EmailStr


class CreateUserInput(BaseModel):
    name: str
    email: EmailStr


class UserOutput(BaseModel):
    id: str
    name: str
    email: EmailStr
