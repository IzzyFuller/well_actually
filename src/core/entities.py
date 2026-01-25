"""Domain entities for the todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class Todo:
    """A todo item in the domain."""

    text: str
    id: UUID = field(default_factory=uuid4)
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def toggle(self) -> None:
        """Toggle the completion status of the todo."""
        self.completed = not self.completed
