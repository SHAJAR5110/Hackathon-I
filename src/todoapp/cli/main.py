"""CLI entry point, argument parser, and command router."""

import argparse
import sys
from typing import Callable, Dict, Optional

from todoapp.cli.commands import (
    add_command,
    delete_command,
    list_command,
    mark_complete_command,
    update_command,
)
from todoapp.core.store import TaskStore
from todoapp.utils.helpers import exit_with_error

# Global task store (singleton for application lifetime)
_store: Optional[TaskStore] = None


def get_store() -> TaskStore:
    """Get the global task store instance.

    Returns:
        TaskStore instance
    """
    global _store
    if _store is None:
        _store = TaskStore()
    return _store


def create_parser() -> argparse.ArgumentParser:
    """Create and configure argument parser with subcommands.

    Returns:
        Configured ArgumentParser with all subcommands
    """
    parser = argparse.ArgumentParser(
        prog="todoapp",
        description="In-memory command-line todo application",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todoapp add "Buy groceries" --description "milk, eggs, bread"
  todoapp list
  todoapp list --json
  todoapp mark-complete 1
  todoapp update 1 --title "New title"
  todoapp delete 1
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Add command
    add_parser = subparsers.add_parser("add", help="Create a new task")
    add_parser.add_argument("title", help="Task title (required)")
    add_parser.add_argument("--description", "-d", default="", help="Task description (optional)")

    # List command
    list_parser = subparsers.add_parser("list", help="View all tasks")
    list_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # Mark-complete command
    complete_parser = subparsers.add_parser("mark-complete", help="Toggle task completion status")
    complete_parser.add_argument("id", help="Task ID to mark complete")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task's details")
    update_parser.add_argument("id", help="Task ID to update")
    update_parser.add_argument("--title", "-t", help="New task title")
    update_parser.add_argument("--description", "-d", dest="desc", help="New task description")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Remove a task")
    delete_parser.add_argument("id", help="Task ID to delete")

    return parser


def create_router() -> Dict[str, Callable]:
    """Create command router mapping command names to handler functions.

    Returns:
        Dictionary mapping command names to handler callables
    """
    return {
        "add": add_command,
        "list": list_command,
        "mark-complete": mark_complete_command,
        "update": update_command,
        "delete": delete_command,
    }


def main() -> None:
    """CLI entry point - parse arguments, route to handler, execute command."""
    parser = create_parser()
    args = parser.parse_args()

    # Handle no-command case
    if not args.command:
        parser.print_help()
        sys.exit(0)

    # Get command handler
    router = create_router()
    handler = router.get(args.command)

    if not handler:
        exit_with_error(f"Unknown command: {args.command}")

    # Execute command
    try:
        store = get_store()
        handler(store, args)
    except Exception as e:
        exit_with_error(str(e))


if __name__ == "__main__":
    main()
