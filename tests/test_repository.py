"""Tests for repository implementations."""

import tempfile
from pathlib import Path
from uuid import uuid4

import pytest

from src.adapters.repository import InMemoryTodoRepository, SQLiteTodoRepository
from src.core.entities import Todo


class TestInMemoryTodoRepository:
    """Tests for InMemoryTodoRepository."""

    def test_add_and_get(self) -> None:
        """Can add a todo and retrieve it."""
        repo = InMemoryTodoRepository()
        todo = Todo(text="Test")

        repo.add(todo)
        result = repo.get(todo.id)

        assert result is not None
        assert result.text == "Test"

    def test_get_not_found(self) -> None:
        """Getting a non-existent todo returns None."""
        repo = InMemoryTodoRepository()

        result = repo.get(uuid4())

        assert result is None

    def test_list_all_empty(self) -> None:
        """Listing empty repo returns empty list."""
        repo = InMemoryTodoRepository()

        result = repo.list_all()

        assert result == []

    def test_list_all_returns_todos(self) -> None:
        """Listing returns all added todos."""
        repo = InMemoryTodoRepository()
        todo1 = Todo(text="First")
        todo2 = Todo(text="Second")
        repo.add(todo1)
        repo.add(todo2)

        result = repo.list_all()

        assert len(result) == 2

    def test_update(self) -> None:
        """Updating a todo persists changes."""
        repo = InMemoryTodoRepository()
        todo = Todo(text="Test")
        repo.add(todo)

        todo.toggle()
        repo.update(todo)
        result = repo.get(todo.id)

        assert result is not None
        assert result.completed is True

    def test_delete_existing(self) -> None:
        """Deleting an existing todo returns True."""
        repo = InMemoryTodoRepository()
        todo = Todo(text="Test")
        repo.add(todo)

        result = repo.delete(todo.id)

        assert result is True
        assert repo.get(todo.id) is None

    def test_delete_not_found(self) -> None:
        """Deleting a non-existent todo returns False."""
        repo = InMemoryTodoRepository()

        result = repo.delete(uuid4())

        assert result is False


class TestSQLiteTodoRepository:
    """Tests for SQLiteTodoRepository."""

    @pytest.fixture
    def db_path(self) -> Path:
        """Create a temporary database file."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            return Path(f.name)

    def test_add_and_get(self, db_path: Path) -> None:
        """Can add a todo and retrieve it."""
        repo = SQLiteTodoRepository(db_path)
        todo = Todo(text="Test")

        repo.add(todo)
        result = repo.get(todo.id)

        assert result is not None
        assert result.text == "Test"
        assert result.id == todo.id

    def test_get_not_found(self, db_path: Path) -> None:
        """Getting a non-existent todo returns None."""
        repo = SQLiteTodoRepository(db_path)

        result = repo.get(uuid4())

        assert result is None

    def test_list_all_empty(self, db_path: Path) -> None:
        """Listing empty repo returns empty list."""
        repo = SQLiteTodoRepository(db_path)

        result = repo.list_all()

        assert result == []

    def test_list_all_returns_todos(self, db_path: Path) -> None:
        """Listing returns all added todos."""
        repo = SQLiteTodoRepository(db_path)
        todo1 = Todo(text="First")
        todo2 = Todo(text="Second")
        repo.add(todo1)
        repo.add(todo2)

        result = repo.list_all()

        assert len(result) == 2

    def test_update(self, db_path: Path) -> None:
        """Updating a todo persists changes."""
        repo = SQLiteTodoRepository(db_path)
        todo = Todo(text="Test")
        repo.add(todo)

        todo.toggle()
        repo.update(todo)
        result = repo.get(todo.id)

        assert result is not None
        assert result.completed is True

    def test_delete_existing(self, db_path: Path) -> None:
        """Deleting an existing todo returns True."""
        repo = SQLiteTodoRepository(db_path)
        todo = Todo(text="Test")
        repo.add(todo)

        result = repo.delete(todo.id)

        assert result is True
        assert repo.get(todo.id) is None

    def test_delete_not_found(self, db_path: Path) -> None:
        """Deleting a non-existent todo returns False."""
        repo = SQLiteTodoRepository(db_path)

        result = repo.delete(uuid4())

        assert result is False

    def test_persistence_across_instances(self, db_path: Path) -> None:
        """Data persists when creating a new repository instance."""
        repo1 = SQLiteTodoRepository(db_path)
        todo = Todo(text="Persistent")
        repo1.add(todo)

        repo2 = SQLiteTodoRepository(db_path)
        result = repo2.get(todo.id)

        assert result is not None
        assert result.text == "Persistent"
