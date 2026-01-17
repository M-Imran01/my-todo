"""
Unit tests for the validation utilities.
"""
import sys
import os

# Add src directory to Python path to import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../src/'))

from todo_app.utils.validators import (
    validate_task_title,
    validate_task_id,
    validate_menu_choice,
    sanitize_input,
    is_empty_or_whitespace,
)


def test_validate_task_title():
    """Test task title validation."""
    # Valid titles should return True
    assert validate_task_title("Valid title") == True
    assert validate_task_title("A") == True
    assert validate_task_title("   Title with spaces   ") == True

    # Invalid titles should return False
    assert validate_task_title("") == False
    assert validate_task_title("   ") == False
    assert validate_task_title("\t\n") == False


def test_validate_task_id():
    """Test task ID validation."""
    # Valid IDs should return True
    assert validate_task_id("1") == True
    assert validate_task_id("123") == True
    assert validate_task_id("9999") == True

    # Invalid IDs should return False
    assert validate_task_id("") == False
    assert validate_task_id("0") == False
    assert validate_task_id("-1") == False
    assert validate_task_id("abc") == False
    assert validate_task_id("1.5") == False
    assert validate_task_id("1 2") == False


def test_validate_menu_choice():
    """Test menu choice validation."""
    # Valid choices should return True
    assert validate_menu_choice("1") == True
    assert validate_menu_choice("2") == True
    assert validate_menu_choice("6") == True

    # Default range is 1-6, so these should return False
    assert validate_menu_choice("0") == False
    assert validate_menu_choice("7") == False
    assert validate_menu_choice("10") == False

    # Invalid input should return False
    assert validate_menu_choice("") == False
    assert validate_menu_choice("abc") == False
    assert validate_menu_choice("1.5") == False

    # Test custom range
    assert validate_menu_choice("1", 1, 3) == True
    assert validate_menu_choice("3", 1, 3) == True
    assert validate_menu_choice("4", 1, 3) == False


def test_sanitize_input():
    """Test input sanitization."""
    assert sanitize_input("  hello  ") == "hello"
    assert sanitize_input("  leading space") == "leading space"
    assert sanitize_input("trailing space  ") == "trailing space"
    assert sanitize_input("  both  ") == "both"
    assert sanitize_input("nochange") == "nochange"
    assert sanitize_input("") == ""


def test_is_empty_or_whitespace():
    """Test empty or whitespace check."""
    # Should return True for empty or whitespace-only strings
    assert is_empty_or_whitespace("") == True
    assert is_empty_or_whitespace(" ") == True
    assert is_empty_or_whitespace("   ") == True
    assert is_empty_or_whitespace("\t") == True
    assert is_empty_or_whitespace("\n") == True
    assert is_empty_or_whitespace("\t\n  ") == True

    # Should return False for non-empty strings
    assert is_empty_or_whitespace("a") == False
    assert is_empty_or_whitespace("hello") == False
    assert is_empty_or_whitespace(" hello ") == False


if __name__ == "__main__":
    test_validate_task_title()
    test_validate_task_id()
    test_validate_menu_choice()
    test_sanitize_input()
    test_is_empty_or_whitespace()
    print("All validator tests passed!")