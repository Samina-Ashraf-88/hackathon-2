# Task Management API

A secure, JWT-authenticated API for managing user tasks with FastAPI and SQLModel.

## Features

- JWT-based authentication compatible with Better Auth
- User isolation: Users can only access their own tasks
- Full CRUD operations for tasks
- Filtering and sorting capabilities
- Input validation and error handling
- PostgreSQL database with Neon

## Prerequisites

- Python 3.8+
- PostgreSQL database (using Neon in this example)
- Better Auth integration (for JWT token generation)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Update the `.env` file with your actual configuration:
   - `DATABASE_URL`: Your PostgreSQL connection string
   - `BETTER_AUTH_SECRET`: The shared secret used for JWT verification
   - `SECRET_KEY`: Secret key for additional security

## Running the Application

1. Start the development server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. The API will be available at `http://localhost:8000`
3. API documentation will be available at `http://localhost:8000/docs`

## API Endpoints

- `GET /api/{user_id}/tasks` - Get all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{task_id}` - Update a task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion status

## Environment Variables

- `DATABASE_URL`: Database connection string
- `BETTER_AUTH_SECRET`: Secret used to verify JWT tokens from Better Auth
- `SECRET_KEY`: Secret key for additional security
- `ALGORITHM`: Algorithm used for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes (default: 30)

## Security

- JWT tokens are verified using the shared `BETTER_AUTH_SECRET`
- User isolation is enforced by comparing the user ID in the JWT with the user ID in the path
- All endpoints require valid authentication except for the health check
- Input validation prevents malicious data from being stored

## Database

The application uses SQLModel with PostgreSQL. The following tables are created:

- `tasks`: Stores user tasks with fields for id, user_id, title, description, completion status, and timestamps

## Testing

To run the tests:
```bash
pytest test_api.py
```

## Deployment

### Heroku

1. Create a Heroku app:
   ```bash
   heroku create your-app-name
   ```

2. Set environment variables:
   ```bash
   heroku config:set DATABASE_URL=your_database_url
   heroku config:set BETTER_AUTH_SECRET=your_secret
   heroku config:set SECRET_KEY=your_secret_key
   ```

3. Deploy:
   ```bash
   git push heroku main
   ```

### Docker

1. Create a Dockerfile:
   ```
   FROM python:3.9

   WORKDIR /app

   COPY requirements.txt .
   RUN pip install -r requirements.txt

   COPY . .

   EXPOSE 8000

   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. Build and run:
   ```bash
   docker build -t task-api .
   docker run -p 8000:8000 -e DATABASE_URL=your_db_url -e BETTER_AUTH_SECRET=your_secret task-api
   ```

## CORS Configuration

The application is configured to allow requests from `http://localhost:3000` with credentials enabled, allowing integration with a frontend application running on that port.

## Error Handling

The API returns appropriate HTTP status codes:
- 200: Success for GET, PUT, PATCH requests
- 201: Created for successful POST requests
- 204: No Content for successful DELETE requests
- 400: Bad Request for validation errors
- 401: Unauthorized for invalid/missing authentication
- 403: Forbidden for insufficient permissions
- 404: Not Found for non-existent resources
- 500: Internal Server Error for unexpected issues