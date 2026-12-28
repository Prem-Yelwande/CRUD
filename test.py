"""Simple in-memory Todo CRUD API.

Data lives in a Python list and resets when the process restarts.
Useful as a minimal FastAPI example of create/read/update/delete.

Validation rejects empty descriptions and duplicate IDs with clear HTTP errors.
Note: Not suitable for concurrent multi-worker deployments without additional synchronization.
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Todo CRUD")


class Todo(BaseModel):
    """A simple todo item with an id, description, and completion status.

    The list store is not thread-safe; use a database for multi-process deployments.
    """
    id: int
    todo: str
    completed: bool = False


# In-memory store; data is lost on restart and is not safe for concurrent
# writers without additional locking. Fine for learning and single-process demos.
# For production, replace with a database-backed store (e.g. SQLAlchemy).
# Tip: For multi-worker setups, consider Redis or a proper DB with connection pooling.
todos: List[Todo] = []


def _find_index(todo_id: int) -> int:
    """Return the list index of a todo by id, or -1 if not found."""
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            return index
    return -1


@app.get("/")
def root() -> dict:
    """Simple health check and API entry point.

    Returns current todo count so clients can quickly see if the store has data.
    Also lists available endpoints for quick reference.
    """
    return {
        "message": "Todo CRUD API is running",
        "docs": "/docs",
        "todos_count": len(todos),
        "endpoints": {
            "list": "GET /todos",
            "create": "POST /todos",
            "get": "GET /todos/{id}",
            "update": "PUT /todos/{id}",
            "delete": "DELETE /todos/{id}"
        }
    }


@app.post("/todos", status_code=201)
def create(todo: Todo) -> Todo:
    """Create a new todo. IDs must be unique; duplicates are rejected with 409.

    Empty or whitespace-only descriptions are rejected with 400.
    Note: This is an in-memory store; data does not persist across restarts.
    """
    if not todo.todo or not todo.todo.strip():
        raise HTTPException(
            status_code=400,
            detail="Todo description cannot be empty or contain only whitespace. Please provide a meaningful task description (at least one non-space character)."
        )
    if _find_index(todo.id) != -1:
        raise HTTPException(status_code=409, detail=f"Todo with id {todo.id} already exists. Choose a unique ID.")
    todos.append(todo)
    return todo


@app.get("/todos")
def list_todos(completed: Optional[bool] = Query(None, description="Filter by completion status")) -> List[Todo]:
    """Return all todos currently stored in memory.

    Optionally filter by completed status using the `completed` query parameter.
    Example: GET /todos?completed=true returns only finished items.
    """
    if completed is None:
        return todos
    return [t for t in todos if t.completed == completed]


@app.get("/todos/{todo_id}")
def read(todo_id: int) -> Todo:
    """Retrieve a single todo by its unique id. Returns 404 if not found."""
    index = _find_index(todo_id)
    if index == -1:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    return todos[index]


@app.put("/todos/{todo_id}")
def put(todo_id: int, updated_todo: Todo) -> Todo:
    """Update an existing todo. The path id is authoritative and cannot be changed via the body."""
    if not updated_todo.todo or not updated_todo.todo.strip():
        raise HTTPException(
            status_code=400,
            detail="Todo description cannot be empty or contain only whitespace. Please provide a meaningful task description (at least one non-space character)."
        )
    index = _find_index(todo_id)
    if index == -1:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    # Keep the path id authoritative so the body cannot silently retarget another record.
    todos[index] = updated_todo.model_copy(update={"id": todo_id})
    return todos[index]


@app.delete("/todos/{todo_id}")
def delete(todo_id: int) -> dict:
    """Delete a todo by id. Returns a confirmation message on success."""
    index = _find_index(todo_id)
    if index == -1:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    deleted = todos.pop(index)
    return {"detail": f"Todo '{deleted.todo}' (id {todo_id}) deleted successfully. Remaining todos: {len(todos)}"}
