# TodoApp Python Console Constitution

<!--
SYNC IMPACT REPORT
==================
Version Change: 0.0.0 → 1.0.0 (MAJOR: Initial constitution from template)
Modified Principles:
  - I. In-Memory Core
  - II. Spec-Driven Development
  - III. CLI-First Interface
  - IV. Test-First Development
  - V. Clean Code & Architecture
Added Sections: Technology Stack, Development Workflow
Version bump: MINOR (new constitution, foundational principles + sections)
Template Updates: All dependent templates in .specify/templates/ should be reviewed
-->

## Core Principles

### I. In-Memory Core

In-memory data storage is non-negotiable for Phase I. All tasks are stored in a Python list/dict structure during application runtime. No persistence layer, database, or file I/O for task data in this phase. The application restarts with a clean slate. This constraint ensures rapid iteration and simplicity.

### II. Spec-Driven Development

Every feature must have a written specification before implementation begins. Specifications define acceptance criteria, inputs, outputs, and edge cases. Tests are derived from specifications. Implementation follows tests. All deliverables (specs, plans, tasks, code) are tracked in the repository under `.specify/` and `specs/` directories. Prompt History Records (PHRs) are created after every user request to maintain traceability.

### III. CLI-First Interface

The application is a command-line interface (CLI) with no GUI, web server, or graphical components. User interaction is text-based via standard input/output. Commands are imperative verbs: `add`, `list`, `delete`, `update`, `mark-complete`. Output is human-readable by default with optional JSON output for tooling integration. Errors are reported to stderr with non-zero exit codes.

### IV. Test-First Development

All code changes follow Red-Green-Refactor: tests are written first and fail, then the minimum code to pass is implemented, then refactoring occurs if needed. Unit tests are mandatory for all business logic. Integration tests validate command flows. Coverage targets are ≥80% for core features. Test files live in `tests/` directory with naming convention `test_<module>.py`.

### V. Clean Code & Architecture

Code is organized into logical modules: `core/` for task management, `cli/` for command interface, `utils/` for helpers. Each module has a single responsibility. Functions are short, named clearly, and documented with docstrings. Dependencies are minimal—no external libraries beyond UV and Python stdlib for Phase I. Type hints are used where they add clarity.

## Technology Stack

- **Language**: Python 3.13+
- **Package Manager**: UV (for dependency and environment management)
- **Testing Framework**: pytest (built-in via UV)
- **Code Quality**: No external linters/formatters required; manual code review enforces consistency
- **Project Structure**: Follows `src/` layout with `src/todoapp/` as the main package, `tests/` for test files

## Development Workflow

1. **Before any coding**: Write a spec (if not provided), plan the implementation, break into testable tasks
2. **Test First**: Write failing tests based on specification requirements
3. **Implement**: Write minimum code to pass tests
4. **Refactor**: Improve clarity/structure without changing behavior
5. **Document**: Update README and CLAUDE.md if workflow changes
6. **Commit**: One logical change per commit with a clear message referencing the feature/task
7. **PR/Review**: All changes must be reviewed for spec compliance and test coverage before merge

## Governance

Constitution is the authoritative source for development practices. All PRs must verify compliance with principles I–V. Amendments to this constitution require explicit user approval and are documented with version bumps. The CLAUDE.md file provides runtime guidance for Claude Code agents. Code review gates verify principle compliance. When ambiguity arises, default to simplicity and spec alignment.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
