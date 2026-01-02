"""Unit tests for TaskStore operations."""

import pytest
from datetime import datetime

from todoapp.core.store import TaskStore
from todoapp.core.task import Task


class TestTaskStoreInit:
    """Test TaskStore initialization."""

    def test_init_creates_empty_store(self) -> None:
        """Test that TaskStore initializes with empty task list."""
        store = TaskStore()
        assert store.list() == []

    def test_init_sets_next_id_to_one(self) -> None:
        """Test that TaskStore initializes with next_id = 1."""
        store = TaskStore()
        # Access private attribute for testing (implementation detail verification)
        assert store._next_id == 1


class TestTaskStoreAdd:
    """Test TaskStore.add() method for User Story 1 (T014)."""

    @pytest.fixture
    def store(self) -> TaskStore:
        """Provide a fresh TaskStore for each test.

        Returns:
            Empty TaskStore instance
        """
        return TaskStore()

    def test_add_with_full_fields(self, store: TaskStore) -> None:
        """Test adding task with both title and description.

        Acceptance: Add task with title and description → stored in memory
        and available immediately
        """
        task = store.add(title="Buy groceries", description="milk, eggs, bread")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "milk, eggs, bread"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_add_with_title_only(self, store: TaskStore) -> None:
        """Test adding task with only title (no description).

        Acceptance: Add task with only title → created successfully with
        empty description
        """
        task = store.add(title="Review report")

        assert task.id == 1
        assert task.title == "Review report"
        assert task.description == ""
        assert task.completed is False

    def test_add_assigns_unique_id(self, store: TaskStore) -> None:
        """Test that each task gets a unique auto-incrementing ID.

        Acceptance: Add multiple tasks → each assigned unique ID
        """
        task1 = store.add(title="Task 1")
        task2 = store.add(title="Task 2")
        task3 = store.add(title="Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_returns_created_task(self, store: TaskStore) -> None:
        """Test that add() returns the newly created Task object."""
        task = store.add(title="Test Task", description="Test Description")

        assert isinstance(task, Task)
        assert task.title == "Test Task"
        assert task.description == "Test Description"

    def test_add_multiple_tasks_all_remain_in_list(self, store: TaskStore) -> None:
        """Test adding multiple tasks maintains all tasks in the store.

        Acceptance: Add multiple tasks → all remain in list
        """
        task1 = store.add(title="Task 1", description="First")
        task2 = store.add(title="Task 2", description="Second")
        task3 = store.add(title="Task 3", description="Third")

        all_tasks = store.list()
        assert len(all_tasks) == 3
        assert task1 in all_tasks
        assert task2 in all_tasks
        assert task3 in all_tasks

    def test_add_with_empty_title_raises_error(self, store: TaskStore) -> None:
        """Test that adding task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="title is required"):
            store.add(title="")

    def test_add_with_none_title_raises_error(self, store: TaskStore) -> None:
        """Test that adding task with None title raises ValueError."""
        with pytest.raises(ValueError, match="title is required"):
            store.add(title=None)  # type: ignore

    def test_add_with_title_exceeding_max_length(self, store: TaskStore) -> None:
        """Test that adding task with title > 500 chars raises ValueError."""
        long_title = "x" * 501
        with pytest.raises(ValueError, match="must not exceed 500 characters"):
            store.add(title=long_title)

    def test_add_with_description_exceeding_max_length(self, store: TaskStore) -> None:
        """Test that adding task with description > 2000 chars raises ValueError."""
        long_description = "x" * 2001
        with pytest.raises(ValueError, match="must not exceed 2000 characters"):
            store.add(title="Valid Title", description=long_description)

    @pytest.mark.parametrize(
        "title,description,expected_title,expected_desc",
        [
            ("Simple", "", "Simple", ""),
            ("Title with spaces", "Description with spaces", "Title with spaces", "Description with spaces"),
            ("Special!@#$%", "Chars&*()_+", "Special!@#$%", "Chars&*()_+"),
            ("Unicode 你好", "Unicode 世界", "Unicode 你好", "Unicode 世界"),
        ],
    )
    def test_add_with_various_valid_inputs(
        self, store: TaskStore, title: str, description: str, expected_title: str, expected_desc: str
    ) -> None:
        """Test adding tasks with various valid title and description inputs."""
        task = store.add(title=title, description=description)
        assert task.title == expected_title
        assert task.description == expected_desc

    def test_add_preserves_task_order_by_creation_time(self, store: TaskStore) -> None:
        """Test that tasks are retrievable in creation order."""
        import time

        task1 = store.add(title="First")
        time.sleep(0.01)  # Small delay to ensure different timestamps
        task2 = store.add(title="Second")
        time.sleep(0.01)
        task3 = store.add(title="Third")

        all_tasks = store.list()
        assert all_tasks[0].id == task1.id
        assert all_tasks[1].id == task2.id
        assert all_tasks[2].id == task3.id


class TestTaskStoreGet:
    """Test TaskStore.get() method."""

    @pytest.fixture
    def store(self) -> TaskStore:
        """Provide a TaskStore with sample tasks."""
        store = TaskStore()
        store.add(title="Task 1")
        store.add(title="Task 2")
        store.add(title="Task 3")
        return store

    def test_get_existing_task(self, store: TaskStore) -> None:
        """Test retrieving an existing task by ID."""
        task = store.get(2)
        assert task is not None
        assert task.id == 2
        assert task.title == "Task 2"

    def test_get_nonexistent_task_returns_none(self, store: TaskStore) -> None:
        """Test that getting a nonexistent task returns None."""
        task = store.get(999)
        assert task is None

    def test_get_from_empty_store_returns_none(self) -> None:
        """Test that getting from an empty store returns None."""
        store = TaskStore()
        task = store.get(1)
        assert task is None


class TestTaskStoreList:
    """Test TaskStore.list() method."""

    def test_list_empty_store(self) -> None:
        """Test listing tasks from an empty store."""
        store = TaskStore()
        tasks = store.list()
        assert tasks == []

    def test_list_with_tasks(self) -> None:
        """Test listing tasks from a populated store."""
        store = TaskStore()
        store.add(title="Task 1")
        store.add(title="Task 2")

        tasks = store.list()
        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_list_returns_sorted_by_created_at(self) -> None:
        """Test that list() returns tasks sorted by creation time."""
        import time

        store = TaskStore()
        task1 = store.add(title="First")
        time.sleep(0.01)
        task2 = store.add(title="Second")
        time.sleep(0.01)
        task3 = store.add(title="Third")

        tasks = store.list()
        assert tasks[0].created_at <= tasks[1].created_at <= tasks[2].created_at
