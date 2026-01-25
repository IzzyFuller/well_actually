"""Tests for the web adapter - parameterized across repository adapters."""

from unittest.mock import patch
from uuid import uuid4

from fastapi.testclient import TestClient

from src.main import main


class TestMain:
    """Test the composition root wiring."""

    def test_main_wires_and_runs(self) -> None:
        """Main wires repo -> service -> app and runs server."""
        with patch("src.main.uvicorn.run") as mock_run:
            main()
            mock_run.assert_called_once()
            assert mock_run.call_args[1]["host"] == "0.0.0.0"
            assert mock_run.call_args[1]["port"] == 8000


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
