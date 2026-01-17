"""
Basic integration test for the Todo CLI application.

This test verifies that the core functionality works as expected.
"""
import sys
import os

# Add src directory to Python path to import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src'))

from todo_app.services.task_service import TaskService
from todo_app.models.task import Task


def test_basic_workflow():
    """Test the basic workflow of the todo application."""
    # Create a task service instance
    service = TaskService()

    # Test adding a task
    task_id = service.add_task("Test task", "This is a test description")
    assert task_id == 1, f"Expected task ID 1, got {task_id}"

    # Verify the task was added
    tasks = service.get_all_tasks()
    assert len(tasks) == 1, f"Expected 1 task, got {len(tasks)}"

    task = tasks[0]
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "This is a test description"
    assert task.completed == False

    # Test updating the task
    success = service.update_task(task_id, "Updated test task", "Updated description")
    assert success == True

    # Verify the task was updated
    updated_task = service.get_task_by_id(task_id)
    assert updated_task.title == "Updated test task"
    assert updated_task.description == "Updated description"

    # Test toggling completion status
    initial_status = updated_task.completed
    success = service.toggle_task_completion(task_id)
    assert success == True

    toggled_task = service.get_task_by_id(task_id)
    assert toggled_task.completed != initial_status

    # Test deleting the task
    success = service.delete_task(task_id)
    assert success == True

    # Verify the task was deleted
    tasks_after_delete = service.get_all_tasks()
    assert len(tasks_after_delete) == 0

    print("All tests passed!")


if __name__ == "__main__":
    test_basic_workflow()