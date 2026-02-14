import pytest

from src.services.todo_service import TodoService


class TestAddTask:
    def test_add_task_returns_task_with_correct_fields(self) -> None:
        service = TodoService()
        task = service.add_task("Buy groceries")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_add_task_auto_increments_ids(self) -> None:
        service = TodoService()
        t1 = service.add_task("First")
        t2 = service.add_task("Second")
        assert t1.id == 1
        assert t2.id == 2

    def test_add_task_strips_whitespace(self) -> None:
        service = TodoService()
        task = service.add_task("  Buy groceries  ")
        assert task.title == "Buy groceries"

    def test_add_task_empty_title_raises(self) -> None:
        service = TodoService()
        with pytest.raises(ValueError, match="must not be empty"):
            service.add_task("")

    def test_add_task_whitespace_only_raises(self) -> None:
        service = TodoService()
        with pytest.raises(ValueError, match="must not be empty"):
            service.add_task("   ")


class TestListTasks:
    def test_list_tasks_returns_all_in_order(self) -> None:
        service = TodoService()
        service.add_task("First")
        service.add_task("Second")
        tasks = service.list_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "First"
        assert tasks[1].title == "Second"

    def test_list_tasks_empty_returns_empty_list(self) -> None:
        service = TodoService()
        assert service.list_tasks() == []


class TestUpdateTask:
    def test_update_task_changes_title(self) -> None:
        service = TodoService()
        service.add_task("Old title")
        updated = service.update_task(1, "New title")
        assert updated.title == "New title"

    def test_update_task_nonexistent_id_raises(self) -> None:
        service = TodoService()
        with pytest.raises(KeyError, match="not found"):
            service.update_task(99, "New title")

    def test_update_task_empty_title_raises(self) -> None:
        service = TodoService()
        service.add_task("Old title")
        with pytest.raises(ValueError, match="must not be empty"):
            service.update_task(1, "")


class TestMarkComplete:
    def test_mark_complete_sets_completed(self) -> None:
        service = TodoService()
        service.add_task("Task")
        result = service.mark_complete(1)
        assert result.completed is True

    def test_mark_complete_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(KeyError, match="not found"):
            service.mark_complete(99)

    def test_mark_complete_already_complete_raises(self) -> None:
        service = TodoService()
        service.add_task("Task")
        service.mark_complete(1)
        with pytest.raises(ValueError, match="already complete"):
            service.mark_complete(1)


class TestMarkIncomplete:
    def test_mark_incomplete_sets_completed_false(self) -> None:
        service = TodoService()
        service.add_task("Task")
        service.mark_complete(1)
        result = service.mark_incomplete(1)
        assert result.completed is False

    def test_mark_incomplete_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(KeyError, match="not found"):
            service.mark_incomplete(99)

    def test_mark_incomplete_already_incomplete_raises(self) -> None:
        service = TodoService()
        service.add_task("Task")
        with pytest.raises(ValueError, match="already incomplete"):
            service.mark_incomplete(1)


class TestDeleteTask:
    def test_delete_task_removes_it(self) -> None:
        service = TodoService()
        service.add_task("Task")
        service.delete_task(1)
        assert service.list_tasks() == []

    def test_delete_task_returns_deleted_task(self) -> None:
        service = TodoService()
        service.add_task("Task")
        deleted = service.delete_task(1)
        assert deleted.title == "Task"

    def test_delete_task_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(KeyError, match="not found"):
            service.delete_task(99)

    def test_deleted_id_not_reused(self) -> None:
        service = TodoService()
        service.add_task("First")
        service.delete_task(1)
        second = service.add_task("Second")
        assert second.id == 2

    def test_list_after_delete_shows_remaining(self) -> None:
        service = TodoService()
        service.add_task("Keep")
        service.add_task("Delete")
        service.add_task("Keep too")
        service.delete_task(2)
        remaining = service.list_tasks()
        assert len(remaining) == 2
        assert remaining[0].title == "Keep"
        assert remaining[1].title == "Keep too"
