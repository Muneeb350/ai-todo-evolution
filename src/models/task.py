from dataclasses import dataclass, field


@dataclass
class Task:
    """Represents a single todo item."""

    id: int
    title: str
    completed: bool = field(default=False)

    def mark_complete(self) -> None:
        """Mark this task as complete. Raises ValueError if already complete."""
        if self.completed:
            raise ValueError(f"Task {self.id} is already complete")
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark this task as incomplete. Raises ValueError if already incomplete."""
        if not self.completed:
            raise ValueError(f"Task {self.id} is already incomplete")
        self.completed = False
