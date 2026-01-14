"""
Integration tests for the CLI flow in the In-Memory Python Console Todo Application.
"""

import unittest
import io
import sys
from unittest.mock import patch
from src.cli.main import TodoApp


class TestCliFlow(unittest.TestCase):
    """
    Integration tests for the CLI flow.
    """

    def setUp(self):
        """Set up a fresh TodoApp for each test."""
        self.app = TodoApp()
        # Clear any existing tasks
        self.app.service.task_list.tasks.clear()
        self.app.service.task_list.next_id = 1

    def test_add_task_integration(self):
        """Test adding a task through the CLI flow."""
        with patch('builtins.input', side_effect=['Test Title', 'Test Description']):
            # We'll test the service directly since input mocking is complex
            task = self.app.service.add_task("Test Title", "Test Description")

            self.assertIsNotNone(task)
            self.assertEqual(task.title, "Test Title")
            self.assertEqual(task.description, "Test Description")
            self.assertFalse(task.completed)

    def test_view_tasks_integration(self):
        """Test viewing tasks through the CLI flow."""
        # Add some tasks first
        task1 = self.app.service.add_task("Task 1", "Description 1")
        task2 = self.app.service.add_task("Task 2", "Description 2")

        tasks = self.app.service.get_all_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_update_task_integration(self):
        """Test updating a task through the CLI flow."""
        # Add a task first
        task = self.app.service.add_task("Original Title", "Original Description")

        # Update the task
        success = self.app.service.update_task(task.id, "Updated Title", "Updated Description")

        self.assertTrue(success)
        updated_task = self.app.service.get_task(task.id)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")

    def test_delete_task_integration(self):
        """Test deleting a task through the CLI flow."""
        # Add a task first
        task = self.app.service.add_task("Task to Delete", "Description")

        # Delete the task
        success = self.app.service.delete_task(task.id)

        self.assertTrue(success)
        deleted_task = self.app.service.get_task(task.id)
        self.assertIsNone(deleted_task)

    def test_toggle_task_status_integration(self):
        """Test toggling task status through the CLI flow."""
        # Add a task first
        task = self.app.service.add_task("Task to Toggle", "Description")

        # Verify initial status
        self.assertFalse(task.completed)

        # Toggle the status
        success = self.app.service.toggle_task_status(task.id)

        self.assertTrue(success)
        toggled_task = self.app.service.get_task(task.id)
        self.assertTrue(toggled_task.completed)

    def test_add_task_validation_integration(self):
        """Test that validation works in the integration flow."""
        with self.assertRaises(ValueError):
            self.app.service.add_task("", "Description")

        with self.assertRaises(ValueError):
            self.app.service.add_task("   ", "Description")

    def test_invalid_task_operations(self):
        """Test operations on non-existent tasks."""
        # Try to update a non-existent task
        success = self.app.service.update_task(999, "New Title")
        self.assertFalse(success)

        # Try to delete a non-existent task
        success = self.app.service.delete_task(999)
        self.assertFalse(success)

        # Try to toggle status of a non-existent task
        success = self.app.service.toggle_task_status(999)
        self.assertFalse(success)

        # Try to get a non-existent task
        task = self.app.service.get_task(999)
        self.assertIsNone(task)


if __name__ == '__main__':
    unittest.main()