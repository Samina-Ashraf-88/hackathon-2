"""
Basic integration tests for the task management API.
"""

import pytest
from fastapi.testclient import TestClient
from main import app
from database import create_db_and_tables, engine
from sqlmodel import SQLModel, delete
from models import Task


def setup_function():
    """Setup function to initialize database before each test."""
    # Create tables
    create_db_and_tables()


def teardown_function():
    """Teardown function to clean up after each test."""
    # Clean up tasks table
    with engine.connect() as conn:
        trans = conn.begin()
        stmt = delete(Task)
        conn.execute(stmt)
        trans.commit()


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as c:
        yield c


def test_health_endpoint(client):
    """Test the health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_tasks_unauthorized(client):
    """Test getting tasks without authentication should return 401."""
    response = client.get("/api/user123/tasks")
    assert response.status_code == 401


def test_post_task_unauthorized(client):
    """Test creating a task without authentication should return 401."""
    task_data = {
        "title": "Test task",
        "description": "Test description"
    }
    response = client.post("/api/user123/tasks", json=task_data)
    assert response.status_code == 401


def test_endpoints_exist(client):
    """Test that API endpoints exist in the application."""
    routes = [route.path for route in app.routes]

    # Check that task-related routes exist
    assert "/api/{user_id}/tasks" in routes
    assert "/api/{user_id}/tasks/{task_id}" in routes
    assert "/api/{user_id}/tasks/{task_id}/complete" in routes
    assert "/health" in routes