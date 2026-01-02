# Tasks: Basic Level Todo Features

**Input**: Design documents from `/specs/1-basic-features/`
**Prerequisites**: plan.md (completed), spec.md (5 user stories, P1-P2 priorities)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. Console app only - no GUI, web server, or external UI frameworks.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/todoapp/` for source, `tests/` for tests (per implementation plan)
- Paths shown below follow the structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (src/todoapp/{core,cli,utils}, tests/{unit,integration})
- [x] T002 Initialize Python 3.13+ project with UV and pytest dependencies in pyproject.toml
- [x] T003 [P] Create __init__.py files for all packages (src/todoapp/, src/todoapp/core/, src/todoapp/cli/, src/todoapp/utils/, tests/, tests/unit/, tests/integration/)
- [x] T004 Create README.md with setup instructions and usage examples
- [x] T005 Create CLAUDE.md with Claude Code workflow documentation

**Checkpoint**: Project structure ready, dependencies configured, repository prepared for feature implementation. ✅ COMPLETE

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Implement Task model in src/todoapp/core/task.py with fields: id (int), title (str, required), description (str, optional), completed (bool), created_at (datetime)
- [x] T007 [P] Implement TaskStore class in src/todoapp/core/store.py with in-memory storage, auto-incrementing ID generation, CRUD methods (add, get, update, delete, list)
- [x] T008 [P] Implement validation helpers in src/todoapp/utils/helpers.py (validate_title, validate_description, validate_id, format_error_message)
- [x] T009 [P] Implement output formatters in src/todoapp/utils/helpers.py (format_human_readable_list, format_json_list, format_single_task, create_status_indicator)
- [x] T010 Implement CLI argument parser in src/todoapp/cli/main.py with subcommands (add, list, update, delete, mark-complete)
- [x] T011 Implement command router in src/todoapp/cli/main.py that dispatches to appropriate command handler based on subcommand
- [x] T012 Create entry point in src/todoapp/cli/main.py (main function that calls argument parser and router)

**Checkpoint**: Foundation ready - TaskStore, validation, formatting, and CLI infrastructure complete. User story implementation can now begin in parallel. ✅ COMPLETE

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Users can quickly create a new task with title (required) and optional description to capture work items.

**Independent Test**: Create a task with add command, verify it appears in task list with unique ID, verify optional description handling.

**Acceptance Scenarios** (from spec.md):
1. Add task with title and description → task stored in memory and available immediately
2. Add task with only title (no description) → task created successfully with empty description
3. Add multiple tasks → each assigned unique ID, all remain in list

### Tests for User Story 1 (Test-First Development) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Unit test for Task model creation in tests/unit/test_task_model.py (test __init__, validate required fields, immutable created_at) ✅ COMPLETE
- [x] T014 [P] [US1] Unit test for TaskStore.add() method in tests/unit/test_task_store.py (test add with full fields, add with title only, unique ID assignment, return new task) ✅ COMPLETE
- [x] T015 [P] [US1] Unit test for validation helpers in tests/unit/test_helpers.py (test validate_title with valid/invalid inputs, test validate_description) ✅ COMPLETE
- [x] T016 [US1] Integration test for 'add' CLI command in tests/integration/test_cli_flow.py (test: uv run todoapp add "title", uv run todoapp add "title" --description "desc") ✅ COMPLETE

### Implementation for User Story 1

- [ ] T017 [US1] Implement Task.__init__ and validation in src/todoapp/core/task.py (enforce title required, description optional, set created_at, mark completed as False)
- [ ] T018 [US1] Implement TaskStore.add() method in src/todoapp/core/store.py (auto-generate unique ID, validate title, create Task instance, append to in-memory list, return task)
- [ ] T019 [P] [US1] Implement add_command handler in src/todoapp/cli/commands.py (parse title and optional description args, call TaskStore.add(), format output with task ID, return exit code 0)
- [ ] T020 [P] [US1] Implement argument parser for 'add' subcommand in src/todoapp/cli/main.py (add subcommand, title positional arg, --description optional flag)
- [ ] T021 [US1] Wire add_command into CLI router in src/todoapp/cli/main.py (route 'add' subcommand to add_command handler)
- [ ] T022 [US1] Add error handling for add command in src/todoapp/cli/commands.py (catch validation errors, print to stderr, exit with code 1, display "Error: title is required" or similar)

**Checkpoint**: At this point, User Story 1 should be fully functional. Test independently: `uv run todoapp add "Buy groceries" --description "milk, eggs, bread"` and verify task created.

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all tasks at a glance with clear visibility of status (complete/incomplete) and task details.

**Independent Test**: Add tasks, run list command, verify all tasks displayed with title, description, ID, completion status. Verify empty state message. Verify JSON output format.

**Acceptance Scenarios** (from spec.md):
1. List tasks with 3 tasks → all 3 displayed with title, description, ID, status
2. List empty task list → friendly message "No tasks yet"
3. Mixed completed/incomplete tasks → completion status clearly visible (checkmark, [x], "done"/"todo")
4. List with --json flag → output valid JSON array of tasks

### Tests for User Story 2 (Test-First Development) ⚠️

- [ ] T023 [P] [US2] Unit test for TaskStore.list() in tests/unit/test_task_store.py (test list empty, list with tasks, order by created_at)
- [ ] T024 [P] [US2] Unit test for human-readable formatter in tests/unit/test_helpers.py (test format_human_readable_list with empty list, with tasks, verify status indicator)
- [ ] T025 [P] [US2] Unit test for JSON formatter in tests/unit/test_helpers.py (test format_json_list returns valid JSON, verify all fields present)
- [ ] T026 [US2] Integration test for 'list' CLI command in tests/integration/test_cli_flow.py (test: uv run todoapp list, uv run todoapp list --json, verify output format)

### Implementation for User Story 2

- [ ] T027 [US2] Implement TaskStore.list() method in src/todoapp/core/store.py (return all tasks from in-memory list, sorted by created_at)
- [ ] T028 [P] [US2] Implement format_human_readable_list() in src/todoapp/utils/helpers.py (create formatted table output with columns: ID, Title, Status, Description, Created; use status indicator [✓] or [ ])
- [ ] T029 [P] [US2] Implement format_json_list() in src/todoapp/utils/helpers.py (serialize task list to valid JSON array with all fields)
- [ ] T030 [P] [US2] Implement list_command handler in src/todoapp/cli/commands.py (call TaskStore.list(), check if empty → print "No tasks yet", else format with human or JSON based on flag)
- [ ] T031 [P] [US2] Implement argument parser for 'list' subcommand in src/todoapp/cli/main.py (list subcommand, --json optional flag)
- [ ] T032 [US2] Wire list_command into CLI router in src/todoapp/cli/main.py (route 'list' subcommand to list_command handler)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Test: `uv run todoapp add "Task 1"`, `uv run todoapp list`, `uv run todoapp list --json`.

---

## Phase 5: User Story 3 - Mark a Task as Complete (Priority: P1)

**Goal**: Users can toggle tasks between complete/incomplete states to track progress and gain accomplishment.

**Independent Test**: Create task, mark complete, verify status in list, toggle back to incomplete, verify status persists.

**Acceptance Scenarios** (from spec.md):
1. Mark incomplete task as complete → task status changes, visible in list
2. Mark complete task as incomplete → status reverts to incomplete
3. Mark task complete, list tasks → completion status persisted and displayed correctly

### Tests for User Story 3 (Test-First Development) ⚠️

- [ ] T033 [P] [US3] Unit test for TaskStore.mark_complete() in tests/unit/test_task_store.py (test mark existing task complete, mark complete task incomplete with toggle, test invalid ID error)
- [ ] T034 [P] [US3] Unit test for mark-complete command in tests/unit/test_commands.py (test update_task_state, verify return value, verify error handling for invalid ID)
- [ ] T035 [US3] Integration test for 'mark-complete' CLI command in tests/integration/test_cli_flow.py (test: add task, mark-complete ID, list and verify status, mark-complete ID again, list and verify toggled back)

### Implementation for User Story 3

- [ ] T036 [US3] Implement TaskStore.mark_complete() method in src/todoapp/core/store.py (find task by ID, toggle completed field, update in-memory list, return updated task or raise error if not found)
- [ ] T037 [P] [US3] Implement mark_complete_command handler in src/todoapp/cli/commands.py (parse task ID, call TaskStore.mark_complete(), format output showing new status, return exit code 0)
- [ ] T038 [P] [US3] Implement argument parser for 'mark-complete' subcommand in src/todoapp/cli/main.py (mark-complete subcommand, task_id positional arg)
- [ ] T039 [US3] Wire mark_complete_command into CLI router in src/todoapp/cli/main.py (route 'mark-complete' subcommand to mark_complete_command handler)
- [ ] T040 [US3] Add error handling for mark-complete command in src/todoapp/cli/commands.py (catch invalid ID, print "Task not found (ID: {id})" to stderr, exit with code 1)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Test complete workflow: `uv run todoapp add "Task"`, `uv run todoapp mark-complete 1`, `uv run todoapp list`, `uv run todoapp mark-complete 1` (toggle), `uv run todoapp list` (verify).

---

## Phase 6: User Story 4 - Update a Task (Priority: P2)

**Goal**: Users can modify existing task title and/or description for task refinement.

**Independent Test**: Create task, update title/description separately and together, verify changes persisted in list, test invalid ID error.

**Acceptance Scenarios** (from spec.md):
1. Update task title → new title saved and appears in list
2. Update task description → new description saved
3. Update only title (leave description unchanged) → description preserved, not cleared
4. Update non-existent task ID → error "Task not found"

### Tests for User Story 4 (Test-First Development) ⚠️

- [ ] T041 [P] [US4] Unit test for TaskStore.update() in tests/unit/test_task_store.py (test update title only, update description only, update both, test field preservation, test invalid ID)
- [ ] T042 [P] [US4] Unit test for update command in tests/unit/test_commands.py (test title update, description update, combined update, verify return value)
- [ ] T043 [US4] Integration test for 'update' CLI command in tests/integration/test_cli_flow.py (test: add task, update title, list verify, update description, list verify, update both)

### Implementation for User Story 4

- [ ] T044 [US4] Implement TaskStore.update() method in src/todoapp/core/store.py (find task by ID, update only provided fields (title/description), preserve other fields, return updated task or raise error if not found)
- [ ] T045 [P] [US4] Implement update_command handler in src/todoapp/cli/commands.py (parse task ID, parse optional --title and --desc flags, call TaskStore.update(), format output showing updated task, return exit code 0)
- [ ] T046 [P] [US4] Implement argument parser for 'update' subcommand in src/todoapp/cli/main.py (update subcommand, task_id positional arg, --title optional flag, --desc optional flag)
- [ ] T047 [US4] Wire update_command into CLI router in src/todoapp/cli/main.py (route 'update' subcommand to update_command handler)
- [ ] T048 [US4] Add error handling for update command in src/todoapp/cli/commands.py (catch invalid ID, print "Task not found (ID: {id})" to stderr, exit with code 1)

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently. Test: `uv run todoapp add "Original"`, `uv run todoapp update 1 --title "Updated"`, `uv run todoapp list` (verify title updated).

---

## Phase 7: User Story 5 - Delete a Task (Priority: P2)

**Goal**: Users can remove tasks they no longer need to keep lists relevant.

**Independent Test**: Create task, delete by ID, verify it no longer appears in list, test invalid ID error, test deletion of completed tasks.

**Acceptance Scenarios** (from spec.md):
1. Delete task from 3-task list → list contains only remaining 2 tasks
2. Delete last remaining task → list is empty with no errors
3. Delete non-existent task ID → error "Task not found"
4. Delete completed task → task removed regardless of completion status

### Tests for User Story 5 (Test-First Development) ⚠️

- [ ] T049 [P] [US5] Unit test for TaskStore.delete() in tests/unit/test_task_store.py (test delete from multiple tasks, test delete last task, test invalid ID error, test delete completed task)
- [ ] T050 [P] [US5] Unit test for delete command in tests/unit/test_commands.py (test delete task, verify return value, test error handling)
- [ ] T051 [US5] Integration test for 'delete' CLI command in tests/integration/test_cli_flow.py (test: add multiple tasks, delete one, list verify remaining, delete completed task)

### Implementation for User Story 5

- [ ] T052 [US5] Implement TaskStore.delete() method in src/todoapp/core/store.py (find task by ID, remove from in-memory list, return success message or raise error if not found)
- [ ] T053 [P] [US5] Implement delete_command handler in src/todoapp/cli/commands.py (parse task ID, call TaskStore.delete(), format output confirming deletion, return exit code 0)
- [ ] T054 [P] [US5] Implement argument parser for 'delete' subcommand in src/todoapp/cli/main.py (delete subcommand, task_id positional arg)
- [ ] T055 [US5] Wire delete_command into CLI router in src/todoapp/cli/main.py (route 'delete' subcommand to delete_command handler)
- [ ] T056 [US5] Add error handling for delete command in src/todoapp/cli/commands.py (catch invalid ID, print "Task not found (ID: {id})" to stderr, exit with code 1)

**Checkpoint**: At this point, all User Stories 1–5 should be fully functional. Test: `uv run todoapp add "Task 1"`, `uv run todoapp add "Task 2"`, `uv run todoapp delete 1`, `uv run todoapp list` (verify Task 1 removed).

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [ ] T057 [P] Add comprehensive docstrings to all modules (src/todoapp/core/task.py, src/todoapp/core/store.py, src/todoapp/cli/commands.py, src/todoapp/cli/main.py, src/todoapp/utils/helpers.py)
- [ ] T058 [P] Implement comprehensive unit test coverage for edge cases (empty title validation, max length validation, special characters in title/description, invalid ID types)
- [ ] T059 Run pytest with pytest-cov to verify ≥80% code coverage (execute: uv run pytest --cov=src/todoapp tests/)
- [ ] T060 Fix any coverage gaps identified by pytest-cov report
- [ ] T061 Update README.md with complete usage documentation and examples for all 5 commands
- [ ] T062 Run full integration test suite end-to-end (execute quickstart.md scenarios)
- [ ] T063 [P] Code review: Check all code follows Python best practices and constitution principles
- [ ] T064 Final validation: Ensure all 5 operations (add, list, mark-complete, update, delete) work independently and in combination

**Checkpoint**: All features complete, tested, documented, coverage ≥80%, ready for release.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User Stories 1, 2, 3 (P1) should be completed before P2 stories
  - User Stories 4, 5 (P2) can follow
  - Stories can proceed in parallel if resources allow
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (Add Task - P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (View Tasks - P1)**: Can start after Foundational - Independent; works with US1 results
- **User Story 3 (Mark Complete - P1)**: Can start after Foundational - Independent; complements US1 & US2
- **User Story 4 (Update Task - P2)**: Can start after Foundational - Independent; refines US1 tasks
- **User Story 5 (Delete Task - P2)**: Can start after Foundational - Independent; removes US1 tasks

### Within Each User Story

- Tests (Red) MUST be written and FAIL before implementation
- Core model/store methods before command handlers
- Command handlers before CLI integration
- Error handling last (ensures happy path works first)

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all P1 user stories can start in parallel
  - T013-T016: All P1 tests can run in parallel
  - T017-T022: All P1 implementation can run in parallel (T019-T020 especially)
- Once P1 complete, P2 user stories (4, 5) can start in parallel
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: Complete Feature Development

```bash
# Phase 1: Setup (all can run in parallel)
- T001: Project structure
- T002: UV/pytest setup
- T003: __init__.py files [P]
- T004: README
- T005: CLAUDE.md

# Phase 2: Foundation (tasks marked [P] run in parallel)
- T006: Task model
- T007: TaskStore [P]
- T008: Validation helpers [P]
- T009: Formatters [P]
- T010: Argument parser
- T011: Command router
- T012: Entry point

# Phase 3-7: User Stories (can be parallelized)
PARALLEL TRACK 1 (P1 - Critical Path):
  - T013-T016: Tests [P]
  - T017-T022: Implementation (T019-T020 [P])
  - T023-T026: Tests [P]
  - T027-T032: Implementation (T028-T029 [P])
  - T033-T035: Tests [P]
  - T036-T040: Implementation (T037-T038 [P])

PARALLEL TRACK 2 (P2 - Secondary):
  (After Foundation complete, can run alongside P1)
  - T041-T043: Tests [P]
  - T044-T048: Implementation (T045-T046 [P])
  - T049-T051: Tests [P]
  - T052-T056: Implementation (T053-T054 [P])

# Phase 8: Polish (final tasks marked [P] run in parallel)
- T057: Docstrings [P]
- T058: Edge case tests [P]
- T059: Coverage check
- T060: Fix gaps
- T061: README
- T062: Integration testing
- T063: Code review [P]
- T064: Final validation
```

---

## Implementation Strategy

### MVP First (User Stories 1-3 Only) - RECOMMENDED

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. **STOP and VALIDATE**: Test independently - can users add tasks?
5. Complete Phase 4: User Story 2 (View Tasks)
6. **STOP and VALIDATE**: Test independently - can users list tasks?
7. Complete Phase 5: User Story 3 (Mark Complete)
8. **STOP and VALIDATE**: Test independently - can users mark tasks complete?
9. Complete Phase 8: Polish (coverage, documentation)
10. **MVP COMPLETE** - 3 core features (add, list, mark complete) ready to use

### Incremental Delivery (All 5 Features)

1. Complete MVP (Steps 1-10 above)
2. Complete Phase 6: User Story 4 (Update Task)
3. **STOP and VALIDATE**: Test independently
4. Complete Phase 7: User Story 5 (Delete Task)
5. **STOP and VALIDATE**: Test independently
6. Complete Phase 8 Polish (if not already done)
7. **FULL FEATURE SET COMPLETE** - All 5 operations ready

### Parallel Team Strategy (if resources allow)

With 2-3 developers:

1. **Developer 1**: Phase 1 (Setup) + Phase 2 (Foundational)
2. Once Foundation complete:
   - **Developer 1**: Phase 3 (US1: Add Task)
   - **Developer 2**: Phase 4 (US2: View Tasks)
   - **Developer 3**: Phase 5 (US3: Mark Complete)
3. Once P1 complete:
   - **Developer 2**: Phase 6 (US4: Update Task)
   - **Developer 3**: Phase 7 (US5: Delete Task)
4. **Developer 1**: Phase 8 (Polish, coverage, docs)

All features integrate cleanly with no conflicts.

---

## Notes

- Each task specifies exact file paths for precision
- [P] tasks = different files, no dependencies within the same phase
- [Story] label (US1-US5) maps task to specific user story for traceability
- Each user story is independently completable and testable
- **CRITICAL**: Phase 2 (Foundational) MUST complete before any user story work begins
- Tests MUST be written first and FAIL before implementing
- Each Phase checkpoint validates independent story functionality
- Commit after each logical group (e.g., after all T013-T016 tests pass, before T017 implementation)
- Can stop at any checkpoint to validate story independently and deploy/demo if needed
- Total coverage target: ≥80% for core task management logic (FR-001 through FR-012)
- Success = All 5 features working independently, tested, documented, and console-app-only (no GUI/web)
