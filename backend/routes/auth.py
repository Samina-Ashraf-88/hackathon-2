from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr
from sqlmodel import Session, select
from datetime import timedelta
import uuid

from models import User
from database import get_session
from utils.jwt_handler import create_access_token
from config import settings


router = APIRouter()


class SignUpRequest(BaseModel):
    """Schema for user sign up request."""
    email: EmailStr
    password: str
    name: str


class SignInRequest(BaseModel):
    """Schema for user sign in request."""
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    """Schema for authentication response."""
    token: str
    user: dict


@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def sign_up(
    request: SignUpRequest,
    session: Session = Depends(get_session)
):
    """
    Create a new user account.

    Note: This is a simplified implementation for development.
    In production, passwords should be hashed using bcrypt or similar.
    """
    # Check if user already exists
    existing_user = session.exec(
        select(User).where(User.email == request.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    from datetime import datetime
    user = User(
        id=str(uuid.uuid4()),
        email=request.email,
        name=request.name,
        created_at=datetime.utcnow()
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    # Generate JWT token
    token = create_access_token(
        data={"user_id": user.id},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return AuthResponse(
        token=token,
        user={
            "id": user.id,
            "email": user.email,
            "name": user.name
        }
    )


@router.post("/signin", response_model=AuthResponse)
def sign_in(
    request: SignInRequest,
    session: Session = Depends(get_session)
):
    """
    Sign in an existing user.

    Note: This is a simplified implementation for development.
    In production, passwords should be verified using bcrypt or similar.
    """
    # Find user by email
    user = session.exec(
        select(User).where(User.email == request.email)
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate JWT token
    token = create_access_token(
        data={"user_id": user.id},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return AuthResponse(
        token=token,
        user={
            "id": user.id,
            "email": user.email,
            "name": user.name
        }
    )


@router.get("/me")
def get_current_user(
    user_id: str = Depends(lambda: "mock-user-id"),  # Placeholder for actual auth
    session: Session = Depends(get_session)
):
    """Get current user profile."""
    user = session.get(User, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {
        "id": user.id,
        "email": user.email,
        "name": user.name
    }
