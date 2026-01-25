"""Tests for domain entities."""

from datetime import datetime
from uuid import UUID

from src.core.entities import Todo


class TestTodo:
    """Tests for the Todo entity."""

    def test_create_todo_with_text(self) -> None:
        """Todo can be created with just text."""
        todo = Todo(text="Buy milk")
        assert todo.text == "Buy milk"
        assert todo.completed is False
        assert isinstance(todo.id, UUID)
        assert isinstance(todo.created_at, datetime)

    def test_create_todo_with_all_fields(self) -> None:
        """Todo can be created with all fields specified."""
        todo_id = UUID("12345678-1234-5678-1234-567812345678")
        created = datetime(2024, 1, 1, 12, 0, 0)
        todo = Todo(text="Test", id=todo_id, completed=True, created_at=created)
        assert todo.id == todo_id
        assert todo.text == "Test"
        assert todo.completed is True
        assert todo.created_at == created

    def test_toggle_incomplete_to_complete(self) -> None:
        """Toggling an incomplete todo marks it complete."""
        todo = Todo(text="Test")
        assert todo.completed is False
        todo.toggle()
        assert todo.completed is True

    def test_toggle_complete_to_incomplete(self) -> None:
        """Toggling a complete todo marks it incomplete."""
        todo = Todo(text="Test", completed=True)
        assert todo.completed is True
        todo.toggle()
        assert todo.completed is False
