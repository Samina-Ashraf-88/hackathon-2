# Quickstart Guide: Secure JWT-Authenticated API Backend

**Feature**: 1-backend-jwt-api
**Created**: 2026-02-06

## Prerequisites

- Python 3.8+
- pip package manager
- Access to Neon PostgreSQL database
- Node.js (for potential frontend integration testing)

## Setup Instructions

### 1. Environment Configuration

First, create a virtual environment and activate it:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install fastapi sqlmodel pyjwt python-multipart psycopg2-binary uvicorn python-dotenv
```

### 3. Environment Variables

Create a `.env` file in your project root with the following variables:

```env
DATABASE_URL=postgresql://neondb_owner:npg_tRXI2aFyJgu6@ep-raspy-meadow-a1u6zog6-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
BETTER_AUTH_SECRET=ZkqAFYScOvbLk1HYKVqN738UNCkUpzEY
SECRET_KEY=your-secret-key-for-additional-security
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4. Project Structure

Create the following directory structure for your backend:

```
backend/
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration and environment variables
├── database.py            # Database connection and session management
├── models.py              # SQLModel entity definitions
├── schemas.py             # Pydantic schemas for request/response
├── routes/
│   └── tasks.py          # Task-related API routes
├── dependencies.py        # Security dependencies (JWT verification)
├── utils/
│   ├── auth.py           # Authentication utilities
│   └── jwt_handler.py    # JWT handling functions
└── requirements.txt       # Python dependencies
```

### 5. Initialize Database

Before starting the server, initialize the database tables:

```python
# Temporary script to create tables
from database import create_db_and_tables
create_db_and_tables()
```

Or add this to your main.py to run automatically:

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables on startup
    from database import create_db_and_tables
    create_db_and_tables()
    yield
    # Cleanup on shutdown if needed

app = FastAPI(lifespan=lifespan)
```

### 6. Start the Development Server

Run the server using uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.

## Testing the API

### Authentication Flow

1. Authenticate with Better Auth to get a JWT token
2. Use the token in the Authorization header for API requests:

```bash
curl -X GET "http://localhost:8000/api/user-id-123/tasks" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

### Sample Requests

#### Create a task:
```bash
curl -X POST "http://localhost:8000/api/user-id-123/tasks" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"title": "Sample Task", "description": "This is a sample task"}'
```

#### Get user's tasks:
```bash
curl -X GET "http://localhost:8000/api/user-id-123/tasks?status=all&sort=created" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

#### Update a task:
```bash
curl -X PUT "http://localhost:8000/api/user-id-123/tasks/1" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Task Title", "description": "Updated description"}'
```

## Frontend Integration

The API is designed to work with the frontend running on `http://localhost:3000`. CORS is configured to allow requests from this origin.

1. The frontend should obtain a JWT token from Better Auth after user authentication
2. Attach the token as `Authorization: Bearer <token>` header on all API requests
3. The user_id in the API paths should come from the authenticated user's ID

## Troubleshooting

- **Database Connection**: Ensure your Neon PostgreSQL connection string is correct
- **JWT Verification**: Verify that the BETTER_AUTH_SECRET matches the one used by Better Auth
- **User Isolation**: Check that the user_id in the URL path matches the user_id in the JWT token
- **CORS Issues**: Verify the frontend origin is properly configured in the CORS middleware