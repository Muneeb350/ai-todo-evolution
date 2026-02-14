---
id: 1
title: Implement Mark Task Incomplete Feature
stage: green
date: 2026-02-13
surface: agent
model: claude-opus-4-6
feature: 001-console-todo-app
branch: 001-console-todo-app
user: developer
command: /sp.implement
labels: ["mark-incomplete", "feature", "cli", "todo"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - src/models/task.py
  - src/services/todo_service.py
  - src/cli/menu.py
  - tests/unit/test_task.py
  - tests/unit/test_todo_service.py
  - tests/integration/test_cli.py
  - specs/001-console-todo-app/tasks.md
tests:
  - tests/unit/test_task.py::TestMarkIncomplete::test_mark_incomplete_transitions_to_false
  - tests/unit/test_task.py::TestMarkIncomplete::test_mark_incomplete_on_already_incomplete_raises
  - tests/unit/test_todo_service.py::TestMarkIncomplete::test_mark_incomplete_sets_completed_false
  - tests/unit/test_todo_service.py::TestMarkIncomplete::test_mark_incomplete_nonexistent_raises
  - tests/unit/test_todo_service.py::TestMarkIncomplete::test_mark_incomplete_already_incomplete_raises
  - tests/integration/test_cli.py::TestMarkIncompleteFlow::test_mark_incomplete_success
  - tests/integration/test_cli.py::TestMarkIncompleteFlow::test_mark_incomplete_already_incomplete
  - tests/integration/test_cli.py::TestMarkIncompleteFlow::test_mark_incomplete_invalid_id
---

## Prompt

all okay but 1 think is missing i have only 6 buttons. Like Add Task, view task, Update task, Mark task
as complete, Delete task, Exit. only this 6 i want 1 more thing. Mark Task Incomplete. Because of if any user want to
incomplete task which is already complete so give 1 more option of this. built this feature also

## Response snapshot

Added "Mark Task as Incomplete" feature across all three layers (Model, Service, CLI):
- Task model: added mark_incomplete() method with ValueError guard for already-incomplete tasks
- TodoService: added mark_incomplete(task_id) method with KeyError/ValueError handling
- CLI menu: inserted option 5 "Mark Task as Incomplete", shifted Delete to 6 and Exit to 7, updated validation range to 1-7
- Added 8 new tests (2 unit/model, 3 unit/service, 3 integration/CLI), updated 4 existing navigation tests
- All 54 tests pass, Black formatting clean

## Outcome

- Impact: New menu option allows users to revert completed tasks back to incomplete status
- Tests: 54 passed, 0 failed (8 new + 46 existing updated)
- Files: 6 modified (3 source, 3 test files) + tasks.md updated
- Next prompts: Consider updating data-model.md to reflect bidirectional state transitions, update quickstart.md with mark-incomplete usage example
- Reflection: Clean layered implementation following existing patterns; the one-way constraint in data-model.md is now relaxed

## Evaluation notes (flywheel)

- Failure modes observed: Previous session edit failed due to string mismatch on multi-line replace; resolved by re-reading file
- Graders run and results (PASS/FAIL): pytest PASS (54/54), black PASS (no changes)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
