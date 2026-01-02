# Implementation Plan: Basic Level Todo Features

**Branch**: `1-basic-features` | **Date**: 2026-01-02 | **Spec**: `specs/1-basic-features/spec.md`
**Input**: Feature specification from `/specs/1-basic-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build an in-memory command-line todo application in Python that implements 5 core operations: Add Task, View Task List, Mark as Complete, Update Task, and Delete Task. Tasks are stored in memory with unique IDs, titles, optional descriptions, completion status, and creation timestamps. The CLI provides imperative commands with human-readable output and optional JSON format. No external dependencies beyond Python stdlib and pytest (via UV). Follows test-first development with ≥80% code coverage.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: pytest (via UV), no external libraries for core functionality
**Storage**: In-memory list of dictionaries (tasks); no persistence layer
**Testing**: pytest with pytest-cov for coverage reporting
**Target Platform**: Linux, macOS, Windows (Windows Subsystem for Linux preferred)
**Project Type**: Single console application (monolithic CLI)
**Performance Goals**: Handle 1,000+ tasks in memory without CLI responsiveness degradation
**Constraints**: All operations must complete in <1 second on commodity hardware; total memory footprint <50MB for 1,000 tasks
**Scale/Scope**: 5 core features (add, list, delete, update, mark-complete); ~500–800 lines of core code + tests

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

✅ **I. In-Memory Core**: Confirmed—tasks stored in memory only; no database or file I/O.
✅ **II. Spec-Driven Development**: Specification complete with 5 user stories, 12 functional requirements, success criteria.
✅ **III. CLI-First Interface**: All interaction is CLI-based with imperative commands (`add`, `list`, `update`, `delete`, `mark-complete`).
✅ **IV. Test-First Development**: Plan includes red-green-refactor workflow; ≥80% coverage target aligned.
✅ **V. Clean Code & Architecture**: Modular structure (core/, cli/, utils/) with single responsibility principle enforced.

**Status**: PASS - All principles aligned.

## Project Structure

### Documentation (this feature)

```text
specs/1-basic-features/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/todoapp/
├── __init__.py
├── core/
│   ├── __init__.py
│   └── task.py              # Task model and in-memory storage
├── cli/
│   ├── __init__.py
│   ├── commands.py          # Command handlers (add, list, delete, update, mark-complete)
│   └── main.py              # CLI entry point and argument parsing
└── utils/
    ├── __init__.py
    └── helpers.py           # Output formatting, validation helpers

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py   # Unit tests for Task class and storage
│   ├── test_commands.py     # Unit tests for command handlers
│   └── test_helpers.py      # Unit tests for utility functions
└── integration/
    ├── __init__.py
    └── test_cli_flow.py     # End-to-end CLI command flow tests

pyproject.toml              # UV project config
README.md                   # Setup and usage instructions
CLAUDE.md                   # Claude Code instructions
```

**Structure Decision**: Single project (Option 1) with modular architecture. Core task management in `core/`, CLI interface in `cli/`, helpers in `utils/`. Tests mirror source structure with unit and integration test separation.

## Phase 0: Research & Clarification

No clarifications needed. Technical context is fully specified in the feature spec and constitution:

- ✅ Python 3.13+ confirmed as language
- ✅ In-memory storage confirmed (no database or persistence)
- ✅ pytest confirmed as testing framework (via UV)
- ✅ CLI-first interface confirmed with specific command set
- ✅ Performance and scale targets defined
- ✅ No external dependencies beyond stdlib + pytest

**Research artifacts**: None required; all technical decisions explicit in spec.

## Phase 1: Design & Contracts

### 1. Data Model (`data-model.md`)

**Task Entity**:
- `id` (int): Unique identifier, auto-incremented from 1
- `title` (str): Required, non-empty, max 500 chars
- `description` (str): Optional, default empty, max 2000 chars
- `completed` (bool): Default false; toggled by mark-complete operation
- `created_at` (datetime): ISO 8601 timestamp, set at creation, immutable

**Storage**:
- In-memory list of Task dictionaries
- ID sequence managed by TaskStore class
- No duplicate IDs; IDs never reused in a session

### 2. API Contracts (`contracts/`)

**CLI Command Interface**:

```
add TITLE [--description DESC]          → Task created with unique ID
list [--json]                           → Display all tasks (human/JSON format)
mark-complete TASK_ID [--toggle]        → Set completed=true or toggle
update TASK_ID [--title TITLE] [--desc DESC] → Modify task fields
delete TASK_ID                          → Remove task from storage
```

**Error Contract**:
- Invalid TASK_ID → Error message: "Task not found (ID: {id})"
- Missing required fields → Error message: "Error: {field} is required"
- Exit code 1 on error, 0 on success

**Output Contract**:
- Human-readable: Formatted table with clear status indicators
- JSON: Valid array of task objects

### 3. Quickstart (`quickstart.md`)

Installation via UV:
```bash
uv sync
```

Run CLI:
```bash
uv run todoapp add "Buy groceries" --description "milk, eggs, bread"
uv run todoapp list
uv run todoapp mark-complete 1
uv run todoapp update 1 --title "Buy groceries and cook"
uv run todoapp delete 1
```

## Implementation Approach

### Core Strategy: Test-First Development (Red-Green-Refactor)

1. **Red Phase**: Write failing unit tests for each component:
   - `test_task_model.py`: Test Task class initialization, validation, immutability
   - `test_task_store.py`: Test TaskStore CRUD operations and ID management
   - `test_commands.py`: Test command handlers with mocked storage
   - `test_cli_flow.py`: Integration tests for CLI argument parsing and output

2. **Green Phase**: Implement minimum code to pass tests:
   - `core/task.py`: Task model with validation
   - `core/store.py`: In-memory TaskStore with CRUD operations
   - `cli/commands.py`: Command handlers without dependencies
   - `cli/main.py`: Argument parser and orchestration
   - `utils/helpers.py`: Output formatting (human-readable, JSON)

3. **Refactor Phase**: Improve clarity without changing behavior:
   - Extract common validation into helper functions
   - Simplify CLI command routing
   - Add docstrings where logic is non-obvious

### Dependencies & Constraints

- **No external dependencies** beyond Python stdlib + pytest
- **Python 3.13+** ensures modern type hints and walrus operator support
- **UV** handles environment isolation and test execution
- **Module imports**: argparse, json, dataclasses, datetime, typing

### Definition of Done

- ✅ All 5 features implemented (add, list, delete, update, mark-complete)
- ✅ ≥80% code coverage via pytest-cov
- ✅ All acceptance scenarios from spec pass
- ✅ Error handling: invalid IDs, missing fields, type validation
- ✅ CLI commands work with proper exit codes and stderr
- ✅ JSON output format valid and parseable
- ✅ Code reviewed against constitution principles
- ✅ README updated with usage examples

## Risk Analysis & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|-----------|
| Task ID uniqueness collision on high volume | Data integrity | Low | Use thread-safe ID generator; document limitation for Phase II persistence |
| Memory exhaustion with 1,000+ tasks | Performance degradation | Low | Profile with 1K+ tasks; implement lazy evaluation if needed |
| CLI argument parsing ambiguity (e.g., title with special chars) | User friction | Medium | Use proper quoting in examples; validate args early; clear error messages |
| Test coverage falls below 80% | Maintenance debt | Medium | Enforce coverage gate in CI; review untested branches during red-green-refactor |
| In-memory loss on restart surprises users | User frustration | High | Document prominently in README; design Phase II persistence as next feature |

## Evaluation & Validation

**Success Criteria Mapping**:
- SC-001: Add task in <5s → Verified by integration test timing
- SC-002: Identify complete/incomplete tasks → Verified by list output format test
- SC-003: Immediate mark-complete reflection → Verified by state mutation test
- SC-004: All 5 features demonstrated → Verified by integration CLI flow test
- SC-005: 1,000 tasks without degradation → Verified by performance profiling
- SC-006: 100% error scenario coverage → Verified by unit test matrix
- SC-007: ≥80% code coverage → Verified by pytest-cov report

**Output Validation**:
- Human output: Formatted table with columns (ID, Title, Status, Created)
- JSON output: Valid array of task objects with all fields
- Error output: Non-zero exit code + clear message to stderr
- Exit codes: 0 for success, 1 for errors

## Next Steps (Phase 2)

After plan approval:
1. Run `/sp.tasks` to generate detailed testable tasks with acceptance criteria
2. Begin red-green-refactor cycle for each feature
3. Track progress via task completion and coverage reports
4. Prepare PR with full test suite and documentation
