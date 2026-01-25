"""Web adapter - FastAPI routes and HTML serving."""

from pathlib import Path
from uuid import UUID

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from src.use_cases.todo_service import TodoService


class CreateTodoRequest(BaseModel):
    """Request body for creating a todo."""

    text: str


class TodoResponse(BaseModel):
    """Response body for a todo."""

    id: str
    text: str
    completed: bool


def create_app(service: TodoService) -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(title="Todo App")

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request) -> HTMLResponse:
        """Serve the main HTML page."""
        html_path = Path(__file__).parent / "static" / "index.html"
        return HTMLResponse(content=html_path.read_text())

    @app.post("/api/todos", response_model=TodoResponse)
    async def create_todo(request: CreateTodoRequest) -> TodoResponse:
        """Create a new todo."""
        todo = service.create_todo(request.text)
        return TodoResponse(id=str(todo.id), text=todo.text, completed=todo.completed)

    @app.get("/api/todos", response_model=list[TodoResponse])
    async def list_todos() -> list[TodoResponse]:
        """List all todos."""
        todos = service.list_todos()
        return [TodoResponse(id=str(t.id), text=t.text, completed=t.completed) for t in todos]

    @app.patch("/api/todos/{todo_id}/toggle", response_model=TodoResponse)
    async def toggle_todo(todo_id: str) -> TodoResponse:
        """Toggle a todo's completion status."""
        todo = service.toggle_todo(UUID(todo_id))
        if todo is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        return TodoResponse(id=str(todo.id), text=todo.text, completed=todo.completed)

    @app.delete("/api/todos/{todo_id}")
    async def delete_todo(todo_id: str) -> dict[str, bool]:
        """Delete a todo."""
        deleted = service.delete_todo(UUID(todo_id))
        if not deleted:
            raise HTTPException(status_code=404, detail="Todo not found")
        return {"deleted": True}

    return app
