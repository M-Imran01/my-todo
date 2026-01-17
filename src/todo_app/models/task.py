"""
Task model for the Todo CLI application.

Represents a todo item with id (integer, unique, auto-incremented),
title (string, required, non-empty), description (string, optional),
completed (boolean, default: false)
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Task title (required, non-empty)
        description (str): Optional task description
        completed (bool): Whether the task is completed (default: False)
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace")

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title}"

    def to_detailed_str(self) -> str:
        """Return a detailed string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        details = f"{self.id}. {self.title}\n"
        details += f"   Status: {status}\n"
        if self.description:
            details += f"   Description: {self.description}"
        return details