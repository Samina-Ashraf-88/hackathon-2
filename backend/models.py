from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
import uuid


class Task(SQLModel, table=True):
    """Task model representing a user's to-do item."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)  # Foreign Key to User.id (constraint removed for flexibility)
    title: str = Field(min_length=1, max_length=200)  # Title 1-200 chars
    description: Optional[str] = Field(default=None, max_length=1000)  # Description max 1000 chars
    completed: bool = Field(default=False)  # Default to False
    created_at: Optional[datetime] = Field(default=None)
    updated_at: Optional[datetime] = Field(default=None, nullable=False)


class User(SQLModel, table=True):
    """User model managed by Better Auth."""

    id: str = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    name: Optional[str] = None
    created_at: Optional[datetime] = Field(default=None)