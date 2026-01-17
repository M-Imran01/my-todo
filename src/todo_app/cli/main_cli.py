"""
Main CLI interface for the Todo CLI application.

Provides the menu-driven interface for interacting with tasks.
"""

from typing import Optional
from ..services.task_service import TaskService
from ..utils.validators import (
    validate_task_title,
    validate_task_id,
    validate_menu_choice,
    sanitize_input,
    is_empty_or_whitespace,
)


class TodoApp:
    """
    Main application class for the Todo CLI application.

    Manages the CLI interface and coordinates with the task service.
    """

    def __init__(self):
        """Initialize the Todo application with a task service."""
        self.task_service = TaskService()
        self.running = True

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*40)
        print("           TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete / Incomplete")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> int:
        """
        Get and validate the user's menu choice.

        Returns:
            int: Valid menu choice (1-6)
        """
        while True:
            choice = input("Please select an option (1-6): ").strip()
            if validate_menu_choice(choice):
                return int(choice)
            print("Invalid choice. Please enter a number between 1 and 6.")

    def add_task_handler(self):
        """Handle the add task functionality."""
        print("\n--- Add New Task ---")

        while True:
            title = input("Enter task title: ").strip()

            if not validate_task_title(title):
                print("Error: Task title cannot be empty or contain only whitespace.")
                retry = input("Would you like to try again? (y/n): ").strip().lower()
                if retry != 'y':
                    return
                continue

            description = input("Enter task description (optional): ").strip()
            break

        try:
            task_id = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error adding task: {e}")

    def view_tasks_handler(self):
        """Handle the view tasks functionality."""
        print("\n--- View All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks available.")
            return

        print(f"\nTotal tasks: {len(tasks)}")
        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            print(f"{task.id}. [{status}] {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
            print()

    def update_task_handler(self):
        """Handle the update task functionality."""
        print("\n--- Update Task ---")

        if not self.task_service.get_all_tasks():
            print("No tasks available to update.")
            return

        task_id_str = input("Enter the task ID to update: ").strip()

        if not validate_task_id(task_id_str):
            print("Error: Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_str)
        task = self.task_service.get_task_by_id(task_id)

        if not task:
            print(f"Error: No task found with ID {task_id}.")
            return

        print(f"Current task: {task.to_detailed_str()}")

        # Get new title (keep current if empty input)
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        if new_title == "":
            new_title = task.title

        # Get new description (keep current if empty input)
        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
        if new_description == "":
            new_description = task.description

        try:
            success = self.task_service.update_task(task_id, new_title, new_description)
            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task {task_id}.")
        except ValueError as e:
            print(f"Error updating task: {e}")

    def delete_task_handler(self):
        """Handle the delete task functionality."""
        print("\n--- Delete Task ---")

        if not self.task_service.get_all_tasks():
            print("No tasks available to delete.")
            return

        task_id_str = input("Enter the task ID to delete: ").strip()

        if not validate_task_id(task_id_str):
            print("Error: Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_str)
        task = self.task_service.get_task_by_id(task_id)

        if not task:
            print(f"Error: No task found with ID {task_id}.")
            return

        print(f"You are about to delete: {task.to_detailed_str()}")
        confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()

        if confirm == 'y':
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        else:
            print("Deletion cancelled.")

    def toggle_task_completion_handler(self):
        """Handle the toggle task completion functionality."""
        print("\n--- Mark Task Complete / Incomplete ---")

        if not self.task_service.get_all_tasks():
            print("No tasks available.")
            return

        task_id_str = input("Enter the task ID to toggle completion: ").strip()

        if not validate_task_id(task_id_str):
            print("Error: Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_str)
        task = self.task_service.get_task_by_id(task_id)

        if not task:
            print(f"Error: No task found with ID {task_id}.")
            return

        success = self.task_service.toggle_task_completion(task_id)
        if success:
            status = "completed" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Failed to toggle completion status for task {task_id}.")

    def exit_handler(self):
        """Handle the exit functionality."""
        print("Thank you for using the Todo CLI application. Goodbye!")
        self.running = False

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo CLI Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task_handler()
            elif choice == 2:
                self.view_tasks_handler()
            elif choice == 3:
                self.update_task_handler()
            elif choice == 4:
                self.delete_task_handler()
            elif choice == 5:
                self.toggle_task_completion_handler()
            elif choice == 6:
                self.exit_handler()

            # Pause to let user see results before showing menu again
            if self.running and choice != 6:
                input("\nPress Enter to continue...")