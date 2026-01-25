"""Todo service - application use cases."""

from uuid import UUID

from src.core.entities import Todo
from src.core.ports import TodoRepository


class TodoService:
    """Application service for todo operations."""

    def __init__(self, repository: TodoRepository) -> None:
        self._repository = repository

    def create_todo(self, text: str) -> Todo:
        """Create a new todo item."""
        todo = Todo(text=text)
        self._repository.add(todo)
        return todo

    def list_todos(self) -> list[Todo]:
        """List all todos."""
        return self._repository.list_all()

    def toggle_todo(self, todo_id: UUID) -> Todo | None:
        """Toggle a todo's completion status."""
        todo = self._repository.get(todo_id)
        if todo is None:
            return None
        todo.toggle()
        self._repository.update(todo)
        return todo

    def delete_todo(self, todo_id: UUID) -> bool:
        """Delete a todo by ID."""
        return self._repository.delete(todo_id)
