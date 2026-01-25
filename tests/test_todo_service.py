"""Tests for the todo service use cases."""

from uuid import uuid4

from src.adapters.repository import InMemoryTodoRepository
from src.use_cases.todo_service import TodoService


class TestTodoService:
    """Tests for TodoService."""

    def test_create_todo(self) -> None:
        """Service creates a todo and stores it."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)

        todo = service.create_todo("Buy milk")

        assert todo.text == "Buy milk"
        assert todo.completed is False
        assert repo.get(todo.id) is not None

    def test_list_todos_empty(self) -> None:
        """Service returns empty list when no todos exist."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)

        todos = service.list_todos()

        assert todos == []

    def test_list_todos_returns_all(self) -> None:
        """Service returns all created todos."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)
        service.create_todo("First")
        service.create_todo("Second")

        todos = service.list_todos()

        assert len(todos) == 2
        texts = [t.text for t in todos]
        assert "First" in texts
        assert "Second" in texts

    def test_toggle_todo_marks_complete(self) -> None:
        """Toggling a todo changes its completion status."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)
        todo = service.create_todo("Test")

        result = service.toggle_todo(todo.id)

        assert result is not None
        assert result.completed is True

    def test_toggle_todo_not_found(self) -> None:
        """Toggling a non-existent todo returns None."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)

        result = service.toggle_todo(uuid4())

        assert result is None

    def test_delete_todo(self) -> None:
        """Deleting a todo removes it from the repository."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)
        todo = service.create_todo("Test")

        result = service.delete_todo(todo.id)

        assert result is True
        assert repo.get(todo.id) is None

    def test_delete_todo_not_found(self) -> None:
        """Deleting a non-existent todo returns False."""
        repo = InMemoryTodoRepository()
        service = TodoService(repo)

        result = service.delete_todo(uuid4())

        assert result is False
