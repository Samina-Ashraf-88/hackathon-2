from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TaskBase(BaseModel):
    """Base schema for task with common fields."""

    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskCreate(TaskBase):
    """Schema for creating a new task."""

    title: str
    description: Optional[str] = None


class TaskUpdate(BaseModel):
    """Schema for updating an existing task."""

    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskResponse(TaskBase):
    """Schema for task response with additional fields."""

    id: int
    user_id: str
    created_at: datetime
    updated_at: datetime


class TaskToggleComplete(BaseModel):
    """Schema for toggling task completion status."""

    completed: bool


class TokenData(BaseModel):
    """Schema for JWT token data."""

    user_id: Optional[str] = None
    expires_at: Optional[datetime] = None