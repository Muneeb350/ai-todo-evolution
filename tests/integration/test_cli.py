import pytest

from src.services.todo_service import TodoService
from src.cli.menu import (
    get_menu_choice,
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_mark_complete,
    handle_mark_incomplete,
    handle_delete_task,
    run,
)

# --- US1: Add and View Tasks ---


class TestAddTaskFlow:
    def test_add_task_success(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "Buy groceries")
        handle_add_task(service)
        output = capsys.readouterr().out
        assert "Task created" in output
        assert "[1]" in output
        assert "Buy groceries" in output

    def test_add_task_empty_title(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "")
        handle_add_task(service)
        output = capsys.readouterr().out
        assert "Error" in output

    def test_add_task_whitespace_title(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "   ")
        handle_add_task(service)
        output = capsys.readouterr().out
        assert "Error" in output


class TestViewTasksFlow:
    def test_view_tasks_empty(self, capsys: pytest.CaptureFixture[str]) -> None:
        service = TodoService()
        handle_view_tasks(service)
        output = capsys.readouterr().out
        assert "No tasks found" in output

    def test_view_tasks_with_tasks(self, capsys: pytest.CaptureFixture[str]) -> None:
        service = TodoService()
        service.add_task("Task A")
        service.add_task("Task B")
        handle_view_tasks(service)
        output = capsys.readouterr().out
        assert "Task A" in output
        assert "Task B" in output
        assert "Incomplete" in output


# --- US2: Update and Complete Tasks ---


class TestUpdateTaskFlow:
    def test_update_task_success(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Old title")
        inputs = iter(["1", "New title"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))
        handle_update_task(service)
        output = capsys.readouterr().out
        assert "Task updated" in output
        assert "New title" in output

    def test_update_task_invalid_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        inputs = iter(["99", "New title"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))
        handle_update_task(service)
        output = capsys.readouterr().out
        assert "Error" in output

    def test_update_task_non_numeric_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "abc")
        handle_update_task(service)
        output = capsys.readouterr().out
        assert "Error" in output


class TestMarkCompleteFlow:
    def test_mark_complete_success(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Task")
        monkeypatch.setattr("builtins.input", lambda _: "1")
        handle_mark_complete(service)
        output = capsys.readouterr().out
        assert "Task completed" in output

    def test_mark_complete_already_complete(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Task")
        service.mark_complete(1)
        monkeypatch.setattr("builtins.input", lambda _: "1")
        handle_mark_complete(service)
        output = capsys.readouterr().out
        assert "Error" in output
        assert "already complete" in output

    def test_mark_complete_invalid_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "99")
        handle_mark_complete(service)
        output = capsys.readouterr().out
        assert "Error" in output


# --- Mark Incomplete ---


class TestMarkIncompleteFlow:
    def test_mark_incomplete_success(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Task")
        service.mark_complete(1)
        monkeypatch.setattr("builtins.input", lambda _: "1")
        handle_mark_incomplete(service)
        output = capsys.readouterr().out
        assert "incomplete" in output
        assert service.list_tasks()[0].completed is False

    def test_mark_incomplete_already_incomplete(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Task")
        monkeypatch.setattr("builtins.input", lambda _: "1")
        handle_mark_incomplete(service)
        output = capsys.readouterr().out
        assert "Error" in output
        assert "already incomplete" in output

    def test_mark_incomplete_invalid_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "99")
        handle_mark_incomplete(service)
        output = capsys.readouterr().out
        assert "Error" in output


# --- US3: Delete Tasks ---


class TestDeleteTaskFlow:
    def test_delete_task_success(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        service.add_task("Delete me")
        monkeypatch.setattr("builtins.input", lambda _: "1")
        handle_delete_task(service)
        output = capsys.readouterr().out
        assert "Task deleted" in output
        assert "Delete me" in output
        assert service.list_tasks() == []

    def test_delete_task_invalid_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "99")
        handle_delete_task(service)
        output = capsys.readouterr().out
        assert "Error" in output

    def test_delete_task_non_numeric_id(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "abc")
        handle_delete_task(service)
        output = capsys.readouterr().out
        assert "Error" in output


# --- US4: Navigation and Exit ---


class TestMenuNavigation:
    def test_invalid_menu_choice_number(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("builtins.input", lambda _: "8")
        assert get_menu_choice() == -1

    def test_invalid_menu_choice_zero(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("builtins.input", lambda _: "0")
        assert get_menu_choice() == -1

    def test_invalid_menu_choice_negative(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr("builtins.input", lambda _: "-1")
        assert get_menu_choice() == -1

    def test_invalid_menu_choice_text(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("builtins.input", lambda _: "abc")
        assert get_menu_choice() == -1

    def test_invalid_menu_choice_empty(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("builtins.input", lambda _: "")
        assert get_menu_choice() == -1

    def test_valid_menu_choices(self, monkeypatch: pytest.MonkeyPatch) -> None:
        for i in range(1, 8):
            monkeypatch.setattr("builtins.input", lambda _, v=i: str(v))
            assert get_menu_choice() == i

    def test_exit_displays_goodbye(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        monkeypatch.setattr("builtins.input", lambda _: "7")
        run(service)
        output = capsys.readouterr().out
        assert "Goodbye!" in output

    def test_invalid_then_exit(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()
        inputs = iter(["abc", "7"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))
        run(service)
        output = capsys.readouterr().out
        assert "Invalid option" in output
        assert "Goodbye!" in output

    def test_keyboard_interrupt_graceful(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        service = TodoService()

        def raise_interrupt(_: str) -> str:
            raise KeyboardInterrupt

        monkeypatch.setattr("builtins.input", raise_interrupt)
        from src.main import main as app_main

        # main() catches KeyboardInterrupt
        monkeypatch.setattr("src.main.TodoService", lambda: service)
        app_main()
        output = capsys.readouterr().out
        assert "Goodbye!" in output
