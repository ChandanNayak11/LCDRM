"""SQLAlchemy 2.x declarative base and common mixins."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for all ORM models."""
