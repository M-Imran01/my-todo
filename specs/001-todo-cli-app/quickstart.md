# Quickstart Guide: Todo CLI App

## Prerequisites
- Python 3.8 or higher
- No additional dependencies required

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Run the application with: `python src/main.py`

## Usage
1. The application will display a main menu with numbered options
2. Enter the number corresponding to your desired action
3. Follow the prompts for each operation
4. The menu will return after each operation until you select "Exit"

## Available Operations
- Add Task: Creates a new task with title and optional description
- View Tasks: Displays all tasks with ID, title, and completion status
- Update Task: Modifies existing task's title or description
- Delete Task: Removes a task by ID
- Mark Task Complete/Incomplete: Toggles completion status
- Exit: Closes the application

## Example Workflow
1. Start the application with `python src/main.py`
2. Choose "1. Add Task" to create a new task
3. Enter a title like "Buy groceries" and optional description
4. Select "2. View Tasks" to see your task list
5. Choose "5. Mark Task Complete / Incomplete" to toggle completion status
6. Continue managing your tasks as needed
7. Choose "6. Exit" when finished

## Error Handling
- Invalid menu choices will prompt for re-entry
- Invalid task IDs will show error messages
- Empty titles are rejected with validation messages
- The application handles all errors gracefully without crashing