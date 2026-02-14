# Service API Contract: TodoService

**Branch**: `001-console-todo-app` | **Date**: 2026-02-13

## Overview

This document defines the internal API contract for `TodoService`, the
business logic layer. Phase I has no HTTP API; the CLI calls these
methods directly. This contract ensures the service is testable
independently of the CLI and provides a stable interface for future
phases to wrap with REST endpoints.

## Class: TodoService

### Constructor

```text
TodoService()
```

Initializes an empty task store and sets the ID counter to 1.

### Methods

---

#### add_task(title: str) → Task

**Purpose**: Create a new task with the given title.

| Parameter | Type | Constraints |
|-----------|------|-------------|
| title | str | Non-empty after stripping whitespace |

**Returns**: The newly created `Task` instance with auto-assigned ID.

**Raises**: `ValueError` if title is empty or whitespace-only.

**Post-conditions**:
- Task is stored in the internal store.
- Task ID equals the current counter value; counter is incremented.
- Task `completed` field is `False`.

---

#### list_tasks() → list[Task]

**Purpose**: Return all tasks in insertion order.

**Parameters**: None.

**Returns**: List of all `Task` instances. Empty list if no tasks exist.

**Raises**: Nothing.

---

#### update_task(task_id: int, new_title: str) → Task

**Purpose**: Update the title of an existing task.

| Parameter | Type | Constraints |
|-----------|------|-------------|
| task_id | int | Must correspond to an existing task |
| new_title | str | Non-empty after stripping whitespace |

**Returns**: The updated `Task` instance.

**Raises**:
- `KeyError` if no task with `task_id` exists.
- `ValueError` if `new_title` is empty or whitespace-only.

**Post-conditions**:
- Task title is updated to `new_title` (stripped).
- Task ID and completed status are unchanged.

---

#### mark_complete(task_id: int) → Task

**Purpose**: Mark an existing task as complete.

| Parameter | Type | Constraints |
|-----------|------|-------------|
| task_id | int | Must correspond to an existing task |

**Returns**: The updated `Task` instance.

**Raises**:
- `KeyError` if no task with `task_id` exists.
- `ValueError` if task is already complete.

**Post-conditions**:
- Task `completed` field is `True`.

---

#### delete_task(task_id: int) → Task

**Purpose**: Remove a task from the store permanently.

| Parameter | Type | Constraints |
|-----------|------|-------------|
| task_id | int | Must correspond to an existing task |

**Returns**: The deleted `Task` instance (for confirmation display).

**Raises**: `KeyError` if no task with `task_id` exists.

**Post-conditions**:
- Task is removed from the internal store.
- Task ID is never reassigned.

---

## Error Taxonomy

| Exception | Meaning | When Raised |
|-----------|---------|-------------|
| ValueError | Invalid input data | Empty title, already-complete task |
| KeyError | Resource not found | Task ID does not exist in store |

The CLI layer catches these exceptions and translates them into
user-friendly console messages. The service layer never prints to
stdout/stderr directly.
