"""In-memory task storage implementation."""

from typing import List, Optional

from todoapp.core.task import Task


class TaskStore:
    """In-memory storage for tasks with CRUD operations.

    Manages a list of Task objects in memory with auto-incrementing ID generation.
    All operations are synchronous and thread-unsafe (by design for Phase I).

    Attributes:
        _tasks: Internal list of Task objects
        _next_id: Next available task ID
    """

    def __init__(self) -> None:
        """Initialize empty task store."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """Add a new task to the store.

        Args:
            title: Required task title (validated by Task.__post_init__)
            description: Optional task description (default: empty string)

        Returns:
            Created Task object with auto-assigned ID

        Raises:
            ValueError: If title is invalid or empty
        """
        task = Task(id=self._next_id, title=title, description=description)
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: Task ID to retrieve

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def list(self) -> List[Task]:
        """Retrieve all tasks in the store.

        Returns:
            List of all Task objects, ordered by creation date
        """
        return sorted(self._tasks, key=lambda t: t.created_at)

    def update(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: ID of task to update
            title: New title (if None, preserved unchanged)
            description: New description (if None, preserved unchanged)

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found or validation fails
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task not found (ID: {task_id})")

        # Update only provided fields
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        # Re-validate the updated task
        try:
            task.__post_init__()
        except ValueError as e:
            raise ValueError(f"Validation failed: {e}")

        return task

    def delete(self, task_id: int) -> None:
        """Delete a task from the store.

        Args:
            task_id: ID of task to delete

        Raises:
            ValueError: If task not found
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task not found (ID: {task_id})")
        self._tasks.remove(task)

    def mark_complete(self, task_id: int, toggle: bool = True) -> Task:
        """Toggle or set task completion status.

        Args:
            task_id: ID of task to update
            toggle: If True, toggle completion; if False, set to True

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task not found (ID: {task_id})")

        if toggle:
            task.completed = not task.completed
        else:
            task.completed = True

        return task
