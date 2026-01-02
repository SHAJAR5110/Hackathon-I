"""Utility functions for validation, formatting, and error handling."""

import json
import sys
from typing import List, Optional

from todoapp.core.task import Task


# ============================================================================
# Validation Helpers (T008)
# ============================================================================


def validate_title(title: Optional[str]) -> str:
    """Validate and return task title.

    Args:
        title: Title to validate

    Returns:
        Validated title string

    Raises:
        ValueError: If title is invalid
    """
    if not title:
        raise ValueError("title is required")
    if not isinstance(title, str):
        raise ValueError("title must be a string")
    if len(title) > 500:
        raise ValueError("title must not exceed 500 characters")
    return title.strip()


def validate_description(description: Optional[str]) -> str:
    """Validate and return task description.

    Args:
        description: Description to validate

    Returns:
        Validated description string (may be empty)

    Raises:
        ValueError: If description is invalid
    """
    if description is None:
        return ""
    if not isinstance(description, str):
        raise ValueError("description must be a string")
    if len(description) > 2000:
        raise ValueError("description must not exceed 2000 characters")
    return description.strip()


def validate_id(task_id: Optional[str]) -> int:
    """Validate and return task ID as integer.

    Args:
        task_id: Task ID to validate (string from CLI args)

    Returns:
        Validated task ID as integer

    Raises:
        ValueError: If ID is invalid or not a positive integer
    """
    if not task_id:
        raise ValueError("task ID is required")
    try:
        task_id_int = int(task_id)
        if task_id_int <= 0:
            raise ValueError("task ID must be a positive integer")
        return task_id_int
    except ValueError as e:
        raise ValueError(f"task ID must be a positive integer: {e}")


def format_error_message(error: Exception) -> str:
    """Format an error message for display.

    Args:
        error: Exception to format

    Returns:
        Formatted error message string
    """
    error_msg = str(error)
    if not error_msg.startswith("Error:"):
        return f"Error: {error_msg}"
    return error_msg


# ============================================================================
# Output Formatters (T009)
# ============================================================================


def create_status_indicator(completed: bool) -> str:
    """Create a status indicator for task completion.

    Args:
        completed: Task completion status

    Returns:
        String indicator: "[✓]" for complete, "[ ]" for incomplete
    """
    return "[✓]" if completed else "[ ]"


def format_single_task(task: Task) -> str:
    """Format a single task for human-readable display.

    Args:
        task: Task to format

    Returns:
        Formatted task string
    """
    status = create_status_indicator(task.completed)
    created_str = task.created_at.strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"{status} Task #{task.id}: {task.title}\n"
        f"   Description: {task.description or '(none)'}\n"
        f"   Created: {created_str}"
    )


def format_human_readable_list(tasks: List[Task]) -> str:
    """Format task list for human-readable console output.

    Args:
        tasks: List of tasks to format

    Returns:
        Formatted table as string

    Raises:
        ValueError: If tasks list is invalid
    """
    if not tasks:
        return "No tasks yet."

    # Build header
    lines = []
    lines.append("")
    lines.append(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description':<40}")
    lines.append("-" * 82)

    # Add task rows
    for task in tasks:
        status = create_status_indicator(task.completed)
        title = task.title[:29]  # Truncate for display
        desc = (task.description[:39] + "...") if len(task.description) > 39 else task.description
        lines.append(f"{task.id:<4} {status:<8} {title:<30} {desc:<40}")

    lines.append("")
    return "\n".join(lines)


def format_json_list(tasks: List[Task]) -> str:
    """Format task list as valid JSON array.

    Args:
        tasks: List of tasks to format

    Returns:
        JSON-formatted string (valid JSON array)
    """
    task_dicts = [task.to_dict() for task in tasks]
    return json.dumps(task_dicts, indent=2)


# ============================================================================
# Error Output Helpers
# ============================================================================


def print_error(message: str) -> None:
    """Print error message to stderr.

    Args:
        message: Error message to print
    """
    print(f"Error: {message}", file=sys.stderr)


def exit_with_error(message: str) -> None:
    """Print error message and exit with code 1.

    Args:
        message: Error message to print
    """
    print_error(message)
    sys.exit(1)
