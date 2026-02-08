from fastapi import HTTPException, status, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from utils.jwt_handler import get_user_id_from_token


security = HTTPBearer()


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Get current user ID from JWT token.

    Args:
        credentials: HTTP authorization credentials containing the JWT token

    Returns:
        User ID extracted from the token

    Raises:
        HTTPException: If token is invalid or missing
    """
    token = credentials.credentials
    user_id = get_user_id_from_token(token)

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id


def verify_user_access(request_user_id: str, path_user_id: str) -> bool:
    """
    Verify that the user ID from the token matches the user ID in the path.

    Args:
        request_user_id: User ID extracted from JWT token
        path_user_id: User ID from the request path

    Returns:
        True if user IDs match, raises HTTPException if they don't match
    """
    if request_user_id != path_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this resource"
        )

    return True