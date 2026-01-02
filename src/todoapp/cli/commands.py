"""Command handlers for CLI operations."""

import argparse
import sys
from typing import Any

from todoapp.core.store import TaskStore
from todoapp.utils.helpers import (
    exit_with_error,
    format_error_message,
    format_human_readable_list,
    format_json_list,
    format_single_task,
    validate_description,
    validate_id,
    validate_title,
)


def add_command(store: TaskStore, args: argparse.Namespace) -> None:
    """Handle 'add' command - create a new task.

    Args:
        store: TaskStore instance
        args: Parsed arguments with 'title' and optional 'description'

    Exits:
        With code 0 on success
        With code 1 on validation error
    """
    try:
        title = validate_title(args.title)
        description = validate_description(args.description)

        task = store.add(title, description)
        print(f"Task created with ID {task.id}: {task.title}")
        sys.exit(0)
    except ValueError as e:
        exit_with_error(format_error_message(e))


def list_command(store: TaskStore, args: argparse.Namespace) -> None:
    """Handle 'list' command - view all tasks.

    Args:
        store: TaskStore instance
        args: Parsed arguments with optional 'json' flag

    Exits:
        With code 0 on success
        With code 1 on error
    """
    try:
        tasks = store.list()

        if args.json:
            output = format_json_list(tasks)
        else:
            output = format_human_readable_list(tasks)

        print(output)
        sys.exit(0)
    except Exception as e:
        exit_with_error(format_error_message(e))


def mark_complete_command(store: TaskStore, args: argparse.Namespace) -> None:
    """Handle 'mark-complete' command - toggle task completion status.

    Args:
        store: TaskStore instance
        args: Parsed arguments with 'id'

    Exits:
        With code 0 on success
        With code 1 on error (task not found, invalid ID)
    """
    try:
        task_id = validate_id(args.id)
        task = store.mark_complete(task_id, toggle=True)
        status_str = "completed" if task.completed else "incomplete"
        print(f"Task #{task.id} marked as {status_str}")
        sys.exit(0)
    except ValueError as e:
        exit_with_error(format_error_message(e))


def update_command(store: TaskStore, args: argparse.Namespace) -> None:
    """Handle 'update' command - modify task title and/or description.

    Args:
        store: TaskStore instance
        args: Parsed arguments with 'id' and optional 'title'/'desc'

    Exits:
        With code 0 on success
        With code 1 on error (task not found, validation error)
    """
    try:
        task_id = validate_id(args.id)

        # Validate provided fields (None means don't update)
        title = None
        description = None

        if hasattr(args, "title") and args.title is not None:
            title = validate_title(args.title)
        if hasattr(args, "desc") and args.desc is not None:
            description = validate_description(args.desc)

        task = store.update(task_id, title=title, description=description)
        print(f"Task #{task.id} updated successfully")
        print(format_single_task(task))
        sys.exit(0)
    except ValueError as e:
        exit_with_error(format_error_message(e))


def delete_command(store: TaskStore, args: argparse.Namespace) -> None:
    """Handle 'delete' command - remove a task.

    Args:
        store: TaskStore instance
        args: Parsed arguments with 'id'

    Exits:
        With code 0 on success
        With code 1 on error (task not found, invalid ID)
    """
    try:
        task_id = validate_id(args.id)
        store.delete(task_id)
        print(f"Task #{task_id} deleted successfully")
        sys.exit(0)
    except ValueError as e:
        exit_with_error(format_error_message(e))
