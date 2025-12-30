"""Database connection handling."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from src.config import DATABASE_URL


def get_engine():
    """Create and return a database engine."""
    return create_engine(DATABASE_URL)


def get_session() -> Session:
    """Create and return a new database session."""
    engine = get_engine()
    SessionLocal = sessionmaker(bind=engine)
    return SessionLocal()
