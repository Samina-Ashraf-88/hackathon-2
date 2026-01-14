"""
Unit tests for the Task model in the In-Memory Python Console Todo Application.
"""

import unittest
from src.models.task import Task, TaskList


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """

    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

    def test_task_creation_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_task_completed_default_false(self):
        """Test that completed defaults to False."""
        task = Task(id=1, title="Test Task")
        self.assertFalse(task.completed)

    def test_task_completed_true(self):
        """Test that completed can be set to True."""
        task = Task(id=1, title="Test Task", completed=True)
        self.assertTrue(task.completed)

    def test_task_empty_title_raises_error(self):
        """Test that creating a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(id=1, title="", description="Test Description")

    def test_task_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(id=1, title="   ", description="Test Description")

    def test_task_post_init_validation(self):
        """Test that __post_init__ validates title properly."""
        with self.assertRaises(ValueError):
            Task(id=1, title="  \t\n  ", description="Test Description")

    def test_status_symbol_property_complete(self):
        """Test status_symbol property for completed task."""
        task = Task(id=1, title="Test Task", completed=True)
        self.assertEqual(task.status_symbol, "✔")

    def test_status_symbol_property_incomplete(self):
        """Test status_symbol property for incomplete task."""
        task = Task(id=1, title="Test Task", completed=False)
        self.assertEqual(task.status_symbol, "✗")


class TestTaskList(unittest.TestCase):
    """
    Unit tests for the TaskList class.
    """

    def setUp(self):
        """Set up a fresh TaskList for each test."""
        self.task_list = TaskList()

    def test_add_task_success(self):
        """Test adding a task successfully."""
        task = self.task_list.add_task("Test Title", "Test Description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)
        self.assertIn(1, self.task_list.tasks)

    def test_add_task_without_description(self):
        """Test adding a task without description."""
        task = self.task_list.add_task("Test Title")
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")

    def test_add_task_assigns_unique_ids(self):
        """Test that tasks get unique IDs."""
        task1 = self.task_list.add_task("Task 1")
        task2 = self.task_list.add_task("Task 2")
        task3 = self.task_list.add_task("Task 3")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_add_task_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.task_list.add_task("")

    def test_get_task_exists(self):
        """Test getting an existing task."""
        task = self.task_list.add_task("Test Title")
        retrieved_task = self.task_list.get_task(task.id)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.title, task.title)

    def test_get_task_not_exists(self):
        """Test getting a non-existing task."""
        retrieved_task = self.task_list.get_task(999)
        self.assertIsNone(retrieved_task)

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tasks = self.task_list.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_multiple(self):
        """Test getting all tasks when multiple exist."""
        task1 = self.task_list.add_task("Task 1")
        task3 = self.task_list.add_task("Task 3")
        task2 = self.task_list.add_task("Task 2")

        tasks = self.task_list.get_all_tasks()
        self.assertEqual(len(tasks), 3)
        # Should be sorted by ID
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_update_task_exists_and_updates(self):
        """Test updating an existing task."""
        task = self.task_list.add_task("Original Title", "Original Description")
        success = self.task_list.update_task(task.id, "New Title", "New Description")

        self.assertTrue(success)
        updated_task = self.task_list.get_task(task.id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_partial_update_title_only(self):
        """Test partially updating a task (title only)."""
        task = self.task_list.add_task("Original Title", "Original Description")
        success = self.task_list.update_task(task.id, title="New Title")

        self.assertTrue(success)
        updated_task = self.task_list.get_task(task.id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Original Description")

    def test_update_task_partial_update_description_only(self):
        """Test partially updating a task (description only)."""
        task = self.task_list.add_task("Original Title", "Original Description")
        success = self.task_list.update_task(task.id, description="New Description")

        self.assertTrue(success)
        updated_task = self.task_list.get_task(task.id)
        self.assertEqual(updated_task.title, "Original Title")
        self.assertEqual(updated_task.description, "New Description")

    def test_update_task_nonexistent(self):
        """Test updating a non-existent task."""
        success = self.task_list.update_task(999, "New Title")
        self.assertFalse(success)

    def test_update_task_empty_title_raises_error(self):
        """Test that updating with empty title raises ValueError."""
        task = self.task_list.add_task("Original Title")
        with self.assertRaises(ValueError):
            self.task_list.update_task(task.id, title="")

    def test_delete_task_exists(self):
        """Test deleting an existing task."""
        task = self.task_list.add_task("Test Title")
        success = self.task_list.delete_task(task.id)

        self.assertTrue(success)
        self.assertNotIn(task.id, self.task_list.tasks)
        self.assertIsNone(self.task_list.get_task(task.id))

    def test_delete_task_not_exists(self):
        """Test deleting a non-existent task."""
        success = self.task_list.delete_task(999)
        self.assertFalse(success)

    def test_toggle_task_status_exists(self):
        """Test toggling status of an existing task."""
        task = self.task_list.add_task("Test Title")
        # Initially False
        self.assertFalse(task.completed)

        # Toggle to True
        success = self.task_list.toggle_task_status(task.id)
        self.assertTrue(success)
        self.assertTrue(task.completed)

        # Toggle back to False
        success = self.task_list.toggle_task_status(task.id)
        self.assertTrue(success)
        self.assertFalse(task.completed)

    def test_toggle_task_status_not_exists(self):
        """Test toggling status of a non-existent task."""
        success = self.task_list.toggle_task_status(999)
        self.assertFalse(success)

    def test_task_validation_on_creation(self):
        """Test that task creation validates title."""
        with self.assertRaises(ValueError):
            self.task_list.add_task("   ")  # whitespace-only title


if __name__ == '__main__':
    unittest.main()