"""
Unit tests for the TodoService in the In-Memory Python Console Todo Application.
"""

import unittest
from src.services.todo_service import TodoService
from src.models.task import Task


class TestTodoService(unittest.TestCase):
    """
    Unit tests for the TodoService class.
    """

    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()

    def test_add_task_success(self):
        """Test adding a task successfully through the service."""
        task = self.service.add_task("Test Title", "Test Description")

        self.assertIsInstance(task, Task)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)
        self.assertEqual(task.id, 1)

    def test_add_task_without_description(self):
        """Test adding a task without description through the service."""
        task = self.service.add_task("Test Title")

        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")

    def test_add_multiple_tasks_get_unique_ids(self):
        """Test that adding multiple tasks assigns unique IDs."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_add_task_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.add_task("")

    def test_get_task_exists(self):
        """Test getting an existing task through the service."""
        added_task = self.service.add_task("Test Title")
        retrieved_task = self.service.get_task(added_task.id)

        self.assertEqual(retrieved_task.id, added_task.id)
        self.assertEqual(retrieved_task.title, added_task.title)

    def test_get_task_not_exists(self):
        """Test getting a non-existing task through the service."""
        retrieved_task = self.service.get_task(999)

        self.assertIsNone(retrieved_task)

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_multiple(self):
        """Test getting all tasks when multiple exist."""
        task1 = self.service.add_task("Task 1")
        task3 = self.service.add_task("Task 3")
        task2 = self.service.add_task("Task 2")

        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 3)
        # Should be sorted by ID
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_update_task_exists_and_updates(self):
        """Test updating an existing task through the service."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, "New Title", "New Description")

        self.assertTrue(success)
        updated_task = self.service.get_task(task.id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_partial_update_title_only(self):
        """Test partially updating a task (title only) through the service."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, title="New Title")

        self.assertTrue(success)
        updated_task = self.service.get_task(task.id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Original Description")

    def test_update_task_partial_update_description_only(self):
        """Test partially updating a task (description only) through the service."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, description="New Description")

        self.assertTrue(success)
        updated_task = self.service.get_task(task.id)
        self.assertEqual(updated_task.title, "Original Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_nonexistent(self):
        """Test updating a non-existent task through the service."""
        success = self.service.update_task(999, "New Title")

        self.assertFalse(success)

    def test_update_task_empty_title_raises_error(self):
        """Test that updating with empty title raises ValueError."""
        task = self.service.add_task("Original Title")
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="")

    def test_delete_task_exists(self):
        """Test deleting an existing task through the service."""
        task = self.service.add_task("Test Title")
        success = self.service.delete_task(task.id)

        self.assertTrue(success)
        self.assertIsNone(self.service.get_task(task.id))

    def test_delete_task_not_exists(self):
        """Test deleting a non-existent task through the service."""
        success = self.service.delete_task(999)

        self.assertFalse(success)

    def test_toggle_task_status_exists(self):
        """Test toggling status of an existing task through the service."""
        task = self.service.add_task("Test Title")
        # Initially False
        self.assertFalse(task.completed)

        # Toggle to True
        success = self.service.toggle_task_status(task.id)
        self.assertTrue(success)
        self.assertTrue(task.completed)

        # Toggle back to False
        success = self.service.toggle_task_status(task.id)
        self.assertTrue(success)
        self.assertFalse(task.completed)

    def test_toggle_task_status_not_exists(self):
        """Test toggling status of a non-existent task through the service."""
        success = self.service.toggle_task_status(999)

        self.assertFalse(success)


if __name__ == '__main__':
    unittest.main()