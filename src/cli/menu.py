from src.services.todo_service import TodoService

MENU_TEXT = """
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task as Complete
5. Mark Task as Incomplete
6. Delete Task
7. Exit
"""


def display_menu() -> None:
    """Print the main menu."""
    print(MENU_TEXT)


def get_menu_choice() -> int:
    """Read and validate menu choice. Returns int 1-7 or -1 for invalid."""
    raw = input("Choose an option (1-7): ").strip()
    try:
        choice = int(raw)
    except ValueError:
        return -1
    if choice < 1 or choice > 7:
        return -1
    return choice


def _read_task_id() -> int:
    """Prompt for a task ID and validate it is a positive integer."""
    raw = input("Enter task ID: ").strip()
    try:
        task_id = int(raw)
    except ValueError:
        raise ValueError("Invalid input: please enter a numeric ID")
    return task_id


def handle_add_task(service: TodoService) -> None:
    """Prompt for title and add a new task."""
    title = input("Enter task title: ")
    try:
        task = service.add_task(title)
        print(f"Task created: [{task.id}] {task.title}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_tasks(service: TodoService) -> None:
    """Display all tasks in a formatted table."""
    tasks = service.list_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'ID':<4} | {'Title':<30} | {'Status'}")
    print(f"{'-' * 4}-+-{'-' * 30}-+-{'-' * 10}")
    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        print(f"{task.id:<4} | {task.title:<30} | {status}")


def handle_update_task(service: TodoService) -> None:
    """Prompt for task ID and new title, then update."""
    try:
        task_id = _read_task_id()
        new_title = input("Enter new title: ")
        task = service.update_task(task_id, new_title)
        print(f"Task updated: [{task.id}] {task.title}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def handle_mark_complete(service: TodoService) -> None:
    """Prompt for task ID and mark it complete."""
    try:
        task_id = _read_task_id()
        task = service.mark_complete(task_id)
        print(f"Task completed: [{task.id}] {task.title}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def handle_mark_incomplete(service: TodoService) -> None:
    """Prompt for task ID and mark it incomplete."""
    try:
        task_id = _read_task_id()
        task = service.mark_incomplete(task_id)
        print(f"Task marked as incomplete: [{task.id}] {task.title}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def handle_delete_task(service: TodoService) -> None:
    """Prompt for task ID and delete the task."""
    try:
        task_id = _read_task_id()
        task = service.delete_task(task_id)
        print(f"Task deleted: [{task.id}] {task.title}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def run(service: TodoService) -> None:
    """Main application loop."""
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == -1:
            print("Error: Invalid option. Please enter a number between 1 and 7.")
            continue

        if choice == 1:
            handle_add_task(service)
        elif choice == 2:
            handle_view_tasks(service)
        elif choice == 3:
            handle_update_task(service)
        elif choice == 4:
            handle_mark_complete(service)
        elif choice == 5:
            handle_mark_incomplete(service)
        elif choice == 6:
            handle_delete_task(service)
        elif choice == 7:
            print("Goodbye!")
            break
