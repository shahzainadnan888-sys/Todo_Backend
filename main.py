from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from schemas import AuthResponse, TodoCreate, TodoUpdate, UserCredentials
from storage import (
    create_todo as save_todo,
    delete_todo as remove_todo,
    get_todos as load_todos,
    update_todo as save_updated_todo,
)
from user_storage import create_user, get_user_by_token, verify_credentials

app = FastAPI(title="Todo App Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

bearer_scheme = HTTPBearer(auto_error=True)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> dict:
    user = get_user_by_token(credentials.credentials)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or missing token")
    return user


@app.post("/register", response_model=AuthResponse, status_code=201)
def register(payload: UserCredentials):
    user = create_user(payload.username, payload.password)
    if user is None:
        raise HTTPException(status_code=409, detail="Username already exists")
    return {"token": user["token"], "user": user}


@app.post("/login", response_model=AuthResponse)
def login(payload: UserCredentials):
    user = verify_credentials(payload.username, payload.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"token": user["token"], "user": user}


@app.get("/get_todos")
def get_todos(current_user: dict = Depends(get_current_user)):
    return load_todos()


@app.post("/create_todo")
def create_todo(todo: TodoCreate, current_user: dict = Depends(get_current_user)):
    return save_todo(todo.todo_text, todo.status)


@app.put("/update_todo")
def update_todo(
    todo_id: int, todo: TodoUpdate, current_user: dict = Depends(get_current_user)
):
    updated_todo = save_updated_todo(todo_id, todo.todo_text, todo.status)
    if updated_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated_todo


@app.delete("/delete_todo")
def delete_todo(todo_id: int, current_user: dict = Depends(get_current_user)):
    if not remove_todo(todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
