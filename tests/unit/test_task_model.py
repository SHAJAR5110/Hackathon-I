"""Unit tests for Task model."""

import pytest
from datetime import datetime

from todoapp.core.task import Task


class TestTaskInit:
    """Test Task model initialization and validation."""

    def test_task_creation_with_all_fields(self) -> None:
        """Test creating a task with all fields specified."""
        task = Task(id=1, title="Buy groceries", description="milk and bread")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "milk and bread"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_title_only(self) -> None:
        """Test creating a task with only required title field."""
        task = Task(id=2, title="Review report")
        assert task.id == 2
        assert task.title == "Review report"
        assert task.description == ""
        assert task.completed is False

    def test_task_creation_with_empty_description(self) -> None:
        """Test creating a task with explicit empty description."""
        task = Task(id=3, title="Task 3", description="")
        assert task.description == ""

    def test_task_requires_title(self) -> None:
        """Test that task title is required and cannot be empty."""
        with pytest.raises(ValueError, match="title is required"):
            Task(id=1, title="")

    def test_task_title_cannot_be_none(self) -> None:
        """Test that task title cannot be None."""
        with pytest.raises(ValueError, match="title is required"):
            Task(id=1, title=None)  # type: ignore

    def test_task_title_max_length(self) -> None:
        """Test that task title cannot exceed 500 characters."""
        long_title = "x" * 501
        with pytest.raises(ValueError, match="must not exceed 500 characters"):
            Task(id=1, title=long_title)

    def test_task_title_at_max_length(self) -> None:
        """Test that task title can be exactly 500 characters."""
        max_title = "x" * 500
        task = Task(id=1, title=max_title)
        assert len(task.title) == 500

    def test_task_description_max_length(self) -> None:
        """Test that task description cannot exceed 2000 characters."""
        long_description = "x" * 2001
        with pytest.raises(ValueError, match="must not exceed 2000 characters"):
            Task(id=1, title="Test", description=long_description)

    def test_task_description_at_max_length(self) -> None:
        """Test that task description can be exactly 2000 characters."""
        max_description = "x" * 2000
        task = Task(id=1, title="Test", description=max_description)
        assert len(task.description) == 2000

    def test_task_completed_default_is_false(self) -> None:
        """Test that completed status defaults to False."""
        task = Task(id=1, title="Test")
        assert task.completed is False

    def test_task_completed_can_be_set(self) -> None:
        """Test that completed status can be set."""
        task = Task(id=1, title="Test", completed=True)
        assert task.completed is True

    def test_task_created_at_is_immutable(self) -> None:
        """Test that created_at timestamp is set at creation time."""
        before = datetime.now()
        task = Task(id=1, title="Test")
        after = datetime.now()
        assert before <= task.created_at <= after


class TestTaskToDict:
    """Test Task.to_dict() conversion for JSON serialization."""

    def test_to_dict_includes_all_fields(self) -> None:
        """Test that to_dict includes all task fields."""
        task = Task(id=1, title="Test", description="desc", completed=False)
        result = task.to_dict()
        assert result["id"] == 1
        assert result["title"] == "Test"
        assert result["description"] == "desc"
        assert result["completed"] is False
        assert "created_at" in result

    def test_to_dict_datetime_is_iso_format(self) -> None:
        """Test that created_at is converted to ISO 8601 string."""
        task = Task(id=1, title="Test")
        result = task.to_dict()
        # ISO 8601 format: YYYY-MM-DDTHH:MM:SS.mmmmmm
        assert isinstance(result["created_at"], str)
        assert "T" in result["created_at"]  # ISO 8601 format has T separator

    def test_to_dict_completed_true(self) -> None:
        """Test to_dict with completed status True."""
        task = Task(id=1, title="Test", completed=True)
        result = task.to_dict()
        assert result["completed"] is True
