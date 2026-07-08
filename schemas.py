from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    todo_text: str
    status: str = Field(default="uncompleted")


class TodoUpdate(BaseModel):
    todo_text: str | None = None
    status: str | None = None


class UserCredentials(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)


class UserPublic(BaseModel):
    id: int
    username: str


class AuthResponse(BaseModel):
    token: str
    user: UserPublic
