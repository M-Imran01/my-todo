# Data Model: Todo CLI App

## Task Entity

**Fields:**
- `id`: integer, unique, auto-incremented
- `title`: string, required, non-empty
- `description`: string, optional
- `completed`: boolean, default: false

**Validation Rules:**
- `id` must be unique within the runtime session
- `title` cannot be empty or whitespace
- `completed` defaults to False when creating new tasks

**State Transitions:**
- `completed` can transition from `false` to `true` (mark complete)
- `completed` can transition from `true` to `false` (mark incomplete)

## Task List Collection

**Structure:**
- In-memory list of Task entities
- Maintains uniqueness of IDs within the session
- No persistence beyond runtime

**Operations:**
- Add: Creates new task with next available ID
- Retrieve: Find by ID
- Update: Modify existing task by ID
- Delete: Remove by ID
- List: Return all tasks