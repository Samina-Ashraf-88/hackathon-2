from fastapi import APIRouter, Depends, HTTPException, status, Query, Path
from typing import List, Optional
from sqlmodel import Session, select
from datetime import datetime

from models import Task
from schemas import TaskCreate, TaskUpdate, TaskResponse, TaskToggleComplete
from database import get_session
from dependencies import get_current_user_id, verify_user_access


router = APIRouter()


@router.get("/{user_id}/tasks", response_model=List[TaskResponse])
def get_tasks(
    user_id: str,
    status_filter: Optional[str] = Query(None, description="Filter tasks by completion status: all, pending, completed"),
    sort: Optional[str] = Query("created", description="Sort tasks by: created, title"),
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get all tasks for a user with optional filtering and sorting.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Build the query
    query = select(Task).where(Task.user_id == user_id)

    # Apply status filter
    if status_filter:
        if status_filter.lower() == "pending":
            query = query.where(Task.completed == False)
        elif status_filter.lower() == "completed":
            query = query.where(Task.completed == True)
        elif status_filter.lower() != "all":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status filter '{status_filter}'. Valid values are 'all', 'pending', 'completed'."
            )

    # Apply sorting
    if sort and sort.lower() == "title":
        query = query.order_by(Task.title)
    else:  # Default or "created"
        query = query.order_by(Task.created_at.desc())

    tasks = session.exec(query).all()

    return tasks


@router.post("/{user_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Create a new task for the specified user.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Validate input
    if len(task_create.title) < 1 or len(task_create.title) > 200:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title must be between 1 and 200 characters"
        )

    if task_create.description and len(task_create.description) > 1000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Description must be at most 1000 characters"
        )

    # Create task
    task = Task(
        user_id=user_id,
        title=task_create.title,
        description=task_create.description,
        completed=False,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
def get_task(
    user_id: str,
    task_id: int = Path(..., gt=0),
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID for the specified user.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this resource"
        )

    return task


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    user_id: str,
    task_update: TaskUpdate,
    task_id: int = Path(..., gt=0),
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Update an existing task for the specified user.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this resource"
        )

    # Validate input
    if task_update.title is not None:
        if len(task_update.title) < 1 or len(task_update.title) > 200:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Title must be between 1 and 200 characters"
            )
        task.title = task_update.title

    if task_update.description is not None:
        if len(task_update.description) > 1000:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Description must be at most 1000 characters"
            )
        task.description = task_update.description

    if task_update.completed is not None:
        task.completed = task_update.completed

    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


@router.delete("/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    user_id: str,
    task_id: int = Path(..., gt=0),
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task for the specified user.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this resource"
        )

    session.delete(task)
    session.commit()


@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskResponse)
def toggle_task_completion(
    user_id: str,
    task_id: int = Path(..., gt=0),
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a specific task for the specified user.
    """
    # Verify that the user ID in token matches the path parameter
    verify_user_access(current_user_id, user_id)

    # Get the task
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this resource"
        )

    # Toggle completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return task