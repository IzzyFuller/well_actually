"""Shared test fixtures with parameterized repository adapters."""

from collections.abc import Iterator
from pathlib import Path
from typing import Literal

import pytest
from fastapi.testclient import TestClient

from src.adapters.repository import InMemoryTodoRepository, SQLiteTodoRepository
from src.adapters.web import create_app
from src.core.ports import TodoRepository
from src.use_cases.todo_service import TodoService

AdapterType = Literal["in_memory", "sqlite"]


@pytest.fixture(params=["in_memory", "sqlite"])
def repo(request: pytest.FixtureRequest, tmp_path: Path) -> Iterator[TodoRepository]:
    """Parameterized repository fixture - runs tests with both adapters."""
    adapter_type: AdapterType = request.param
    if adapter_type == "in_memory":
        yield InMemoryTodoRepository()
    else:
        db_file = tmp_path / "test.db"
        yield SQLiteTodoRepository(db_file)


@pytest.fixture
def service(repo: TodoRepository) -> TodoService:
    """TodoService wired to the parameterized repository."""
    return TodoService(repo)


@pytest.fixture
def client(service: TodoService) -> TestClient:
    """Test client with full wiring: repo -> service -> app.

    This fixture tests the same composition pattern as main.py.
    """
    app = create_app(service)
    return TestClient(app)
