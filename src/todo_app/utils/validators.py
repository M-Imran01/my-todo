"""
Input validation utilities for the Todo CLI application.

Provides functions to validate user input and ensure data integrity.
"""


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty or whitespace-only.

    Args:
        title (str): Task title to validate

    Returns:
        bool: True if title is valid, False otherwise
    """
    return bool(title) and bool(title.strip())


def validate_task_id(task_id: str) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id (str): Task ID to validate

    Returns:
        bool: True if task ID is valid, False otherwise
    """
    try:
        num_id = int(task_id)
        return num_id > 0
    except ValueError:
        return False


def validate_menu_choice(choice: str, min_choice: int = 1, max_choice: int = 6) -> bool:
    """
    Validate that a menu choice is a valid integer within the allowed range.

    Args:
        choice (str): Menu choice to validate
        min_choice (int): Minimum allowed choice (default: 1)
        max_choice (int): Maximum allowed choice (default: 6)

    Returns:
        bool: True if choice is valid, False otherwise
    """
    try:
        num_choice = int(choice)
        return min_choice <= num_choice <= max_choice
    except ValueError:
        return False


def sanitize_input(user_input: str) -> str:
    """
    Sanitize user input by stripping leading/trailing whitespace.

    Args:
        user_input (str): Raw user input

    Returns:
        str: Sanitized input with whitespace stripped
    """
    return user_input.strip()


def is_empty_or_whitespace(text: str) -> bool:
    """
    Check if a string is empty or contains only whitespace.

    Args:
        text (str): String to check

    Returns:
        bool: True if string is empty or whitespace-only, False otherwise
    """
    return not bool(text) or not bool(text.strip())