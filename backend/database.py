from sqlmodel import create_engine, Session
from typing import Generator
from contextlib import contextmanager
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database URL from environment - fallback to SQLite for local development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./task_management.db")

# Create the database engine
# Use connect_args={"check_same_thread": False} for SQLite to allow multiple threads
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL, echo=True)


def get_session() -> Generator[Session, None, None]:
    """Get a database session."""
    with Session(engine) as session:
        yield session


def create_db_and_tables():
    """Create database tables."""
    from models import Task, User  # Import here to avoid circular imports
    from sqlmodel import SQLModel

    # Create tables
    SQLModel.metadata.create_all(engine)