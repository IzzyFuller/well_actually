"""Tests for the web adapter."""

from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from src.adapters.repository import InMemoryTodoRepository
from src.adapters.web import create_app
from src.use_cases.todo_service import TodoService


@pytest.fixture
def client() -> TestClient:
    """Create a test client with in-memory repository."""
    repo = InMemoryTodoRepository()
    service = TodoService(repo)
    app = create_app(service)
    return TestClient(app)


class TestWebAdapter:
    """Tests for the FastAPI web adapter."""

    def test_index_returns_html(self, client: TestClient) -> None:
        """Index route returns HTML page."""
        response = client.get("/")

        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "Todo App" in response.text

    def test_create_todo(self, client: TestClient) -> None:
        """POST /api/todos creates a new todo."""
        response = client.post("/api/todos", json={"text": "Test todo"})

        assert response.status_code == 200
        data = response.json()
        assert data["text"] == "Test todo"
        assert data["completed"] is False
        assert "id" in data

    def test_list_todos_empty(self, client: TestClient) -> None:
        """GET /api/todos returns empty list initially."""
        response = client.get("/api/todos")

        assert response.status_code == 200
        assert response.json() == []

    def test_list_todos_returns_created(self, client: TestClient) -> None:
        """GET /api/todos returns created todos."""
        client.post("/api/todos", json={"text": "First"})
        client.post("/api/todos", json={"text": "Second"})

        response = client.get("/api/todos")

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        texts = [t["text"] for t in data]
        assert "First" in texts
        assert "Second" in texts

    def test_toggle_todo(self, client: TestClient) -> None:
        """PATCH /api/todos/{id}/toggle toggles completion."""
        create_response = client.post("/api/todos", json={"text": "Test"})
        todo_id = create_response.json()["id"]

        response = client.patch(f"/api/todos/{todo_id}/toggle")

        assert response.status_code == 200
        assert response.json()["completed"] is True

    def test_toggle_todo_not_found(self, client: TestClient) -> None:
        """PATCH /api/todos/{id}/toggle returns 404 for unknown id."""
        fake_id = str(uuid4())

        response = client.patch(f"/api/todos/{fake_id}/toggle")

        assert response.status_code == 404

    def test_delete_todo(self, client: TestClient) -> None:
        """DELETE /api/todos/{id} removes the todo."""
        create_response = client.post("/api/todos", json={"text": "Test"})
        todo_id = create_response.json()["id"]

        response = client.delete(f"/api/todos/{todo_id}")

        assert response.status_code == 200
        assert response.json()["deleted"] is True

        # Verify it's gone
        list_response = client.get("/api/todos")
        assert len(list_response.json()) == 0

    def test_delete_todo_not_found(self, client: TestClient) -> None:
        """DELETE /api/todos/{id} returns 404 for unknown id."""
        fake_id = str(uuid4())

        response = client.delete(f"/api/todos/{fake_id}")

        assert response.status_code == 404
