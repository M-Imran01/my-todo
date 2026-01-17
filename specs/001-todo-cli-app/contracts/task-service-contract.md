# API Contracts: Todo CLI App

## Task Service Interface

### Methods

#### `add_task(title: str, description: str = "") -> int`
- **Purpose**: Adds a new task to the in-memory collection
- **Parameters**:
  - `title`: Required string, non-empty
  - `description`: Optional string
- **Returns**: Integer ID of the newly created task
- **Behavior**: Creates task with unique auto-incremented ID, sets completed to False
- **Validation**: Rejects empty or whitespace-only titles

#### `get_all_tasks() -> List[Task]`
- **Purpose**: Retrieves all tasks in the collection
- **Returns**: List of Task objects
- **Behavior**: Returns all tasks with their ID, title, description, and completion status

#### `get_task_by_id(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieves a specific task by its ID
- **Parameters**: `task_id`: Integer ID of the task
- **Returns**: Task object if found, None if not found
- **Behavior**: Looks up task in the collection by ID

#### `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Purpose**: Updates an existing task's properties
- **Parameters**:
  - `task_id`: Integer ID of the task to update
  - `title`: Optional new title (if provided)
  - `description`: Optional new description (if provided)
- **Returns**: True if update successful, False if task not found
- **Validation**: If title is provided, rejects empty or whitespace-only titles

#### `delete_task(task_id: int) -> bool`
- **Purpose**: Removes a task from the collection
- **Parameters**: `task_id`: Integer ID of the task to delete
- **Returns**: True if deletion successful, False if task not found
- **Behavior**: Removes the task from the collection permanently

#### `toggle_task_completion(task_id: int) -> bool`
- **Purpose**: Toggles the completion status of a task
- **Parameters**: `task_id`: Integer ID of the task to update
- **Returns**: True if toggle successful, False if task not found
- **Behavior**: Changes completed status from True to False or False to True