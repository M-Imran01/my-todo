"""
Task service for the Todo CLI application.

Handles all business logic for task operations including
adding, retrieving, updating, deleting, and toggling completion status.
"""

from typing import List, Optional
from ..models.task import Task


class TaskService:
    """
    Service class for managing tasks in memory.

    Handles all CRUD operations for tasks with in-memory storage.
    """

    def __init__(self):
        """Initialize the task service with an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> int:
        """
        Add a new task to the in-memory collection.

        Args:
            title (str): Task title (required, non-empty)
            description (str): Optional task description

        Returns:
            int: ID of the newly created task

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        # Validate input
        if not title.strip():
            raise ValueError("Task title cannot be empty or whitespace")

        # Create new task with unique ID
        task = Task(id=self._next_id, title=title.strip(), description=description.strip())
        self._tasks.append(task)

        # Increment ID for next task
        self._next_id += 1

        return task.id

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.

        Returns:
            List[Task]: List of all tasks in the collection
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: Task object if found, None if not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's properties.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)

        Returns:
            bool: True if update successful, False if task not found

        Raises:
            ValueError: If title is provided but is empty or contains only whitespace
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Validate new title if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty or whitespace")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the collection.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if deletion successful, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self._tasks.remove(task)
        return True

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to update

        Returns:
            bool: True if toggle successful, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        return True

    def get_next_available_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self._next_id