from src.models.task import Task


class TodoService:
    """Business logic for managing todo tasks in memory."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """Create a new task. Raises ValueError if title is empty."""
        stripped = title.strip()
        if not stripped:
            raise ValueError("Task title must not be empty")
        task = Task(id=self._next_id, title=stripped)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def list_tasks(self) -> list[Task]:
        """Return all tasks in insertion order."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, new_title: str) -> Task:
        """Update task title. Raises KeyError/ValueError."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        stripped = new_title.strip()
        if not stripped:
            raise ValueError("Task title must not be empty")
        self._tasks[task_id].title = stripped
        return self._tasks[task_id]

    def mark_complete(self, task_id: int) -> Task:
        """Mark task as complete. Raises KeyError/ValueError."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        self._tasks[task_id].mark_complete()
        return self._tasks[task_id]

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark task as incomplete. Raises KeyError/ValueError."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        self._tasks[task_id].mark_incomplete()
        return self._tasks[task_id]

    def delete_task(self, task_id: int) -> Task:
        """Delete a task. Raises KeyError if not found."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        return self._tasks.pop(task_id)
