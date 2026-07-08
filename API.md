# Todo App Backend — Frontend Integration Guide

## Base URL

```
http://127.0.0.1:8000
```

Use this as the prefix for every endpoint below.

**Example:** `GET http://127.0.0.1:8000/get_todos`

**Interactive docs:** `http://127.0.0.1:8000/docs`

> **CORS:** Enabled for all origins (`*`) for local development.

---

## Common Conventions

| Item | Value |
|------|--------|
| **Request headers** (POST/PUT) | `Content-Type: application/json` |
| **Response headers** | `content-type: application/json` |
| **Authentication** | Bearer token — required on all `/get_todos`, `/create_todo`, `/update_todo`, `/delete_todo` requests |

### Authentication

Register or log in to receive a `token`, then send it on every todo request as an
`Authorization` header:

```
Authorization: Bearer <token>
```

Requests to the todo endpoints without a valid token return `401`.

### Todo object shape

```json
{
  "id": 1,
  "todo_text": "Buy groceries",
  "status": "uncompleted"
}
```

`status` values used in the app: `"uncompleted"` | `"completed"` (strings).

### Error response shape (422 / 404)

```json
{
  "detail": "Todo not found"
}
```

Validation errors (422):

```json
{
  "detail": [
    {
      "loc": ["body", "todo_text"],
      "msg": "Field required",
      "type": "missing"
    }
  ]
}
```

---

## 0. Authentication

### Register

| Field | Details |
|-------|---------|
| **Endpoint** | `POST /register` |
| **Request body** | `{ "username": "...", "password": "..." }` |
| **Response body** | `{ "token": "...", "user": { "id": 1, "username": "..." } }` |
| **Status codes** | `201` — Created · `409` — Username already exists · `422` — Missing/invalid body |

Creates a user (saved server-side in `user.json` with a salted hash — the password is never stored in plain text) and returns a token.

### Login

| Field | Details |
|-------|---------|
| **Endpoint** | `POST /login` |
| **Request body** | `{ "username": "...", "password": "..." }` |
| **Response body** | `{ "token": "...", "user": { "id": 1, "username": "..." } }` |
| **Status codes** | `200` — Success · `401` — Invalid username or password |

**Frontend example (fetch):**

```javascript
// Register (or POST /login with existing credentials)
const res = await fetch("http://127.0.0.1:8000/register", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ username: "alice", password: "secret123" }),
});
const { token } = await res.json();

// Use the token on every todo request:
const todos = await fetch("http://127.0.0.1:8000/get_todos", {
  headers: { Authorization: `Bearer ${token}` },
}).then((r) => r.json());
```

---

## 1. Get All Todos

| Field | Details |
|-------|---------|
| **Endpoint** | `GET /get_todos` |
| **Endpoint name** | `get_todos` |
| **Request body** | None |
| **Parameters** | None |
| **Request headers** | None required |
| **Response body** | Array of todo objects |

**Example response body:**

```json
[
  {
    "id": 1,
    "todo_text": "Buy groceries",
    "status": "completed"
  },
  {
    "id": 2,
    "todo_text": "Walk the cat",
    "status": "completed"
  }
]
```

| **Response headers** | `content-type: application/json` |
| **Status codes** | `200` — Success |

**Frontend example (fetch):**

```javascript
const response = await fetch("http://127.0.0.1:8000/get_todos");
const todos = await response.json();
```

---

## 2. Create Todo

| Field | Details |
|-------|---------|
| **Endpoint** | `POST /create_todo` |
| **Endpoint name** | `create_todo` |
| **Request body** | JSON (see below) |
| **Parameters** | None |
| **Request headers** | `Content-Type: application/json` |

**Request body:**

```json
{
  "todo_text": "Buy groceries",
  "status": "uncompleted"
}
```

| Field | Type | Required | Default |
|-------|------|----------|---------|
| `todo_text` | string | Yes | — |
| `status` | string | No | `"uncompleted"` |

**Example response body:**

```json
{
  "id": 4,
  "todo_text": "Buy groceries",
  "status": "uncompleted"
}
```

| **Response headers** | `content-type: application/json` |
| **Status codes** | `200` — Created successfully · `422` — Invalid/missing request body |

**Frontend example (fetch):**

```javascript
const response = await fetch("http://127.0.0.1:8000/create_todo", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ todo_text: "Buy groceries" }),
});
const newTodo = await response.json();
```

---

## 3. Update Todo

| Field | Details |
|-------|---------|
| **Endpoint** | `PUT /update_todo` |
| **Endpoint name** | `update_todo` |
| **Request body** | JSON (optional fields) |
| **Parameters** | `todo_id` (query, integer, required) |
| **Request headers** | `Content-Type: application/json` |

**Query parameter:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `todo_id` | integer | Yes | ID of the todo to update |

**Request body** (send one or both fields):

```json
{
  "todo_text": "Buy milk",
  "status": "completed"
}
```

| Field | Type | Required |
|-------|------|----------|
| `todo_text` | string | No |
| `status` | string | No |

**Example response body:**

```json
{
  "id": 1,
  "todo_text": "Buy milk",
  "status": "completed"
}
```

| **Response headers** | `content-type: application/json` |
| **Status codes** | `200` — Updated successfully · `404` — Todo not found · `422` — Invalid request body or parameter |

**Frontend example (fetch):**

```javascript
const todoId = 1;
const response = await fetch(
  `http://127.0.0.1:8000/update_todo?todo_id=${todoId}`,
  {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status: "completed" }),
  }
);
const updatedTodo = await response.json();
```

---

## 4. Delete Todo

| Field | Details |
|-------|---------|
| **Endpoint** | `DELETE /delete_todo` |
| **Endpoint name** | `delete_todo` |
| **Request body** | None |
| **Parameters** | `todo_id` (query, integer, required) |
| **Request headers** | None required |

**Query parameter:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `todo_id` | integer | Yes | ID of the todo to delete |

**Example response body:**

```json
{
  "message": "Todo deleted successfully"
}
```

| **Response headers** | `content-type: application/json` |
| **Status codes** | `200` — Deleted successfully · `404` — Todo not found · `422` — Invalid `todo_id` |

**Frontend example (fetch):**

```javascript
const todoId = 3;
const response = await fetch(
  `http://127.0.0.1:8000/delete_todo?todo_id=${todoId}`,
  { method: "DELETE" }
);
const result = await response.json();
```

---

## Quick Reference

| Endpoint name | Method | Path | Body | Parameters | Auth |
|---------------|--------|------|------|------------|------|
| `register` | POST | `/register` | `username`, `password` | — | — |
| `login` | POST | `/login` | `username`, `password` | — | — |
| `get_todos` | GET | `/get_todos` | — | — | Bearer |
| `create_todo` | POST | `/create_todo` | `todo_text`, `status?` | — | Bearer |
| `update_todo` | PUT | `/update_todo` | `todo_text?`, `status?` | `todo_id` | Bearer |
| `delete_todo` | DELETE | `/delete_todo` | — | `todo_id` | Bearer |

---

## Suggested Frontend Flow

1. On load → `GET /get_todos` to populate the list.
2. On add → `POST /create_todo` with `todo_text`.
3. On edit/toggle → `PUT /update_todo?todo_id={id}` with changed fields.
4. On delete → `DELETE /delete_todo?todo_id={id}`.
