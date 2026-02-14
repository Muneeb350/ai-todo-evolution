# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/service-api.md

**Tests**: Tests are included as the constitution mandates testable code and pytest is specified in the plan.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup

**Purpose**: Project initialization, UV environment, and directory structure

- [x] T001 Create pyproject.toml with Python 3.13+ requirement, pytest dev dependency, Black config, and `src` package configuration
- [x] T002 Create project directory structure: src/__init__.py, src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py, tests/__init__.py, tests/unit/__init__.py, tests/integration/__init__.py
- [x] T003 [P] Run `uv sync` to initialize virtual environment and verify setup with `uv run python --version`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Task model shared by ALL user stories — MUST be complete before any story begins

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Implement Task dataclass in src/models/task.py with fields: id (int), title (str), completed (bool, default=False), and mark_complete() method that sets completed=True. Include type annotations on all fields and methods.
- [x] T005 [P] Write unit tests for Task model in tests/unit/test_task.py: test creation with defaults, test mark_complete() transitions False→True, test mark_complete() on already-complete task raises ValueError, test __repr__ output
- [x] T006 Implement TodoService class in src/services/todo_service.py with constructor initializing _tasks (dict[int, Task]) and _next_id (int=1). Implement add_task(title: str) → Task and list_tasks() → list[Task] methods per contracts/service-api.md. Raise ValueError on empty/whitespace title. Strip whitespace from titles.
- [x] T007 [P] Write unit tests for TodoService add/list in tests/unit/test_todo_service.py: test add_task returns Task with correct ID and title, test auto-increment IDs, test list_tasks returns all tasks in order, test list_tasks returns empty list when no tasks, test add_task with empty title raises ValueError, test add_task with whitespace-only title raises ValueError

**Checkpoint**: Task model and basic add/list service ready — user story implementation can begin

---

## Phase 3: User Story 1 — Add and View Tasks (Priority: P1) MVP

**Goal**: Users can add tasks and view all tasks in a formatted list through the CLI menu

**Independent Test**: Launch the app, add 2-3 tasks, view the list — delivers a working read/write loop

### Implementation for User Story 1

- [x] T008 [US1] Implement the menu display function in src/cli/menu.py that prints the numbered menu (1. Add Task, 2. View Tasks, 3. Update Task, 4. Mark Task as Complete, 5. Delete Task, 6. Exit) and reads user choice. Include input validation for menu choice (must be 1-6, display error for invalid input).
- [x] T009 [US1] Implement the "Add Task" CLI handler in src/cli/menu.py: prompt for title, call TodoService.add_task(), display confirmation with task ID and title. Catch ValueError for empty title and display user-friendly error.
- [x] T010 [US1] Implement the "View Tasks" CLI handler in src/cli/menu.py: call TodoService.list_tasks(), display formatted table (ID | Title | Status) or "No tasks found" message if empty list.
- [x] T011 [US1] Implement the main application loop in src/main.py: instantiate TodoService, run menu loop calling CLI handlers, handle "Exit" option with goodbye message, wrap in try/except KeyboardInterrupt for graceful Ctrl+C handling (FR-012).
- [x] T012 [P] [US1] Write integration test in tests/integration/test_cli.py: test add task flow (simulate stdin input for menu choice "1" then title, verify stdout contains confirmation), test view tasks with and without existing tasks, test invalid menu input displays error

**Checkpoint**: User Story 1 fully functional — add and view tasks works end-to-end

---

## Phase 4: User Story 2 — Update and Complete Tasks (Priority: P2)

**Goal**: Users can update task titles and mark tasks as complete

**Independent Test**: Add a task, update its title, verify change in View Tasks, mark complete, verify status change

### Implementation for User Story 2

- [x] T013 [US2] Implement update_task(task_id: int, new_title: str) → Task and mark_complete(task_id: int) → Task methods in src/services/todo_service.py per contracts/service-api.md. Raise KeyError for non-existent ID, ValueError for empty title or already-complete task.
- [x] T014 [P] [US2] Write unit tests for update/complete in tests/unit/test_todo_service.py: test update_task changes title, test update_task with non-existent ID raises KeyError, test update_task with empty title raises ValueError, test mark_complete sets completed=True, test mark_complete on non-existent ID raises KeyError, test mark_complete on already-complete task raises ValueError
- [x] T015 [US2] Implement "Update Task" CLI handler in src/cli/menu.py: prompt for task ID (validate numeric input), prompt for new title, call TodoService.update_task(), display confirmation. Catch KeyError (task not found) and ValueError (empty title) with user-friendly messages.
- [x] T016 [US2] Implement "Mark Task as Complete" CLI handler in src/cli/menu.py: prompt for task ID (validate numeric input), call TodoService.mark_complete(), display confirmation. Catch KeyError (not found) and ValueError (already complete) with user-friendly messages.
- [x] T017 [P] [US2] Write integration tests in tests/integration/test_cli.py: test update task flow end-to-end, test mark complete flow end-to-end, test update with invalid ID, test mark complete on already-complete task

**Checkpoint**: User Stories 1 AND 2 both work independently

---

## Phase 5: User Story 3 — Delete Tasks (Priority: P3)

**Goal**: Users can permanently remove tasks by ID

**Independent Test**: Add a task, delete it by ID, verify it no longer appears in View Tasks

### Implementation for User Story 3

- [x] T018 [US3] Implement delete_task(task_id: int) → Task method in src/services/todo_service.py per contracts/service-api.md. Raise KeyError for non-existent ID. Return deleted Task for confirmation display.
- [x] T019 [P] [US3] Write unit tests for delete in tests/unit/test_todo_service.py: test delete_task removes task, test delete_task returns deleted task, test delete_task with non-existent ID raises KeyError, test deleted ID is not reused (add→delete→add gives new ID), test list_tasks after delete shows remaining tasks only
- [x] T020 [US3] Implement "Delete Task" CLI handler in src/cli/menu.py: prompt for task ID (validate numeric input), call TodoService.delete_task(), display confirmation with deleted task details. Catch KeyError with user-friendly "task not found" message.
- [x] T021 [P] [US3] Write integration test in tests/integration/test_cli.py: test delete task flow end-to-end, test delete with invalid ID

**Checkpoint**: All user stories (1, 2, 3) independently functional

---

## Phase 6: User Story 4 — Application Navigation and Exit (Priority: P4)

**Goal**: Menu system handles all navigation including invalid input and graceful exit

**Independent Test**: Launch app, verify menu displays, select invalid options, exit cleanly

### Implementation for User Story 4

- [x] T022 [US4] Verify and harden menu input validation in src/cli/menu.py: ensure non-numeric input (e.g., "abc"), out-of-range numbers (e.g., "7", "0", "-1"), and empty input all display clear error messages and re-display the menu. Ensure Ctrl+C exits gracefully from any prompt.
- [x] T023 [P] [US4] Write integration tests in tests/integration/test_cli.py: test invalid menu choices ("7", "abc", "", "0"), test exit displays goodbye message, test KeyboardInterrupt handling does not produce stack trace

**Checkpoint**: All 4 user stories complete and independently testable

---

## Phase 6.5: User Story 5 — Mark Task as Incomplete (Priority: P5)

**Goal**: Users can mark a completed task back to incomplete status

**Independent Test**: Add a task, mark complete, then mark incomplete, verify status reverts

### Implementation for User Story 5

- [x] T028 [US5] Add mark_incomplete() method to Task model in src/models/task.py: sets completed=False, raises ValueError if already incomplete
- [x] T029 [P] [US5] Write unit tests for Task.mark_incomplete() in tests/unit/test_task.py: test transitions True→False, test raises on already incomplete
- [x] T030 [US5] Add mark_incomplete(task_id: int) → Task method to TodoService in src/services/todo_service.py: raises KeyError for non-existent ID, ValueError for already incomplete
- [x] T031 [P] [US5] Write unit tests for TodoService.mark_incomplete in tests/unit/test_todo_service.py: test success, test nonexistent ID, test already incomplete
- [x] T032 [US5] Update menu in src/cli/menu.py: add option 5 "Mark Task as Incomplete", shift Delete to 6 and Exit to 7, update validation range to 1-7
- [x] T033 [US5] Implement handle_mark_incomplete CLI handler in src/cli/menu.py: prompt for task ID, call service.mark_incomplete(), display confirmation, handle errors
- [x] T034 [P] [US5] Write integration tests in tests/integration/test_cli.py: test mark incomplete success, test already incomplete, test invalid ID
- [x] T035 [P] [US5] Update existing navigation tests in tests/integration/test_cli.py: update invalid choice from "7" to "8", exit from "6" to "7", valid range from 1-6 to 1-7

**Checkpoint**: All 5 user stories complete and independently testable

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation, formatting, and cleanup

- [x] T024 [P] Run Black formatter on all Python files: `uv run black src/ tests/`
- [x] T025 [P] Run full test suite: `uv run pytest -v` — all tests must pass
- [x] T026 Verify application end-to-end against quickstart.md usage examples: add task, view tasks, update task, mark complete, delete task, exit
- [x] T027 [P] Verify type hints are present on all function signatures (no missing annotations)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 — BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Phase 2
- **User Story 2 (Phase 4)**: Depends on Phase 2 (and practically on US1 for CLI menu skeleton)
- **User Story 3 (Phase 5)**: Depends on Phase 2 (and practically on US1 for CLI menu skeleton)
- **User Story 4 (Phase 6)**: Depends on Phase 3 (menu must exist to harden it)
- **Polish (Phase 7)**: Depends on all user stories complete

### Within Each User Story

- Service methods before CLI handlers (service is dependency of CLI)
- Unit tests can run in parallel with integration tests (different files)
- CLI handlers depend on service methods being implemented

### Parallel Opportunities

- T002 and T003 can run after T001
- T005 can run in parallel with T004 (write tests first, they will fail)
- T007 can run in parallel with T006 (write tests first)
- T012 can run in parallel with T011 (tests written alongside implementation)
- T014 can run in parallel with T013
- T019 can run in parallel with T018
- T024, T025, T027 can all run in parallel in the polish phase

---

## Parallel Example: User Story 1

```bash
# Service is already built in Phase 2. Launch CLI tasks:
Task: "Implement menu display in src/cli/menu.py"
Task: "Write integration tests in tests/integration/test_cli.py"

# Then sequentially:
Task: "Implement Add Task handler in src/cli/menu.py"
Task: "Implement View Tasks handler in src/cli/menu.py"
Task: "Implement main loop in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T007)
3. Complete Phase 3: User Story 1 (T008-T012)
4. **STOP and VALIDATE**: Run app, add tasks, view tasks
5. Demo-ready MVP

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → MVP!
3. Add User Story 2 → Test independently → Update + Complete
4. Add User Story 3 → Test independently → Delete
5. Add User Story 4 → Test independently → Hardened navigation
6. Polish → Production-grade

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Verify tests fail before implementing (where tests precede implementation)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
