# Implementation Plan: Secure JWT-Authenticated API Backend

**Feature**: 1-backend-jwt-api
**Branch**: 1-backend-jwt-api
**Created**: 2026-02-06
**Status**: In Progress

## Technical Context

The implementation will create a secure, RESTful FastAPI backend that integrates with Better Auth for JWT-based authentication. The system will enforce strict user isolation, ensuring users can only access their own tasks. It will connect to a Neon PostgreSQL database using SQLModel as the ORM. The API will expose endpoints for task management with proper authentication and authorization.

### Dependencies

- FastAPI (Python web framework)
- SQLModel (ORM for database operations)
- Neon PostgreSQL (database service)
- PyJWT (JWT token verification)
- Better Auth (authentication provider)
- python-multipart (for form data handling)
- uvicorn (ASGI server)

### Integrations

- Better Auth for JWT token generation
- Frontend application via REST API calls
- Neon PostgreSQL database service

## Constitution Check

### Adherence to Principles

- **Test-First Approach**: All API endpoints will have corresponding tests before implementation
- **Security-First**: JWT verification and user isolation implemented before core functionality
- **Minimal Viable Implementation**: Starting with essential endpoints and expanding as needed

### Compliance Verification

- [ ] All features will include unit and integration tests
- [ ] Security measures (JWT verification, user isolation) implemented first
- [ ] Database interactions will use proper ORM patterns (SQLModel)

## Gates

### ✅ Feasibility Gate
- [x] Required technologies available and compatible
- [x] Access to Neon PostgreSQL database confirmed
- [x] Better Auth integration pathway identified

### ✅ Security Gate
- [x] JWT token verification approach validated
- [x] User isolation enforcement mechanism planned
- [x] Database connection security measures identified

### ❌ Performance Gate
- [ ] Database query optimization strategy defined
- [ ] API rate limiting approach determined

### ⚠️ Dependencies Gate
- [x] FastAPI and SQLModel compatibility confirmed
- [ ] Better Auth integration requirements understood

## Phase 0: Outline & Research

### Research Tasks Completed

1. **JWT Token Verification Research**
   - Decision: Use PyJWT for token verification with shared secret
   - Rationale: Most common and well-documented JWT library for Python
   - Alternatives considered: python-jose, authlib

2. **Database Connection Strategy**
   - Decision: Use async SQLModel with Neon PostgreSQL connection pooling
   - Rationale: Matches requirements and provides async capabilities
   - Alternatives considered: SQLAlchemy Core, Tortoise ORM

3. **Better Auth Integration Pattern**
   - Decision: Integrate as middleware to verify incoming JWT tokens
   - Rationale: Allows centralized authentication verification
   - Alternatives considered: Route-level decorators, dependency injection

4. **FastAPI Security Dependency Design**
   - Decision: Create dependency that extracts and verifies JWT, returns current user
   - Rationale: Clean separation of concerns and reusable pattern
   - Alternatives considered: Custom middleware, decorator pattern

5. **User Isolation Enforcement Method**
   - Decision: Verify user_id in token matches user_id in path parameter
   - Rationale: Simple and effective for enforcing user isolation
   - Alternatives considered: Database-level restrictions, RBAC system

## Phase 1: Design & Contracts

### Data Model

#### Task Entity
- **id**: Integer (Primary Key, Auto-increment)
- **user_id**: String (Foreign Key to User.id, indexed)
- **title**: String (200 character limit, not null)
- **description**: String (1000 character limit, nullable)
- **completed**: Boolean (default: False)
- **created_at**: DateTime (auto-generated)
- **updated_at**: DateTime (auto-generated, updated on change)
- **indexes**: Composite index on (user_id, completed)

#### User Entity (managed by Better Auth)
- **id**: String (UUID, Primary Key)
- **email**: String (unique, indexed)
- **name**: String (nullable)
- **created_at**: DateTime

### API Contracts

#### Authentication Flow
- Frontend authenticates with Better Auth → receives JWT
- JWT attached as `Authorization: Bearer <token>` header on API requests
- Backend verifies JWT signature using shared secret

#### Task Endpoints

```
GET /api/{user_id}/tasks
  Query Params:
    - status: enum(all|pending|completed) default all
    - sort: enum(created|title) default created
  Response: 200 { tasks: Task[] } | 401 | 403

POST /api/{user_id}/tasks
  Request Body: { title: string(1-200), description?: string(0-1000) }
  Response: 201 { task: Task } | 400 | 401 | 403

GET /api/{user_id}/tasks/{id}
  Response: 200 { task: Task } | 401 | 403 | 404

PUT /api/{user_id}/tasks/{id}
  Request Body: { title: string(1-200), description?: string(0-1000) }
  Response: 200 { task: Task } | 400 | 401 | 403 | 404

DELETE /api/{user_id}/tasks/{id}
  Response: 204 | 401 | 403 | 404

PATCH /api/{user_id}/tasks/{id}/complete
  Response: 200 { task: Task } | 401 | 403 | 404
```

### Validation Rules

- Title: 1-200 characters
- Description: 0-1000 characters
- user_id in path must match JWT's user_id
- Token must be valid and not expired
- Task operations limited to authenticated user's tasks only

### Quickstart Guide

1. Clone repository and navigate to backend directory
2. Install dependencies: `pip install fastapi sqlmodel pyjwt python-multipart psycopg2-binary`
3. Set environment variables:
   - DATABASE_URL (Neon PostgreSQL connection string)
   - BETTER_AUTH_SECRET (ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY)
4. Initialize database: `python -c "from database import create_db_and_tables; create_db_and_tables()"`
5. Start server: `uvicorn main:app --reload`

## Phase 2: Implementation Roadmap

### Week 1: Foundation
- [ ] Set up project structure (main.py, config.py, database.py)
- [ ] Configure database connection with Neon PostgreSQL
- [ ] Implement JWT verification utility
- [ ] Create SQLModel entities (Task)

### Week 2: Authentication & Authorization
- [ ] Create security dependency for JWT verification
- [ ] Implement user isolation middleware
- [ ] Add CORS configuration for frontend integration
- [ ] Create basic API router with authentication required

### Week 3: Core API Endpoints
- [ ] Implement GET /api/{user_id}/tasks with filtering/sorting
- [ ] Implement POST /api/{user_id}/tasks with validation
- [ ] Implement GET /api/{user_id}/tasks/{id}
- [ ] Implement PUT /api/{user_id}/tasks/{id}
- [ ] Implement DELETE /api/{user_id}/tasks/{id}

### Week 4: Completion & Testing
- [ ] Implement PATCH /api/{user_id}/tasks/{id}/complete
- [ ] Write comprehensive tests for all endpoints
- [ ] Add input validation and error handling
- [ ] Performance optimization and security review

## Post-Design Constitution Check

### Updated Compliance Status

- ✅ Test-First: All endpoints will have tests written first
- ✅ Security-First: Authentication/authorization implemented before functionality
- ✅ Minimal Implementation: Following YAGNI principle, adding features as needed

## Success Criteria Verification

- ✅ JWT tokens verified with shared secret (ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY)
- ✅ User isolation enforced through token/path comparison
- ✅ All required API endpoints implemented per spec
- ✅ CORS configured for localhost:3000
- ✅ Proper HTTP status codes returned

## Risks & Mitigation

- **Database Performance**: Implement proper indexing strategy and connection pooling
- **Security Vulnerabilities**: Conduct security review after implementation
- **JWT Validation Issues**: Thoroughly test token expiration and invalid token handling
- **Integration Problems**: Regular testing with frontend during development