# Research: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-13

## Overview

Phase I has no NEEDS CLARIFICATION items in the Technical Context. All
technology choices are straightforward and specified by the user. This
research document captures the rationale for each decision.

## Decision 1: Python Dataclass for Task Model

**Decision**: Use `dataclasses.dataclass` for the Task entity.

**Rationale**: Dataclasses are part of the Python standard library
(available since 3.7), provide `__init__`, `__repr__`, and `__eq__`
for free, support type annotations natively, and require zero external
dependencies. They are the simplest OOP construct that satisfies the
"object-oriented design required" constraint.

**Alternatives considered**:
- Plain class with manual `__init__`: More boilerplate, no benefit.
- NamedTuple: Immutable by default, making `mark_complete()` awkward.
- Pydantic BaseModel: External dependency; violates "no external
  libraries" constraint and Constitution Principle I (Simplicity First).
  Reserved for Phase II.

## Decision 2: Dictionary-Based In-Memory Store

**Decision**: Use a `dict[int, Task]` as the in-memory store inside
`TodoService`, with an integer counter for auto-incrementing IDs.

**Rationale**: Dictionary provides O(1) lookup by ID, which is the
primary access pattern for update, complete, and delete operations.
A counter (`_next_id`) that only increments ensures IDs are never
reused (per spec assumption). This is simpler than maintaining a
list and scanning for IDs.

**Alternatives considered**:
- `list[Task]`: Requires linear scan for ID lookup; deletion shifts
  indices; more error-prone.
- OrderedDict: Unnecessary — insertion order is preserved in standard
  dict since Python 3.7.

## Decision 3: UV for Environment Management

**Decision**: Use UV with `pyproject.toml` for project setup and
dependency management.

**Rationale**: UV is specified in the user requirements. It provides
fast Python environment management, supports `pyproject.toml` natively,
and handles virtual environment creation. For Phase I, the only dev
dependency is pytest.

**Alternatives considered**:
- pip + venv: More manual steps; UV is explicitly required.
- Poetry: Heavier tool; not specified by user.

## Decision 4: pytest for Testing

**Decision**: Use pytest as the test runner.

**Rationale**: pytest is the de-facto standard for Python testing. It
provides clear assertion syntax, fixtures, parameterization, and
stdin/stdout capture (`capsys`, `monkeypatch`) needed for CLI
integration tests. It is listed as a dev dependency only and does not
ship with the application.

**Alternatives considered**:
- unittest: Part of stdlib but more verbose; less ergonomic for
  fixtures and parameterized tests.
- No testing: Violates Constitution Principle III (testable code).

## Decision 5: Input Validation Strategy

**Decision**: Validate all user input at the CLI layer before passing
to the service layer. The service layer raises `ValueError` or
`KeyError` for business rule violations; the CLI catches and displays
user-friendly messages.

**Rationale**: This keeps validation at the system boundary (CLI) per
Constitution Principle V, while keeping the service layer clean and
testable without stdin/stdout concerns.

**Alternatives considered**:
- Validation in service layer only: CLI would need to handle raw
  exceptions; harder to provide context-specific error messages.
- Validation in both layers: Redundant for Phase I single-user console
  app; service-level validation via exceptions is sufficient as a
  safety net.

## Decision 6: Graceful Ctrl+C Handling

**Decision**: Wrap the main loop in a `try/except KeyboardInterrupt`
block in `main.py` that prints a goodbye message and exits with code 0.

**Rationale**: Simplest approach that satisfies FR-012. No signal
handlers or atexit hooks needed for a single-threaded console app.

**Alternatives considered**:
- `signal.signal(SIGINT, handler)`: Over-engineered for Phase I.
- `atexit.register()`: Does not suppress the stack trace on its own.
