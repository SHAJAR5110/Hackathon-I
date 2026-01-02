# TodoApp - Phase I: In-Memory Python Console Application

A simple, interactive command-line todo application built with Python 3.13+, UV package manager, and Spec-Driven Development (SDD) methodology.

**GitHub Repository**: [SHAJAR5110/Hackathon-I](https://github.com/SHAJAR5110/Hackathon-I)

---

## ⚡ QUICK START - Run in 2 Steps!

### Step 1: Setup (First Time Only)
```bash
git clone https://github.com/SHAJAR5110/Hackathon-I.git
cd Hackathon-I
uv sync
```

### Step 2: Run the App
```bash
uv run python run_app.py
```

**That's it!** The app will open with an interactive menu.

---

## 📋 Interactive Menu

Once you run the app, you'll see this menu:

```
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

Just **enter 1-6** and follow the prompts!

---

## 📝 Example Usage

```
Enter your choice (1-6): 1
--- ADD TASK ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): milk, eggs, bread

[SUCCESS] Task #1 created: Buy groceries

Press Enter to continue...

Enter your choice (1-6): 2
--- VIEW ALL TASKS ---

ID   Status   Title                    Description
1    [ ]      Buy groceries            milk, eggs, bread

Press Enter to continue...

Enter your choice (1-6): 3
--- MARK TASK COMPLETE/INCOMPLETE ---
Enter task ID: 1

[SUCCESS] Task #1 marked as COMPLETED

Press Enter to continue...

Enter your choice (1-6): 6

[INFO] Goodbye! Exiting...
```

---

## Objective

Build a working console todo application that implements 5 basic-level features using test-first development and spec-driven practices. This is Phase I of the TodoApp project focusing on core MVP functionality with in-memory data storage.

## Features (Phase I - Basic Level)

1. **Add Task** – Create new todo items with title and description
2. **Delete Task** – Remove tasks from the list by ID
3. **Update Task** – Modify existing task details (title, description)
4. **View Task List** – Display all tasks with status indicators
5. **Mark as Complete** – Toggle task completion status (complete/incomplete)

## Technology Stack

- **Language**: Python 3.13+
- **Package Manager**: [UV](https://docs.astral.sh/uv/) - fast Python package installer
- **Testing**: pytest
- **Development Methodology**: Spec-Driven Development (SDD) with Test-First approach
- **Code Quality**: Manual review enforcing clean code principles

## Project Structure

```
.
├── src/
│   └── todoapp/
│       ├── __init__.py           # Package initialization
│       ├── core.py               # Core task management logic
│       ├── cli.py                # Command-line interface
│       └── utils.py              # Helper utilities
├── tests/
│   ├── test_core.py              # Unit tests for task management
│   ├── test_cli.py               # Integration tests for CLI
│   └── test_utils.py             # Tests for utilities
├── .specify/
│   ├── memory/
│   │   └── constitution.md       # Project principles & governance
│   ├── templates/                # SDD templates (spec, plan, tasks, ADR, etc.)
│   ├── scripts/                  # Utility scripts
│   └── commands/                 # Claude Code command definitions
├── specs/                        # Feature specifications & planning
│   └── basic-features/
│       ├── spec.md               # Feature specification
│       ├── plan.md               # Implementation architecture
│       └── tasks.md              # Testable implementation tasks
├── history/
│   ├── prompts/                  # Prompt History Records (PHRs) for traceability
│   └── adr/                      # Architecture Decision Records
├── CLAUDE.md                     # Claude Code agent instructions
├── README.md                     # This file
└── pyproject.toml               # UV project configuration

```

## Getting Started

### Prerequisites

- Python 3.13 or higher
- [UV](https://docs.astral.sh/uv/) package manager

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/SHAJAR5110/Hackathon-I.git
   cd Hackathon-I
   ```

2. **Create virtual environment and install dependencies**:
   ```bash
   uv sync
   ```

3. **Run the application**:
   ```bash
   uv run todoapp
   ```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/todoapp

# Run specific test file
uv run pytest tests/test_core.py
```

## Development Workflow

This project follows Spec-Driven Development (SDD) with strict adherence to the Constitutional principles:

1. **Specification**: Features start with a written spec (`specs/*/spec.md`)
2. **Planning**: Architecture and design documented in `specs/*/plan.md`
3. **Tasks**: Implementation broken into testable tasks in `specs/*/tasks.md`
4. **Test-First**: Write failing tests → implement minimum code → refactor
5. **Review**: Code review validates spec compliance and test coverage (≥80% target)
6. **Documentation**: PHRs maintain traceability of all decisions

### Key Principles (from Constitution v1.0.0)

- **I. In-Memory Core**: No persistence layer in Phase I; clean slate on restart
- **II. Spec-Driven Development**: Every feature has a written specification before coding
- **III. CLI-First Interface**: Text-based command interface; no GUI or web server
- **IV. Test-First Development**: Red-Green-Refactor cycle strictly enforced
- **V. Clean Code & Architecture**: Modular design, single responsibility, minimal dependencies

## Project Governance

- **Constitution**: `.specify/memory/constitution.md` (v1.0.0, ratified 2026-01-02)
- **Claude Code Rules**: `CLAUDE.md` – Instructions for AI-assisted development
- **Decision Records**: `history/adr/` – Architecture Decision Records for significant decisions
- **Prompt History**: `history/prompts/` – Traceability of all AI-assisted work

## Example Commands

Once the application is running, you can use commands like:

```bash
# Add a new task
todoapp add --title "Buy groceries" --description "Milk, eggs, bread"

# List all tasks
todoapp list

# Mark task as complete
todoapp mark-complete --id 1

# Update task
todoapp update --id 1 --title "Buy groceries and cook"

# Delete task
todoapp delete --id 1

# View with JSON output
todoapp list --json
```

## Deliverables Checklist

- [x] GitHub repository created (SHAJAR5110/Hackathon-I)
- [x] Constitution file established (`.specify/memory/constitution.md`)
- [x] Spec-Kit Plus templates in place
- [ ] Feature specification for Basic Level features
- [ ] Implementation plan and task breakdown
- [ ] Source code in `/src/todoapp/`
- [ ] Test suite in `/tests/`
- [ ] Working console application
- [ ] README with setup instructions (this file)
- [ ] PHR records for traceability

## Next Steps

1. Generate feature specification (`/sp.specify`) for the 5 Basic Level features
2. Create implementation plan (`/sp.plan`) defining module structure and API contracts
3. Break plan into testable tasks (`/sp.tasks`) with acceptance criteria
4. Execute implementation following Test-First Red-Green-Refactor cycle
5. Document any significant architectural decisions as ADRs

## Contributing

All contributions must follow the project Constitution and development workflow:

1. Create a feature branch
2. Write specification before coding
3. Write failing tests first
4. Implement minimum code to pass tests
5. Submit PR with test coverage ≥80%
6. Ensure compliance with principles I-V

## Support

For questions or issues with the development process, refer to:
- **CLAUDE.md** – Agent-specific guidance
- **.specify/memory/constitution.md** – Project principles
- **GitHub Issues** – Bug reports and feature requests

## License

This project is part of the GIAIC Phase I Hackathon.

---

**Status**: Phase I - MVP Development
**Version**: 1.0.0-alpha
**Last Updated**: 2026-01-02
