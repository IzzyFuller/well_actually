"""Ports (interfaces) for the todo application."""

from typing import Protocol
from uuid import UUID

from src.core.entities import Todo


class TodoRepository(Protocol):
    """Port for todo persistence."""

    def add(self, todo: Todo) -> None:
        """Add a todo to the repository."""
        ...

    def get(self, todo_id: UUID) -> Todo | None:
        """Get a todo by ID."""
        ...

    def list_all(self) -> list[Todo]:
        """List all todos."""
        ...

    def update(self, todo: Todo) -> None:
        """Update an existing todo."""
        ...

    def delete(self, todo_id: UUID) -> bool:
        """Delete a todo by ID. Returns True if deleted."""
        ...
