"""
Authentication utilities for the task management API.
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from fastapi import HTTPException, status
from config import settings


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a JWT access token.

    Args:
        data: Dictionary containing the claims to encode
        expires_delta: Optional timedelta for token expiration

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
    return encoded_jwt


def verify_token_payload(token: str) -> Optional[dict]:
    """
    Verify a JWT token and return the payload.

    Args:
        token: JWT token string to verify

    Returns:
        Payload dictionary if valid, None if invalid
    """
    try:
        payload = jwt.decode(token, settings.BETTER_AUTH_SECRET, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None


def get_user_id_from_token_payload(token: str) -> Optional[str]:
    """
    Extract user ID from a JWT token payload.

    Args:
        token: JWT token string

    Returns:
        User ID if valid token, None otherwise
    """
    payload = verify_token_payload(token)
    if payload:
        user_id = payload.get("user_id")
        if user_id:
            return str(user_id)
    return None


def is_token_expired(token: str) -> bool:
    """
    Check if a JWT token is expired.

    Args:
        token: JWT token string

    Returns:
        True if token is expired, False otherwise
    """
    payload = verify_token_payload(token)
    if payload:
        exp = payload.get("exp")
        if exp:
            return datetime.utcfromtimestamp(exp) < datetime.utcnow()
    return True