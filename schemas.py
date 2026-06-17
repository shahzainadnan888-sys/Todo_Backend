from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    todo_text: str
    status: str = Field(default="uncompleted")


class TodoUpdate(BaseModel):
    todo_text: str | None = None
    status: str | None = None
