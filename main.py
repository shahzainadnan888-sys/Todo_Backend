from fastapi import FastAPI, HTTPException

from schemas import TodoCreate, TodoUpdate
from storage import (
    create_todo as save_todo,
    delete_todo as remove_todo,
    get_todos as load_todos,
    update_todo as save_updated_todo,
)

app = FastAPI(title="Todo App Backend")


@app.get("/get_todos")
def get_todos():
    return load_todos()


@app.post("/create_todo")
def create_todo(todo: TodoCreate):
    return save_todo(todo.todo_text, todo.status)


@app.put("/update_todo")
def update_todo(todo_id: int, todo: TodoUpdate):
    updated_todo = save_updated_todo(todo_id, todo.todo_text, todo.status)
    if updated_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated_todo


@app.delete("/delete_todo")
def delete_todo(todo_id: int):
    if not remove_todo(todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
