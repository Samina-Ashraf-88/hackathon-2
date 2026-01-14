"""
TodoService for the In-Memory Python Console Todo Application.
Provides business logic for CRUD operations on tasks.
"""

from typing import List, Optional
from src.models.task import Task, TaskList


class TodoService:
    """
    Service class that provides business logic for CRUD operations on tasks.
    """

    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Adds a new task to the task list.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If title is empty or just whitespace
        """
        return self.task_list.add_task(title, description)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a specific task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task if found, None otherwise
        """
        return self.task_list.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the task list.

        Returns:
            List of all Task objects sorted by ID
        """
        return self.task_list.get_all_tasks()

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates a task's properties.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            bool: True if update successful, False if task not found
        """
        return self.task_list.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            bool: True if deletion successful, False if task not found
        """
        return self.task_list.delete_task(task_id)

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            bool: True if toggle successful, False if task not found
        """
        return self.task_list.toggle_task_status(task_id)