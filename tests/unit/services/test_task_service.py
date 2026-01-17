"""
Unit tests for the TaskService class.
"""
import sys
import os

# Add src directory to Python path to import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../src/'))

from todo_app.services.task_service import TaskService
from todo_app.models.task import Task


def test_add_task():
    """Test adding a task to the service."""
    service = TaskService()
    task_id = service.add_task("Test task", "Test description")

    assert task_id == 1
    assert len(service.get_all_tasks()) == 1

    task = service.get_all_tasks()[0]
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed == False


def test_add_task_without_description():
    """Test adding a task without a description."""
    service = TaskService()
    task_id = service.add_task("Test task")

    assert task_id == 1
    task = service.get_all_tasks()[0]
    assert task.description == ""


def test_get_task_by_id():
    """Test getting a task by its ID."""
    service = TaskService()
    task_id = service.add_task("Test task")

    task = service.get_task_by_id(task_id)
    assert task is not None
    assert task.id == task_id
    assert task.title == "Test task"


def test_get_nonexistent_task():
    """Test getting a task that doesn't exist."""
    service = TaskService()

    task = service.get_task_by_id(999)
    assert task is None


def test_update_task():
    """Test updating a task."""
    service = TaskService()
    task_id = service.add_task("Old title", "Old description")

    success = service.update_task(task_id, "New title", "New description")

    assert success == True
    updated_task = service.get_task_by_id(task_id)
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_update_task_partial():
    """Test partially updating a task (only title or description)."""
    service = TaskService()
    task_id = service.add_task("Original title", "Original description")

    # Update only the title
    success = service.update_task(task_id, title="Updated title")
    assert success == True

    updated_task = service.get_task_by_id(task_id)
    assert updated_task.title == "Updated title"
    assert updated_task.description == "Original description"  # Should remain unchanged


def test_update_nonexistent_task():
    """Test updating a task that doesn't exist."""
    service = TaskService()

    success = service.update_task(999, "New title")
    assert success == False


def test_delete_task():
    """Test deleting a task."""
    service = TaskService()
    task_id = service.add_task("Test task")

    success = service.delete_task(task_id)
    assert success == True
    assert len(service.get_all_tasks()) == 0


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist."""
    service = TaskService()

    success = service.delete_task(999)
    assert success == False


def test_toggle_task_completion():
    """Test toggling task completion status."""
    service = TaskService()
    task_id = service.add_task("Test task")

    # Initially should be false
    task = service.get_task_by_id(task_id)
    assert task.completed == False

    # Toggle to true
    success = service.toggle_task_completion(task_id)
    assert success == True

    task = service.get_task_by_id(task_id)
    assert task.completed == True

    # Toggle back to false
    success = service.toggle_task_completion(task_id)
    assert success == True

    task = service.get_task_by_id(task_id)
    assert task.completed == False


def test_toggle_nonexistent_task():
    """Test toggling completion status of a task that doesn't exist."""
    service = TaskService()

    success = service.toggle_task_completion(999)
    assert success == False


def test_multiple_tasks():
    """Test adding multiple tasks."""
    service = TaskService()

    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")

    assert id1 == 1
    assert id2 == 2
    assert id3 == 3

    tasks = service.get_all_tasks()
    assert len(tasks) == 3


if __name__ == "__main__":
    test_add_task()
    test_add_task_without_description()
    test_get_task_by_id()
    test_get_nonexistent_task()
    test_update_task()
    test_update_task_partial()
    test_update_nonexistent_task()
    test_delete_task()
    test_delete_nonexistent_task()
    test_toggle_task_completion()
    test_toggle_nonexistent_task()
    test_multiple_tasks()
    print("All TaskService tests passed!")