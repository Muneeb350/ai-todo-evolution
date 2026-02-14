from src.services.todo_service import TodoService
from src.cli.menu import run


def main() -> None:
    """Entry point for the Todo application."""
    service = TodoService()
    try:
        run(service)
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
