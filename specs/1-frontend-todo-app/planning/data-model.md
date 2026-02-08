# Data Model: Frontend Todo Application

## Task Entity

### Attributes
- **taskId** (string/number)
  - Type: string or number (assigned by backend)
  - Description: Unique identifier for the task
  - Constraints: Non-null, unique per user

- **title** (string)
  - Type: string
  - Description: Required title of the task
  - Constraints: 1-200 characters, required field
  - Validation: Min 1 character, max 200 characters

- **description** (string)
  - Type: string | null
  - Description: Optional detailed description of the task
  - Constraints: 0-1000 characters, nullable
  - Validation: Max 1000 characters if provided

- **completed** (boolean)
  - Type: boolean
  - Description: Completion status of the task
  - Default Value: false
  - Constraints: True for completed, false for pending

- **createdAt** (Date/string)
  - Type: string (ISO date format) or Date object
  - Description: Timestamp when task was created
  - Constraints: Automatically set by backend

- **userId** (string)
  - Type: string
  - Description: ID of the user who owns the task
  - Constraints: Foreign key to user entity, validated against JWT token

### Validation Rules
1. Title must be between 1-200 characters
2. Description must be between 0-1000 characters (if provided)
3. completed field must be boolean
4. userId must match authenticated user's ID from JWT token
5. Task cannot be accessed if userId doesn't match authenticated user

### State Transitions
- Pending → Completed: When user marks task as complete
- Completed → Pending: When user marks task as incomplete

## User Entity (Managed by Better Auth)

### Attributes
- **id** (string)
  - Type: string
  - Description: Unique user identifier from Better Auth
  - Constraints: Non-null, globally unique

- **email** (string)
  - Type: string
  - Description: User's email address
  - Constraints: Valid email format, unique

- **name** (string)
  - Type: string
  - Description: User's display name
  - Constraints: Nullable, max length 100 characters

- **isLoggedIn** (boolean)
  - Type: boolean
  - Description: Current authentication status
  - Computed: Derived from JWT token validity

### Relationships
- One user → Many tasks
- Foreign key: tasks.userId → users.id

## API Request/Response Objects

### Task Creation Request
```typescript
{
  title: string,        // Required, 1-200 chars
  description?: string  // Optional, 0-1000 chars
}
```

### Task Response Object
```typescript
{
  taskId: string | number,
  title: string,
  description: string | null,
  completed: boolean,
  createdAt: string,  // ISO date format
  userId: string
}
```

### Task Update Request
```typescript
{
  title?: string,        // Optional, if provided: 1-200 chars
  description?: string   // Optional, if provided: 0-1000 chars
}
```

### Task List Response
```typescript
{
  tasks: TaskResponseObject[]
}
```

### Error Response
```typescript
{
  error: string,
  message: string,
  statusCode: number
}
```

## Filtering Parameters

### Get Tasks Query Parameters
- **status** (string): "all" | "pending" | "completed" (default: "all")
- **sort** (string): "created" | "title" | "due_date" (default: "created")

### Validation for Query Parameters
- status: Must be one of the allowed values
- sort: Must be one of the allowed values

## Data Flow Patterns

### Read Operations
1. Client requests tasks for authenticated user
2. API validates JWT token and extracts userId
3. API returns only tasks where task.userId matches authenticated userId
4. Client displays tasks in UI

### Write Operations
1. Client sends request with task data and JWT token
2. API validates JWT token and extracts userId
3. API associates incoming data with authenticated userId
4. API stores data with userId association
5. API returns confirmation/response

### Security Validation
For every task operation:
1. Validate JWT token presence and validity
2. Extract userId from JWT token
3. Compare requested userId with JWT userId
4. Allow operation only if they match
5. In case of mismatch, return 403 Forbidden