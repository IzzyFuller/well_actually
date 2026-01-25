"""Repository implementations for todo persistence."""

import sqlite3
from datetime import datetime
from pathlib import Path
from uuid import UUID

from src.core.entities import Todo


class InMemoryTodoRepository:
    """In-memory repository for testing."""

    def __init__(self) -> None:
        self._todos: dict[UUID, Todo] = {}

    def add(self, todo: Todo) -> None:
        """Add a todo to the repository."""
        self._todos[todo.id] = todo

    def get(self, todo_id: UUID) -> Todo | None:
        """Get a todo by ID."""
        return self._todos.get(todo_id)

    def list_all(self) -> list[Todo]:
        """List all todos."""
        return list(self._todos.values())

    def update(self, todo: Todo) -> None:
        """Update an existing todo."""
        self._todos[todo.id] = todo

    def delete(self, todo_id: UUID) -> bool:
        """Delete a todo by ID."""
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False


class SQLiteTodoRepository:
    """SQLite repository for persistent storage."""

    def __init__(self, db_path: Path | str = "todos.db") -> None:
        self._db_path = str(db_path)
        self._init_db()

    def _init_db(self) -> None:
        """Initialize the database schema."""
        with sqlite3.connect(self._db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS todos (
                    id TEXT PRIMARY KEY,
                    text TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def add(self, todo: Todo) -> None:
        """Add a todo to the repository."""
        with sqlite3.connect(self._db_path) as conn:
            conn.execute(
                "INSERT INTO todos (id, text, completed, created_at) VALUES (?, ?, ?, ?)",
                (str(todo.id), todo.text, int(todo.completed), todo.created_at.isoformat()),
            )
            conn.commit()

    def get(self, todo_id: UUID) -> Todo | None:
        """Get a todo by ID."""
        with sqlite3.connect(self._db_path) as conn:
            query = "SELECT id, text, completed, created_at FROM todos WHERE id = ?"
            cursor = conn.execute(query, (str(todo_id),))
            row = cursor.fetchone()
            if row is None:
                return None
            return self._row_to_todo(row)

    def list_all(self) -> list[Todo]:
        """List all todos."""
        with sqlite3.connect(self._db_path) as conn:
            query = "SELECT id, text, completed, created_at FROM todos ORDER BY created_at"
            cursor = conn.execute(query)
            return [self._row_to_todo(row) for row in cursor.fetchall()]

    def update(self, todo: Todo) -> None:
        """Update an existing todo."""
        with sqlite3.connect(self._db_path) as conn:
            conn.execute(
                "UPDATE todos SET text = ?, completed = ?, created_at = ? WHERE id = ?",
                (todo.text, int(todo.completed), todo.created_at.isoformat(), str(todo.id)),
            )
            conn.commit()

    def delete(self, todo_id: UUID) -> bool:
        """Delete a todo by ID."""
        with sqlite3.connect(self._db_path) as conn:
            cursor = conn.execute("DELETE FROM todos WHERE id = ?", (str(todo_id),))
            conn.commit()
            return cursor.rowcount > 0

    @staticmethod
    def _row_to_todo(row: tuple) -> Todo:
        """Convert a database row to a Todo entity."""
        return Todo(
            id=UUID(row[0]),
            text=row[1],
            completed=bool(row[2]),
            created_at=datetime.fromisoformat(row[3]),
        )
