"""
Authentication utilities for JWT token handling and password hashing.
"""
import logging
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_db
from app import models

logger = logging.getLogger(__name__)

settings = get_settings()

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.
    
    Args:
        plain_password: Plain text password
        hashed_password: Hashed password
        
    Returns:
        True if password matches, False otherwise
    """
    logger.debug("Verifying password")
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt.
    
    Note: bcrypt has a 72-byte limit. Passwords longer than 72 characters
    will be truncated. This function validates length before hashing.
    
    Args:
        password: Plain text password (max 72 characters)
        
    Returns:
        Hashed password
        
    Raises:
        ValueError: If password exceeds 72 characters
    """
    logger.debug("Hashing password")
    
    # Validate password length (bcrypt limitation is 72 bytes)
    # For ASCII/UTF-8, 1 character = 1 byte, so 72 chars is safe
    if len(password.encode('utf-8')) > 72:
        logger.warning(f"Password exceeds 72 bytes, length: {len(password.encode('utf-8'))}")
        raise ValueError("Password cannot exceed 72 characters (bcrypt limitation)")
    
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token.
    
    Args:
        data: Data to encode in the token
        expires_delta: Optional expiration time delta
        
    Returns:
        Encoded JWT token
    """
    logger.info("Creating access token")
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    """
    Get a user by username.
    
    Args:
        db: Database session
        username: Username to search for
        
    Returns:
        User model or None
    """
    logger.debug(f"Fetching user by username: {username}")
    return db.query(models.User).filter(models.User.username == username).first()


def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    """
    Get a user by email.
    
    Args:
        db: Database session
        email: Email to search for
        
    Returns:
        User model or None
    """
    logger.debug(f"Fetching user by email: {email}")
    return db.query(models.User).filter(models.User.email == email).first()


def authenticate_user(db: Session, username: str, password: str) -> Optional[models.User]:
    """
    Authenticate a user with username and password.
    
    Args:
        db: Database session
        username: Username
        password: Plain text password
        
    Returns:
        User model if authenticated, None otherwise
    """
    logger.info(f"Authenticating user: {username}")
    user = get_user_by_username(db, username)
    if not user:
        logger.warning(f"User not found: {username}")
        return None
    if not verify_password(password, user.hashed_password):
        logger.warning(f"Invalid password for user: {username}")
        return None
    if user.is_active != "true":
        logger.warning(f"Inactive user: {username}")
        return None
    logger.info(f"User authenticated successfully: {username}")
    return user


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> models.User:
    """
    Get the current authenticated user from JWT token.
    
    Args:
        token: JWT token from request
        db: Database session
        
    Returns:
        Current user model
        
    Raises:
        HTTPException: If token is invalid or user not found
    """
    logger.debug("Getting current user from token")
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        username: str = payload.get("sub")
        if username is None:
            logger.warning("Token missing 'sub' claim")
            raise credentials_exception
    except JWTError as e:
        logger.warning(f"JWT decode error: {str(e)}")
        raise credentials_exception
    
    user = get_user_by_username(db, username=username)
    if user is None:
        logger.warning(f"User not found for token: {username}")
        raise credentials_exception
    
    if user.is_active != "true":
        logger.warning(f"Inactive user attempted access: {username}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user"
        )
    
    return user


async def get_current_active_user(
    current_user: models.User = Depends(get_current_user)
) -> models.User:
    """
    Get the current active user (additional check for active status).
    
    Args:
        current_user: Current user from get_current_user dependency
        
    Returns:
        Current active user
    """
    logger.debug(f"Checking if user is active: {current_user.username}")
    if current_user.is_active != "true":
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user
