"""Interactive console menu for todo app."""

import sys
from todoapp.core.store import TaskStore
from todoapp.utils.helpers import (
    format_human_readable_list,
    format_json_list,
    validate_title,
    validate_description,
    validate_id,
)


def clear_screen() -> None:
    """Clear console screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def display_menu() -> None:
    """Display main menu."""
    print("\n" + "=" * 50)
    print("        TODO APP - MAIN MENU")
    print("=" * 50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task Complete/Incomplete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    print("=" * 50)


def add_task(store: TaskStore) -> None:
    """Add a new task."""
    print("\n--- ADD TASK ---")
    try:
        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Title cannot be empty!")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()

        task = store.add(title, description)
        print(f"\n[SUCCESS] Task #{task.id} created: {task.title}")
    except ValueError as e:
        print(f"[ERROR] {e}")
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")


def view_tasks(store: TaskStore) -> None:
    """View all tasks."""
    print("\n--- VIEW ALL TASKS ---")
    tasks = store.list()

    if not tasks:
        print("No tasks yet!")
        return

    print(format_human_readable_list(tasks))


def mark_complete(store: TaskStore) -> None:
    """Mark task as complete/incomplete."""
    print("\n--- MARK TASK COMPLETE/INCOMPLETE ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
        task = store.get(task_id)

        if not task:
            print(f"[ERROR] Task #{task_id} not found!")
            return

        store.mark_complete(task_id, toggle=True)
        status = "COMPLETED" if task.completed else "INCOMPLETE"
        print(f"\n[SUCCESS] Task #{task_id} marked as {status}")
    except ValueError:
        print("[ERROR] Invalid task ID!")
    except Exception as e:
        print(f"[ERROR] {e}")


def update_task(store: TaskStore) -> None:
    """Update task title/description."""
    print("\n--- UPDATE TASK ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
        task = store.get(task_id)

        if not task:
            print(f"[ERROR] Task #{task_id} not found!")
            return

        print(f"Current title: {task.title}")
        print(f"Current description: {task.description}")

        new_title = input("\nEnter new title (press Enter to keep current): ").strip()
        new_description = input("Enter new description (press Enter to keep current): ").strip()

        # Only update if provided
        if new_title or new_description:
            store.update(
                task_id,
                title=new_title if new_title else None,
                description=new_description if new_description else None
            )
            print(f"\n[SUCCESS] Task #{task_id} updated!")
        else:
            print("No changes made.")
    except ValueError:
        print("[ERROR] Invalid input!")
    except Exception as e:
        print(f"[ERROR] {e}")


def delete_task(store: TaskStore) -> None:
    """Delete a task."""
    print("\n--- DELETE TASK ---")
    try:
        task_id = int(input("Enter task ID to delete: ").strip())
        task = store.get(task_id)

        if not task:
            print(f"[ERROR] Task #{task_id} not found!")
            return

        confirm = input(f"Are you sure you want to delete task #{task_id}? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            store.delete(task_id)
            print(f"\n[SUCCESS] Task #{task_id} deleted!")
        else:
            print("Deletion cancelled.")
    except ValueError:
        print("[ERROR] Invalid task ID!")
    except Exception as e:
        print(f"[ERROR] {e}")


def run_interactive(store: TaskStore) -> None:
    """Run interactive menu loop."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_task(store)
        elif choice == '2':
            view_tasks(store)
        elif choice == '3':
            mark_complete(store)
        elif choice == '4':
            update_task(store)
        elif choice == '5':
            delete_task(store)
        elif choice == '6':
            print("\n[INFO] Goodbye! Exiting...")
            break
        else:
            print("\n[ERROR] Invalid choice! Please enter 1-6.")

        input("\nPress Enter to continue...")


def main() -> None:
    """Interactive app entry point."""
    store = TaskStore()

    print("\n" + "=" * 50)
    print("  WELCOME TO TODO APP!")
    print("=" * 50)
    print("\nThis is an interactive console todo application.")
    print("You can add, view, update, and delete tasks.\n")

    try:
        run_interactive(store)
    except KeyboardInterrupt:
        print("\n\n[INFO] App terminated by user.")
        sys.exit(0)


if __name__ == "__main__":
    main()
