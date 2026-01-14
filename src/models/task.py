"""
Task data model for the In-Memory Python Console Todo Application.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with attributes for tracking and management.

    Attributes:
        id: Integer (unique identifier, auto-generated, positive integer)
        title: String (required, non-empty after stripping whitespace)
        description: String (optional, can be empty string)
        completed: Boolean (default False, indicates completion status)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate required fields after initialization."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty or just whitespace")

    @property
    def status_symbol(self) -> str:
        """Return the status symbol for display (✔ for complete, ✗ for incomplete)."""
        return "✔" if self.completed else "✗"


class TaskList:
    """
    In-memory collection of Task entities with CRUD operations.

    Attributes:
        tasks: Dictionary mapping task ID (int) to Task objects
        next_id: Integer counter for generating unique IDs
    """

    def __init__(self):
        self.tasks = {}
        self.next_id = 1
        # Memory threshold - warn when approaching large number of tasks
        self.memory_warning_threshold = 1000

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates and stores a new Task.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If title is empty or just whitespace
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty or just whitespace")

        # Check if we're approaching memory limits
        if len(self.tasks) >= self.memory_warning_threshold:
            print(f"⚠️  Warning: Task list contains {len(self.tasks)} tasks. "
                  f"Consider removing completed tasks to save memory.")

        task = Task(id=self.next_id, title=title.strip(), description=description.strip())
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a specific Task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task if found, None otherwise
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        Returns all Tasks in insertion order.

        Returns:
            List of all Task objects sorted by ID
        """
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates Task properties.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            bool: True if update successful, False if task not found
        """
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty or just whitespace")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes Task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            bool: True if deletion successful, False if task not found
        """
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles completion status.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            bool: True if toggle successful, False if task not found
        """
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]
        task.completed = not task.completed
        return True