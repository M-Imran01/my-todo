# Phase I Specification — Evolution of Todo (In-Memory Console App)

**Feature Branch**: `001-todo-cli-app`
**Created**: 2026-01-17
**Status**: Draft
**Input**: User description: "Phase I Specification — Evolution of Todo (In-Memory Console App)

## Scope & Constraints
**Phase I** delivers a **single-user, in-memory Python console application**.

### Strict Constraints
- No databases
- No files or persistence
- No authentication
- No web, API, or UI frameworks
- No advanced or intermediate features
- No references to future phases

All behavior must comply with the global `sp.constitution`.

---

## Objective
Provide a basic command-line Todo application that supports core task management during a single runtime session.

---

## Task Data Model

### Task Entity
Each task must contain:
- `id` (integer, unique, auto-incremented)
- `title` (string, required, non-empty)
- `description` (string, optional)
- `completed` (boolean, default: false)

### Constraints
- Task IDs must be unique within the runtime.
- Title cannot be empty or whitespace.
- All tasks exist only in memory.

---

## CLI Interaction Flow

### Main Menu (Looping)
Add Task

View Tasks

Update Task

Delete Task

Mark Task Complete / Incomplete

Exit

yaml
Copy code
- User selects an option by number.
- After each action, control returns to the main menu until exit.

---

## Features & User Stories

### 1. Add Task
**User Story:**
As a user, I want to add a task with a title and optional description so I can track work I need to do.

**Acceptance Criteria:**
- User is prompted for title and description.
- Task is added with a unique ID.
- Task defaults to `completed = false`.
- Confirmation message is shown.

**Error Cases:**
- Empty title → show validation error and retry.

---

### 2. View Task List
**User Story:**
As a user, I want to view all tasks so I can see what I need to do.

**Acceptance Criteria:**
- All tasks are listed with ID, title, and completion status.
- Completed tasks are clearly indicated.

**Error Cases:**
- No tasks exist → show "No tasks available".

---

### 3. Update Task
**User Story:**
As a user, I want to update a task's title or description so I can correct or refine it.

**Acceptance Criteria:**
- User provides a task ID.
- User can update title and/or description.
- Updated values are saved in memory.
- Confirmation message is shown.

**Error Cases:**
- Invalid or non-existent ID → show error.
- Empty title → reject update.

---

### 4. Delete Task
**User Story:**
As a user, I want to delete a task so I can remove items I no longer need.

**Acceptance Criteria:**
- User provides a task ID.
- Task is removed from memory.
- Confirmation message is shown.

**Error Cases:**
- Invalid or non-existent ID → show error.

---

### 5. Mark Task Complete / Incomplete
**User Story:**
As a user, I want to mark a task as complete or incomplete to track progress.

**Acceptance Criteria:**
- User provides a task ID.
- Task completion status toggles.
- Updated status is shown.

**Error Cases:**
- Invalid or non-existent ID → show error.

---

## Out of Scope
- Persistence across runs
- Multiple users
- Search, filters, priorities, tags
- Dates, reminders, or recurring tasks
- Any web or API behavior

---
"

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.

  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - Add and View Tasks (Priority: P1)

As a user, I want to add tasks and view them so I can track what I need to do.

**Why this priority**: This is the core functionality of a todo app - without being able to add and view tasks, the app has no value.

**Independent Test**: Can be fully tested by adding a task and viewing the task list, delivering the essential todo functionality.

**Acceptance Scenarios**:

1. **Given** I am at the main menu, **When** I select "Add Task" and provide a title, **Then** the task is added with a unique ID and shown as incomplete in the task list
2. **Given** I have added tasks, **When** I select "View Tasks", **Then** all tasks are displayed with their ID, title, and completion status

---

### User Story 2 - Update and Delete Tasks (Priority: P2)

As a user, I want to update or delete tasks so I can manage my todo list effectively.

**Why this priority**: After basic add/view functionality, users need to be able to modify or remove tasks as circumstances change.

**Independent Test**: Can be tested by updating a task's title/description or deleting a task from the list.

**Acceptance Scenarios**:

1. **Given** I have a task in the list, **When** I select "Update Task" and provide a valid ID with new information, **Then** the task is updated in memory
2. **Given** I have a task in the list, **When** I select "Delete Task" and provide a valid ID, **Then** the task is removed from memory

---

### User Story 3 - Mark Tasks Complete/Incomplete (Priority: P3)

As a user, I want to mark tasks as complete or incomplete so I can track my progress.

**Why this priority**: Essential for tracking progress and organizing tasks, but secondary to basic CRUD operations.

**Independent Test**: Can be tested by marking a task as complete/incomplete and verifying the status updates.

**Acceptance Scenarios**:

1. **Given** I have an incomplete task, **When** I select "Mark Task Complete" and provide a valid ID, **Then** the task's status changes to completed
2. **Given** I have a completed task, **When** I select "Mark Task Complete" and provide a valid ID, **Then** the task's status changes to incomplete

---

### Edge Cases

- What happens when a user enters an invalid task ID for update/delete/mark complete operations?
- How does the system handle empty titles when adding or updating tasks?
- What happens when the user tries to view tasks when no tasks exist?
- How does the system handle extremely long titles or descriptions?

## Requirements *(mandatory)*

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right functional requirements.
-->

### Functional Requirements

- **FR-001**: System MUST provide a command-line interface with a main menu allowing users to select operations
- **FR-002**: System MUST allow users to add tasks with a unique integer ID, title (required, non-empty), optional description, and completed status (default: false)
- **FR-003**: System MUST allow users to view all tasks with their ID, title, and completion status clearly indicated
- **FR-004**: System MUST allow users to update existing tasks' title and/or description with validation to prevent empty titles
- **FR-005**: System MUST allow users to delete tasks by their unique ID
- **FR-006**: System MUST allow users to toggle task completion status by their unique ID
- **FR-007**: System MUST validate that task titles are not empty or whitespace when adding or updating
- **FR-008**: System MUST provide appropriate error messages when invalid task IDs are provided
- **FR-009**: System MUST return to the main menu after each operation until the user selects "Exit"
- **FR-010**: System MUST comply with the global `sp.constitution` for all behaviors

### Key Entities *(include if feature involves data)*

- **Task**: Represents a todo item with id (integer, unique, auto-incremented), title (string, required, non-empty), description (string, optional), completed (boolean, default: false)
- **Task List**: In-memory collection of Task entities with unique IDs within the runtime session

## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: Users can successfully add, view, update, delete, and mark tasks complete/incomplete during a single runtime session
- **SC-002**: All five core operations (Add, View, Update, Delete, Mark Complete) complete in under 2 seconds each
- **SC-003**: 100% of validation requirements are met (no empty titles, proper error handling for invalid IDs)
- **SC-004**: Users can complete the full task management workflow without crashes or unexpected behavior
- **SC-005**: All user interactions follow the specified CLI flow with clear menu options and feedback messages