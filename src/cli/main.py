"""
Main CLI application for the In-Memory Python Console Todo Application.
"""

from src.services.todo_service import TodoService


class TodoApp:
    """
    Main CLI application class that handles user interaction.
    """

    def __init__(self):
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("========================")

    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        choice = input("Enter your choice (1-6): ")
        return self.sanitize_input(choice)

    def add_task_handler(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ")

        # Sanitize and validate input
        title = self.sanitize_input(title)
        if not title:
            print("Error: Task title cannot be empty!")
            return

        description = input("Enter task description (optional, press Enter to skip): ")
        description = self.sanitize_input(description, allow_empty=True)

        try:
            task = self.service.add_task(title, description)
            print(f"✓ Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def sanitize_input(self, input_str, allow_empty=False):
        """
        Sanitize user input by stripping whitespace.

        Args:
            input_str: The input string to sanitize
            allow_empty: Whether to allow empty strings after sanitization

        Returns:
            str: The sanitized string, or empty string if allowed
        """
        sanitized = input_str.strip() if input_str else ""
        if not allow_empty and not sanitized:
            return ""
        return sanitized

    def view_tasks_handler(self):
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
        print("-" * 60)
        for task in tasks:
            status = task.status_symbol
            title = task.title[:27] + "..." if len(task.title) > 30 else task.title
            desc = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} {status:<8} {title:<30} {desc}")

    def update_task_handler(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        try:
            task_id_input = input("Enter task ID to update: ")
            task_id = int(self.sanitize_input(task_id_input))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Check if task exists
        task = self.service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {task.title}")
        new_title_input = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
        new_desc_input = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ")

        # Sanitize inputs
        new_title = self.sanitize_input(new_title_input)
        new_desc = self.sanitize_input(new_desc_input, allow_empty=True)

        # Prepare update parameters
        update_params = {}
        if new_title:  # Only update if user provided a new title
            update_params['title'] = new_title
        if new_desc != "":  # Only update if user provided a new description
            update_params['description'] = new_desc

        if not update_params:
            print("No changes were made.")
            return

        success = self.service.update_task(task_id, **update_params)
        if success:
            print("✓ Task updated successfully.")
        else:
            print("Error: Failed to update task.")

    def delete_task_handler(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id_input = input("Enter task ID to delete: ")
            task_id = int(self.sanitize_input(task_id_input))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Confirm deletion
        task = self.service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Task to delete: {task.title}")
        confirm_input = input("Are you sure you want to delete this task? (y/N): ")
        confirm = self.sanitize_input(confirm_input).lower()

        if confirm in ['y', 'yes']:
            success = self.service.delete_task(task_id)
            if success:
                print("✓ Task deleted successfully.")
            else:
                print("Error: Failed to delete task.")
        else:
            print("Deletion cancelled.")

    def toggle_task_handler(self):
        """Handle toggling task completion status."""
        print("\n--- Toggle Task Status ---")
        try:
            task_id_input = input("Enter task ID to toggle: ")
            task_id = int(self.sanitize_input(task_id_input))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Check if task exists
        task = self.service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        success = self.service.toggle_task_status(task_id)
        if success:
            new_status = "completed" if task.completed else "incomplete"
            print(f"✓ Task status updated. Task is now {new_status}.")
        else:
            print("Error: Failed to toggle task status.")

    def exit_handler(self):
        """Handle exiting the application."""
        print("Thank you for using the Todo Application. Goodbye!")
        self.running = False

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task_handler()
            elif choice == '2':
                self.view_tasks_handler()
            elif choice == '3':
                self.update_task_handler()
            elif choice == '4':
                self.delete_task_handler()
            elif choice == '5':
                self.toggle_task_handler()
            elif choice == '6':
                self.exit_handler()
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")


def main():
    """Entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()