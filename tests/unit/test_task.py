import pytest

from src.models.task import Task


class TestTaskCreation:
    def test_create_task_with_defaults(self) -> None:
        task = Task(id=1, title="Buy groceries")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_create_task_with_completed(self) -> None:
        task = Task(id=2, title="Done task", completed=True)
        assert task.completed is True

    def test_repr_output(self) -> None:
        task = Task(id=1, title="Buy groceries")
        result = repr(task)
        assert "Task" in result
        assert "1" in result
        assert "Buy groceries" in result


class TestMarkComplete:
    def test_mark_complete_transitions_to_true(self) -> None:
        task = Task(id=1, title="Buy groceries")
        task.mark_complete()
        assert task.completed is True

    def test_mark_complete_on_already_complete_raises(self) -> None:
        task = Task(id=1, title="Buy groceries", completed=True)
        with pytest.raises(ValueError, match="already complete"):
            task.mark_complete()


class TestMarkIncomplete:
    def test_mark_incomplete_transitions_to_false(self) -> None:
        task = Task(id=1, title="Buy groceries", completed=True)
        task.mark_incomplete()
        assert task.completed is False

    def test_mark_incomplete_on_already_incomplete_raises(self) -> None:
        task = Task(id=1, title="Buy groceries", completed=False)
        with pytest.raises(ValueError, match="already incomplete"):
            task.mark_incomplete()
