# Quickstart: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-13

## Prerequisites

- Python 3.13+
- UV package manager installed ([https://docs.astral.sh/uv/](https://docs.astral.sh/uv/))

## Setup

```bash
# Clone and navigate to project
cd hackathon-2

# Create virtual environment and install dependencies
uv sync

# Verify installation
uv run python --version
```

## Run the Application

```bash
uv run python -m src.main
```

The application displays a numbered menu:

```text
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task as Complete
5. Delete Task
6. Exit
Choose an option (1-6):
```

## Run Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run only unit tests
uv run pytest tests/unit/

# Run only integration tests
uv run pytest tests/integration/
```

## Usage Examples

### Add a task
```text
Choose an option (1-6): 1
Enter task title: Buy groceries
Task created: [1] Buy groceries
```

### View all tasks
```text
Choose an option (1-6): 2
ID  | Title            | Status
----|------------------|----------
1   | Buy groceries    | Incomplete
```

### Update a task title
```text
Choose an option (1-6): 3
Enter task ID: 1
Enter new title: Buy organic groceries
Task updated: [1] Buy organic groceries
```

### Mark a task as complete
```text
Choose an option (1-6): 4
Enter task ID: 1
Task completed: [1] Buy organic groceries
```

### Delete a task
```text
Choose an option (1-6): 5
Enter task ID: 1
Task deleted: [1] Buy organic groceries
```

### Exit
```text
Choose an option (1-6): 6
Goodbye!
```

## Project Structure

```text
src/
├── models/task.py          # Task dataclass
├── services/todo_service.py # Business logic
├── cli/menu.py             # CLI interface
└── main.py                 # Entry point

tests/
├── unit/                   # Unit tests
└── integration/            # CLI integration tests
```
