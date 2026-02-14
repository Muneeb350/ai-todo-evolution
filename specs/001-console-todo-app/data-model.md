# Data Model: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-13

## Entities

### Task

Represents a single todo item in the system.

| Field | Type | Default | Constraints |
|-------|------|---------|-------------|
| id | int | Auto-assigned | Positive integer, unique, never reused after deletion |
| title | str | (required) | Non-empty string, whitespace-trimmed |
| completed | bool | False | One-way transition: False → True |

**Validation rules**:
- `id` MUST be a positive integer assigned by the service layer.
- `title` MUST NOT be empty or whitespace-only after trimming.
- `completed` defaults to `False` on creation. Once set to `True`,
  it MUST NOT revert to `False` (per spec assumption).

**State transitions**:

```text
┌──────────┐   mark_complete()   ┌───────────┐
│ Incomplete│ ─────────────────→ │ Completed │
│ (False)   │                    │ (True)    │
└──────────┘                    └───────────┘
```

No reverse transition. No additional states.

## Storage

### In-Memory Store (inside TodoService)

| Attribute | Type | Purpose |
|-----------|------|---------|
| _tasks | dict[int, Task] | Maps task ID to Task instance; O(1) lookup |
| _next_id | int | Auto-increment counter, starts at 1, never decrements |

**Invariants**:
- Every key in `_tasks` equals the `id` field of its corresponding
  Task value.
- `_next_id` is always greater than any key in `_tasks`.
- Deleted tasks are removed from `_tasks`; their IDs are never
  reassigned.

## Relationships

Phase I has a single entity with no relationships. Future phases will
introduce User → Task relationships (Phase II) and Agent → Action
mappings (Phase III).
