"""
Unit tests for the Task model.
"""
import sys
import os

# Add src directory to Python path to import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../src/'))

from todo_app.models.task import Task


def test_task_creation():
    """Test creating a task with valid parameters."""
    task = Task(id=1, title="Test task", description="Test description", completed=False)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed == False


def test_task_creation_defaults():
    """Test creating a task with default values."""
    task = Task(id=1, title="Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == ""
    assert task.completed == False


def test_task_validation():
    """Test that task validation raises error for empty title."""
    try:
        Task(id=1, title="", description="Test description")
        assert False, "Expected ValueError for empty title"
    except ValueError as e:
        assert str(e) == "Task title cannot be empty or whitespace"

    try:
        Task(id=1, title="   ", description="Test description")
        assert False, "Expected ValueError for whitespace-only title"
    except ValueError as e:
        assert str(e) == "Task title cannot be empty or whitespace"


def test_task_str_representation():
    """Test string representation of task."""
    task_completed = Task(id=1, title="Completed task", completed=True)
    task_pending = Task(id=2, title="Pending task", completed=False)

    assert str(task_completed) == "[✓] 1. Completed task"
    assert str(task_pending) == "[○] 2. Pending task"


def test_task_detailed_str():
    """Test detailed string representation of task."""
    task = Task(id=1, title="Test task", description="Test description", completed=True)

    detailed_str = task.to_detailed_str()
    assert "1. Test task" in detailed_str
    assert "Status: Completed" in detailed_str
    assert "Description: Test description" in detailed_str

    # Test without description
    task_no_desc = Task(id=2, title="No desc task", completed=False)
    detailed_str_no_desc = task_no_desc.to_detailed_str()
    assert "2. No desc task" in detailed_str_no_desc
    assert "Status: Pending" in detailed_str_no_desc
    # Should not have description line when description is empty


if __name__ == "__main__":
    test_task_creation()
    test_task_creation_defaults()
    test_task_validation()
    test_task_str_representation()
    test_task_detailed_str()
    print("All Task model tests passed!")