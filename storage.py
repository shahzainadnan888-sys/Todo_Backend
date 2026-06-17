import json
from pathlib import Path

TODOS_FILE = Path(__file__).parent / "todos.json"


def _load_todos() -> list[dict]:
    if not TODOS_FILE.exists():
        return []
    with TODOS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def _save_todos(todos: list[dict]) -> None:
    with TODOS_FILE.open("w", encoding="utf-8") as file:
        json.dump(todos, file, indent=2)


def get_todos() -> list[dict]:
    return _load_todos()


def update_todo(
    todo_id: int,
    todo_text: str | None = None,
    status: str | None = None,
) -> dict | None:
    todos = _load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            if todo_text is not None:
                todo["todo_text"] = todo_text
            if status is not None:
                todo["status"] = status
            _save_todos(todos)
            return todo
    return None


def delete_todo(todo_id: int) -> bool:
    todos = _load_todos()
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(index)
            _save_todos(todos)
            return True
    return False


def create_todo(todo_text: str, status: str) -> dict:
    todos = _load_todos()
    next_id = max((todo["id"] for todo in todos), default=0) + 1
    todo = {"id": next_id, "todo_text": todo_text, "status": status}
    todos.append(todo)
    _save_todos(todos)
    return todo
