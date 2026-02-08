# Data Model: Secure JWT-Authenticated API Backend

**Feature**: 1-backend-jwt-api
**Created**: 2026-02-06

## Entity Definitions

### Task
**Description**: Represents a user's to-do item that can be created, updated, and marked as completed.

**Fields**:
- **id**: Integer
  - Type: Primary Key, Auto-increment
  - Constraints: Not null, Unique
  - Purpose: Unique identifier for the task
- **user_id**: String
  - Type: Foreign Key (references User.id)
  - Constraints: Not null, Indexed
  - Purpose: Links task to the user who owns it
- **title**: String
  - Type: Variable character
  - Constraints: Length 1-200 characters, Not null
  - Purpose: Title of the task
- **description**: String
  - Type: Text (optional)
  - Constraints: Length 0-1000 characters, Nullable
  - Purpose: Optional detailed description of the task
- **completed**: Boolean
  - Type: Boolean
  - Constraints: Default False
  - Purpose: Indicates whether the task is completed
- **created_at**: DateTime
  - Type: Timestamp
  - Constraints: Auto-generated on creation
  - Purpose: Records when the task was created
- **updated_at**: DateTime
  - Type: Timestamp
  - Constraints: Auto-updated on modification
  - Purpose: Records when the task was last updated

**Indexes**:
- Composite index on (user_id, completed) for efficient filtering by user and completion status
- Index on created_at for chronological ordering

**Validation Rules**:
- Title must be between 1 and 200 characters
- Description must be between 0 and 1000 characters (if provided)
- user_id must reference an existing User record
- completed defaults to False on creation

### User (Managed by Better Auth)
**Description**: Represents an authenticated user account managed by Better Auth.

**Fields**:
- **id**: String
  - Type: UUID
  - Constraints: Primary Key, Not null, Unique
  - Purpose: Unique identifier for the user
- **email**: String
  - Type: Variable character
  - Constraints: Not null, Unique, Indexed
  - Purpose: User's email address for identification
- **name**: String
  - Type: Variable character
  - Constraints: Nullable
  - Purpose: User's display name
- **created_at**: DateTime
  - Type: Timestamp
  - Constraints: Auto-generated on account creation
  - Purpose: Records when the user account was created

**Indexes**:
- Index on email for efficient authentication lookups

## Relationships

### Task to User
- **Relationship**: Many-to-One
- **Description**: Multiple tasks can be owned by a single user
- **Constraint**: Task.user_id must reference a valid User.id
- **Behavior**: When a user is deleted, their tasks should also be deleted (referential integrity)

## State Transitions

### Task Completion States
- **Initial State**: completed = False
- **Transition**: User marks task as completed
- **Result**: completed = True
- **Reverse Transition**: User marks task as incomplete
- **Result**: completed = False

## Business Logic Constraints

1. **Ownership Verification**: A task can only be accessed/modified by the user whose user_id matches the task's user_id
2. **Immutable Ownership**: Once a task is created, its user_id cannot be changed
3. **Creation Requirements**: A task must have a valid user_id and a non-empty title upon creation
4. **Deletion Impact**: Deleting a user will cascade-delete all their tasks

## Database Schema

```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_completed (user_id, completed),
    INDEX idx_created_at (created_at)
);
```

## Access Patterns

1. **User's Task List**: Query by user_id for retrieving all tasks for a specific user
2. **Filtered Lists**: Query by user_id and completed status for showing pending/completed tasks
3. **Single Task Access**: Query by user_id and task id for accessing specific task
4. **Chronological Ordering**: Order by created_at for time-based lists