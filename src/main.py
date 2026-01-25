"""Composition root - wire up dependencies and start the application."""

import uvicorn

from src.adapters.repository import SQLiteTodoRepository
from src.adapters.web import create_app
from src.use_cases.todo_service import TodoService


def main() -> None:
    """Create and run the application."""
    repository = SQLiteTodoRepository("todos.db")
    service = TodoService(repository)
    app = create_app(service)
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":  # pragma: no cover
    main()
