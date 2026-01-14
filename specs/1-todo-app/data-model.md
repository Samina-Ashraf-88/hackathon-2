# Data Model: Phase I: In-Memory Python Console Todo Application

## Task Entity

**Definition**: Represents a single todo item with attributes for tracking and management

**Fields**:
- `id`: Integer (unique identifier, auto-generated, positive integer)
- `title`: String (required, non-empty after stripping whitespace)
- `description`: String (optional, can be empty string)
- `completed`: Boolean (default False, indicates completion status)

**Validation Rules**:
- `id` must be a positive integer
- `title` must be provided and not empty after trimming whitespace
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` (completed=False) → `complete` (completed=True) via toggle operation
- `complete` (completed=True) → `incomplete` (completed=False) via toggle operation

## TaskList Collection

**Definition**: In-memory collection of Task entities with CRUD operations

**Attributes**:
- `tasks`: Dictionary mapping task ID (int) to Task objects
- `next_id`: Integer counter for generating unique IDs

**Operations**:
- `add_task(title: str, description: str = "") -> Task`: Creates and stores a new Task
- `get_task(task_id: int) -> Optional[Task]`: Retrieves a specific Task by ID
- `get_all_tasks() -> List[Task]`: Returns all Tasks in insertion order
- `update_task(task_id: int, title: str = None, description: str = None) -> bool`: Updates Task properties
- `delete_task(task_id: int) -> bool`: Removes Task by ID
- `toggle_task_status(task_id: int) -> bool`: Toggles completion status

**Validation Rules**:
- Task IDs must exist for update, delete, and toggle operations
- Title must be provided for add operations
- Duplicate IDs are not allowed

## Relationships
- TaskList contains zero-to-many Task entities
- Each Task belongs to exactly one TaskList instance
- TaskList manages the lifecycle of contained Tasks

## Constraints
- In-memory only: No persistence beyond application lifetime
- Single-user: No concurrency considerations needed
- Sequential IDs: IDs are assigned sequentially starting from 1
- Type safety: All fields maintain consistent types as defined