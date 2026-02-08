# API Contracts: Frontend Todo Application

## Overview
This document defines the contract between the frontend application and the backend API for the todo application. All endpoints require JWT authentication in the Authorization header.

## Authentication
All endpoints require a valid JWT token issued by Better Auth to be included in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

## API Endpoints

### Task Management

#### GET /api/{userId}/tasks
Retrieve all tasks for the specified user.

**Headers:**
- Authorization: Bearer <jwt_token>

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)

**Query Parameters:**
- status (optional): "all", "pending", "completed" (default: "all")
- sort (optional): "created", "title", "due_date" (default: "created")

**Responses:**
- 200: Successful response with task list
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId doesn't match JWT user ID)
- 500: Internal server error

**Response Schema:**
```json
{
  "tasks": [
    {
      "taskId": "string or number",
      "title": "string, 1-200 chars",
      "description": "string or null, 0-1000 chars",
      "completed": "boolean",
      "createdAt": "ISO date string",
      "userId": "string"
    }
  ]
}
```

#### POST /api/{userId}/tasks
Create a new task for the specified user.

**Headers:**
- Authorization: Bearer <jwt_token>
- Content-Type: application/json

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)

**Request Body:**
```json
{
  "title": "string, 1-200 chars",
  "description": "string, 0-1000 chars (optional)"
}
```

**Responses:**
- 201: Task created successfully
- 400: Bad request (validation errors)
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId doesn't match JWT user ID)
- 422: Validation error (invalid request data)
- 500: Internal server error

**Response Schema:**
```json
{
  "taskId": "string or number",
  "title": "string",
  "description": "string or null",
  "completed": false,
  "createdAt": "ISO date string",
  "userId": "string"
}
```

#### GET /api/{userId}/tasks/{taskId}
Retrieve a specific task by ID.

**Headers:**
- Authorization: Bearer <jwt_token>

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)
- taskId: The ID of the task to retrieve

**Responses:**
- 200: Successful response with task data
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId or task doesn't belong to authenticated user)
- 404: Task not found
- 500: Internal server error

**Response Schema:**
```json
{
  "taskId": "string or number",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "createdAt": "ISO date string",
  "userId": "string"
}
```

#### PUT /api/{userId}/tasks/{taskId}
Update an existing task.

**Headers:**
- Authorization: Bearer <jwt_token>
- Content-Type: application/json

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)
- taskId: The ID of the task to update

**Request Body:**
```json
{
  "title": "string, 1-200 chars (optional)",
  "description": "string, 0-1000 chars (optional)"
}
```

**Responses:**
- 200: Task updated successfully
- 400: Bad request (validation errors)
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId or task doesn't belong to authenticated user)
- 404: Task not found
- 422: Validation error (invalid request data)
- 500: Internal server error

**Response Schema:**
```json
{
  "taskId": "string or number",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "createdAt": "ISO date string",
  "updatedAt": "ISO date string",
  "userId": "string"
}
```

#### DELETE /api/{userId}/tasks/{taskId}
Delete a specific task.

**Headers:**
- Authorization: Bearer <jwt_token>

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)
- taskId: The ID of the task to delete

**Responses:**
- 204: Task deleted successfully
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId or task doesn't belong to authenticated user)
- 404: Task not found
- 500: Internal server error

#### PATCH /api/{userId}/tasks/{taskId}/complete
Toggle the completion status of a task.

**Headers:**
- Authorization: Bearer <jwt_token>

**Path Parameters:**
- userId: The ID of the authenticated user (must match JWT user ID)
- taskId: The ID of the task to update

**Request Body:**
```json
{
  "completed": "boolean (optional, will toggle if not provided)"
}
```

**Responses:**
- 200: Task completion status updated successfully
- 401: Unauthorized (invalid or missing token)
- 403: Forbidden (userId or task doesn't belong to authenticated user)
- 404: Task not found
- 500: Internal server error

**Response Schema:**
```json
{
  "taskId": "string or number",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "createdAt": "ISO date string",
  "updatedAt": "ISO date string",
  "userId": "string"
}
```

### Authentication (Handled by Better Auth)

#### Session Validation
The frontend will rely on Better Auth's session validation for authentication state. No direct API calls to authentication endpoints are needed for JWT validation.

## Error Responses

All error responses follow a consistent format:

```json
{
  "error": "Error code or category",
  "message": "Human-readable error message",
  "statusCode": "HTTP status code"
}
```

## Common Error Codes

- 400: Bad Request - Invalid request format or validation errors
- 401: Unauthorized - Missing or invalid authentication token
- 403: Forbidden - Insufficient permissions to access resource
- 404: Not Found - Requested resource does not exist
- 422: Unprocessable Entity - Validation errors in request data
- 500: Internal Server Error - Unexpected server error

## Security Requirements

1. All requests must include a valid JWT token in the Authorization header
2. User ID in the path must match the user ID in the JWT token
3. Users can only access their own tasks
4. All sensitive data must be transmitted over HTTPS
5. JWT tokens must be securely stored on the client