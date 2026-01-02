"""Task model for todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique integer identifier (auto-assigned)
        title: Required task title (non-empty string, max 500 chars)
        description: Optional task description (max 2000 chars)
        completed: Task completion status (default: False)
        created_at: ISO 8601 timestamp of creation (immutable)
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate task fields after initialization."""
        if not self.title or not isinstance(self.title, str):
            raise ValueError("title is required and must be a non-empty string")
        if len(self.title) > 500:
            raise ValueError("title must not exceed 500 characters")
        if not isinstance(self.description, str):
            raise ValueError("description must be a string")
        if len(self.description) > 2000:
            raise ValueError("description must not exceed 2000 characters")
        if not isinstance(self.completed, bool):
            raise ValueError("completed must be a boolean")

    def to_dict(self) -> dict:
        """Convert Task to dictionary for JSON serialization.

        Returns:
            Dictionary with all task fields, datetime formatted as ISO 8601 string
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
        }
