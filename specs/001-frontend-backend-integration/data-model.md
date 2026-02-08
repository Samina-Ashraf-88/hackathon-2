# Data Model: Frontend-Backend Integration

**Feature**: 001-frontend-backend-integration
**Date**: 2026-02-08
**Phase**: 1 (Design & Contracts)

## Overview

This document describes the data entities and their relationships for the frontend-backend integration feature. The data model is already implemented in the backend (`backend/models.py`) and has corresponding Pydantic schemas (`backend/schemas.py`) for API validation. This document serves as reference documentation for the integration work.

---

## Entities

### Task

Represents a user's to-do item with title, description, and completion status.

**Database Table**: `task`

**Fields**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | Integer | Primary Key, Auto-increment | Unique identifier for the task |
| `user_id` | String | Foreign Key (User.id), Indexed, Required | Owner of the task |
| `title` | String | Required, Length 1-200 characters | Task title/summary |
| `description` | String | Optional, Max 1000 characters | Detailed task description |
| `completed` | Boolean | Required, Default: false | Completion status |
| `created_at` | DateTime | Auto-generated (UTC) | Timestamp when task was created |
| `updated_at` | DateTime | Auto-generated (UTC), Updated on modify | Timestamp of last modification |

**Validation Rules**:
- Title must be 1-200 characters (enforced in model and schema)
- Description limited to 1000 characters maximum
- `user_id` must reference a valid User
- `completed` defaults to false for new tasks
- Timestamps are auto-managed by the database

**Relationships**:
- **Belongs To**: User (via `user_id` foreign key)
- **Access Pattern**: Users can only access their own tasks (enforced via JWT `user_id` claim)

---

### User

Represents an authenticated user who owns tasks.

**Database Table**: `user`

**Fields**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | String (UUID) | Primary Key, Auto-generated | Unique identifier for the user |
| `email` | String | Required, Unique, Indexed | User's email address |
| `name` | String | Optional | User's display name |
| `created_at` | DateTime | Auto-generated (UTC) | Timestamp when user was created |

**Validation Rules**:
- Email must be unique across all users
- Email should be validated for correct format (handled by auth system)
- `id` is auto-generated as UUID v4
- `created_at` is auto-set on user creation

**Relationships**:
- **Has Many**: Tasks (one user can have multiple tasks)
- **Auth**: User identity verified via JWT token containing `user_id`

---

## API Schemas (Pydantic)

The backend uses Pydantic models for request/response validation:

### TaskCreate (Request)

Used for creating new tasks via `POST /api/{user_id}/tasks`.

**Fields**:
- `title`: string (required, 1-200 chars)
- `description`: string (optional, max 1000 chars)

**Frontend Usage**:
```typescript
interface TaskCreatePayload {
  title: string;
  description?: string;
}
```

---

### TaskUpdate (Request)

Used for updating existing tasks via `PUT /api/{user_id}/tasks/{task_id}`.

**Fields**:
- `title`: string (optional, 1-200 chars if provided)
- `description`: string (optional, max 1000 chars if provided)
- `completed`: boolean (optional)

**Frontend Usage**:
```typescript
interface TaskUpdatePayload {
  title?: string;
  description?: string;
  completed?: boolean;
}
```

**Note**: All fields are optional - only provided fields will be updated.

---

### TaskResponse (Response)

Returned by all task endpoints (GET, POST, PUT, PATCH).

**Fields**:
- `id`: number
- `user_id`: string
- `title`: string
- `description`: string | null
- `completed`: boolean
- `created_at`: ISO 8601 datetime string
- `updated_at`: ISO 8601 datetime string

**Frontend Usage**:
```typescript
interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string; // ISO 8601
  updated_at: string; // ISO 8601
}
```

---

### TokenData (Internal)

Used internally by backend for JWT token payload.

**Fields**:
- `user_id`: string (extracted from JWT)
- `expires_at`: datetime (token expiration)

**Frontend Note**: Frontend doesn't need this schema - JWT tokens are opaque strings handled by the ApiClient.

---

## Data Flow

### Task Creation Flow

1. **Frontend** → User fills form with title and optional description
2. **Frontend** → Validates inputs client-side (title length, etc.)
3. **Frontend** → Calls `api.createTask(userId, { title, description })`
4. **Frontend** → ApiClient adds JWT token to Authorization header
5. **Backend** → Receives POST request at `/api/{user_id}/tasks`
6. **Backend** → Validates JWT token and extracts `user_id`
7. **Backend** → Verifies JWT `user_id` matches path `user_id`
8. **Backend** → Validates request body against TaskCreate schema
9. **Backend** → Creates Task record in database with auto-generated `id`, `created_at`, `updated_at`
10. **Backend** → Returns TaskResponse with complete task data
11. **Frontend** → Receives task object and updates UI

### Task Retrieval Flow

1. **Frontend** → User navigates to dashboard
2. **Frontend** → Calls `api.getTasks(userId, { status, sort })`
3. **Frontend** → ApiClient adds JWT token to Authorization header
4. **Backend** → Receives GET request at `/api/{user_id}/tasks?status={}&sort={}`
5. **Backend** → Validates JWT token and extracts `user_id`
6. **Backend** → Verifies JWT `user_id` matches path `user_id`
7. **Backend** → Queries database for tasks where `user_id` = JWT user
8. **Backend** → Applies status filter and sorting
9. **Backend** → Returns array of TaskResponse objects
10. **Frontend** → Receives task array and renders in dashboard

### Task Update Flow

1. **Frontend** → User edits task title/description or toggles completion
2. **Frontend** → Validates inputs client-side
3. **Frontend** → Calls `api.updateTask(userId, taskId, { title?, description?, completed? })`
4. **Frontend** → ApiClient adds JWT token to Authorization header
5. **Backend** → Receives PUT request at `/api/{user_id}/tasks/{task_id}`
6. **Backend** → Validates JWT token and extracts `user_id`
7. **Backend** → Verifies JWT `user_id` matches path `user_id`
8. **Backend** → Fetches task from database
9. **Backend** → Verifies task belongs to the authenticated user
10. **Backend** → Updates provided fields, sets `updated_at` to current time
11. **Backend** → Returns updated TaskResponse
12. **Frontend** → Receives updated task and updates UI

### Task Deletion Flow

1. **Frontend** → User clicks delete button
2. **Frontend** → Calls `api.deleteTask(userId, taskId)`
3. **Frontend** → ApiClient adds JWT token to Authorization header
4. **Backend** → Receives DELETE request at `/api/{user_id}/tasks/{task_id}`
5. **Backend** → Validates JWT token and extracts `user_id`
6. **Backend** → Verifies JWT `user_id` matches path `user_id`
7. **Backend** → Fetches task from database
8. **Backend** → Verifies task belongs to the authenticated user
9. **Backend** → Deletes task from database
10. **Backend** → Returns 204 No Content
11. **Frontend** → Removes task from UI

---

## State Transitions

### Task Lifecycle

```
[New Task Form]
    |
    | POST /api/{user_id}/tasks
    v
[Task Created] (completed: false)
    |
    | PATCH /api/{user_id}/tasks/{task_id}/complete
    v
[Task Completed] (completed: true)
    |
    | PATCH /api/{user_id}/tasks/{task_id}/complete (toggle)
    v
[Task Incomplete] (completed: false)
    |
    | DELETE /api/{user_id}/tasks/{task_id}
    v
[Task Deleted]
```

**State Rules**:
- Tasks start in incomplete state (`completed: false`)
- Completion status can be toggled multiple times
- Deleted tasks cannot be recovered (permanent deletion)
- All state changes update `updated_at` timestamp

---

## Security & Isolation

### User Isolation Enforcement

**Backend Enforcement Points**:
1. **JWT Validation**: All protected endpoints require valid JWT token
2. **User ID Extraction**: `user_id` extracted from JWT token claims
3. **Path Parameter Verification**: JWT `user_id` must match path `{user_id}` parameter
4. **Database Query Filtering**: Tasks filtered by `user_id` from JWT (not path)
5. **Ownership Verification**: For single-task operations, verify task belongs to user

**Example Backend Code Pattern**:
```python
@router.get("/{user_id}/tasks")
def get_tasks(
    user_id: str,  # From path
    current_user_id: str = Depends(get_current_user_id),  # From JWT
    session: Session = Depends(get_session)
):
    # Verify path user_id matches JWT user_id
    verify_user_access(current_user_id, user_id)

    # Query using JWT user_id (not path parameter)
    query = select(Task).where(Task.user_id == current_user_id)
    tasks = session.exec(query).all()
    return tasks
```

**Frontend Responsibilities**:
- Include JWT token in all API requests
- Use authenticated user's ID in API paths
- Handle 401 Unauthorized (redirect to login)
- Handle 403 Forbidden (show access denied message)

---

## Database Schema

### SQLite Schema (Auto-generated by SQLModel)

```sql
CREATE TABLE user (
    id VARCHAR NOT NULL,
    email VARCHAR NOT NULL,
    name VARCHAR,
    created_at DATETIME,
    PRIMARY KEY (id),
    UNIQUE (email)
);

CREATE UNIQUE INDEX ix_user_email ON user (email);

CREATE TABLE task (
    id INTEGER NOT NULL,
    user_id VARCHAR NOT NULL,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000),
    completed BOOLEAN NOT NULL,
    created_at DATETIME,
    updated_at DATETIME NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY(user_id) REFERENCES user (id)
);

CREATE INDEX ix_task_user_id ON task (user_id);
```

**Indexes**:
- `user.email` (unique index) - Fast lookup by email for auth
- `task.user_id` (index) - Fast filtering of tasks by user
- `task.id` (primary key) - Fast single-task lookups

---

## Frontend Type Definitions

**File**: `frontend/types/index.ts`

```typescript
// Task entity (matches backend TaskResponse schema)
export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string; // ISO 8601 datetime
  updated_at: string; // ISO 8601 datetime
}

// User entity (subset - full user not exposed to frontend)
export interface User {
  id: string;
  email: string;
  name: string;
}

// API request payloads
export interface TaskCreatePayload {
  title: string;
  description?: string;
}

export interface TaskUpdatePayload {
  title?: string;
  description?: string;
  completed?: boolean;
}

// API query parameters
export interface TaskQueryParams {
  status?: 'all' | 'pending' | 'completed';
  sort?: 'created' | 'title';
}
```

---

## Summary

The data model is already implemented and stable. This integration feature does not modify the data model - it focuses on connecting the frontend to the existing backend API. All validation rules, relationships, and security constraints are already in place and will be leveraged during integration.

**Key Integration Points**:
- Frontend types must match backend schemas exactly
- Date/time values exchanged as ISO 8601 strings
- All operations require JWT authentication
- User isolation enforced at multiple levels
- Task ownership verified before any modification
