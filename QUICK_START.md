# TODO APP - Quick Start Guide

## Bilkul Simple! Just Run It:

```bash
uv run python run_app.py
```

That's it! App will open in console with a menu.

---

## What You'll See:

```
==================================================
  WELCOME TO TODO APP!
==================================================

This is an interactive console todo application.
You can add, view, update, and delete tasks.


==================================================
        TODO APP - MAIN MENU
==================================================
1. Add Task
2. View All Tasks
3. Mark Task Complete/Incomplete
4. Update Task
5. Delete Task
6. Exit
==================================================
Enter your choice (1-6):
```

---

## How to Use:

### 1. Add Task (Press 1)
```
Enter your choice (1-6): 1
--- ADD TASK ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): milk, eggs, bread

[SUCCESS] Task #1 created: Buy groceries
```

### 2. View All Tasks (Press 2)
```
Enter your choice (1-6): 2
--- VIEW ALL TASKS ---

ID   Status   Title                    Description
1    [ ]      Buy groceries            milk, eggs, bread
2    [ ]      Review report            (empty)
```

### 3. Mark Complete (Press 3)
```
Enter your choice (1-6): 3
--- MARK TASK COMPLETE/INCOMPLETE ---
Enter task ID: 1

[SUCCESS] Task #1 marked as COMPLETED
```

### 4. Update Task (Press 4)
```
Enter your choice (1-6): 4
--- UPDATE TASK ---
Enter task ID: 1
Current title: Buy groceries
Current description: milk, eggs, bread

Enter new title (press Enter to keep current): Buy groceries and cook dinner
Enter new description (press Enter to keep current):

[SUCCESS] Task #1 updated!
```

### 5. Delete Task (Press 5)
```
Enter your choice (1-6): 5
--- DELETE TASK ---
Enter task ID to delete: 1
Are you sure you want to delete task #1? (yes/no): yes

[SUCCESS] Task #1 deleted!
```

### 6. Exit (Press 6)
```
Enter your choice (1-6): 6

[INFO] Goodbye! Exiting...
```

---

## Simple Example Walkthrough:

```bash
$ uv run python run_app.py

Enter your choice (1-6): 1
--- ADD TASK ---
Enter task title: Buy milk
Enter task description (optional, press Enter to skip): For breakfast

[SUCCESS] Task #1 created: Buy milk

Press Enter to continue...

Enter your choice (1-6): 1
--- ADD TASK ---
Enter task title: Study Python
Enter task description (optional, press Enter to skip):

[SUCCESS] Task #2 created: Study Python

Press Enter to continue...

Enter your choice (1-6): 2
--- VIEW ALL TASKS ---

ID   Status   Title                    Description
1    [ ]      Buy milk                 For breakfast
2    [ ]      Study Python             (empty)

Press Enter to continue...

Enter your choice (1-6): 3
--- MARK TASK COMPLETE/INCOMPLETE ---
Enter task ID: 1

[SUCCESS] Task #1 marked as COMPLETED

Press Enter to continue...

Enter your choice (1-6): 2
--- VIEW ALL TASKS ---

ID   Status   Title                    Description
1    [✓]      Buy milk                 For breakfast
2    [ ]      Study Python             (empty)

Press Enter to continue...

Enter your choice (1-6): 6

[INFO] Goodbye! Exiting...
```

---

## That's All!

Just:
1. Run: `uv run python run_app.py`
2. Enter menu choice (1-6)
3. Follow the prompts
4. Press Enter after each action
5. Exit when done (press 6)

**Simple console app! No fancy stuff!** 🎯

---

## Requirements:

- Python 3.13+
- UV (package manager)

Install UV:
```bash
pip install uv
```

Then run:
```bash
uv sync
uv run python run_app.py
```

That's it!
