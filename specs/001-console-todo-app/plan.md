# Implementation Plan: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-13 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a command-line Todo application in Python 3.13+ that stores tasks
in memory using a layered architecture (CLI → Service → Model). The app
provides full CRUD operations (add, view, update, mark complete, delete)
through a loop-based numbered menu with input validation and graceful
error handling. No external dependencies; project managed with UV.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python dictionary keyed by task ID)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: Instant response for all operations (<100ms)
**Constraints**: No database, no file I/O, no GUI, no web framework, no external libraries
**Scale/Scope**: Single-user, single-session, in-memory only

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| # | Principle | Status | Evidence |
|---|-----------|--------|----------|
| I | Simplicity First | PASS | In-memory storage, console UI, no frameworks, no abstractions beyond what Phase I requires |
| II | Incremental Evolution | PASS | Phase I is independently runnable; layered structure supports future phases without breaking changes |
| III | Production-Grade Engineering | PASS | Type hints on all signatures, Black formatting, modular 3-package structure, input validation at CLI boundary |
| IV | Clean Architecture | PASS | Three-layer design: CLI → Service → Model; single responsibility per module; dependencies flow inward only |
| V | Type Safety & Validation | PASS | All function signatures typed; runtime validation on all user inputs; no `Any` types used |
| VI | AI-Native Design | N/A | AI integration is Phase III; not applicable to Phase I |
| VII | DevOps Readiness | PASS | UV for env management; no hardcoded values; testable code; graceful Ctrl+C shutdown |

**Gate result**: PASS — no violations. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── service-api.md   # Internal service contract
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass
├── services/
│   ├── __init__.py
│   └── todo_service.py  # CRUD business logic + in-memory store
├── cli/
│   ├── __init__.py
│   └── menu.py          # Menu display, input handling, validation
└── main.py              # Entry point: instantiate service, run CLI loop

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py         # Task model tests
│   └── test_todo_service.py # Service logic tests
└── integration/
    ├── __init__.py
    └── test_cli.py          # CLI integration tests (stdin/stdout)

pyproject.toml               # UV project config, Black, pytest
```

**Structure Decision**: Single project layout selected. The `src/` directory
uses a three-package structure (`models`, `services`, `cli`) reflecting the
layered architecture. Tests mirror source layout with `unit/` and
`integration/` separation. This is the simplest structure that satisfies
Constitution Principle IV (Clean Architecture) without over-engineering.

## Complexity Tracking

> No violations detected. Table intentionally left empty.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| — | — | — |
