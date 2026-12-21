"""SQLAlchemy 2.x ORM models package.

Import all model modules here once implemented so Alembic autogenerate
discovers every PostgreSQL table from Base.metadata.
"""

from app.models.base import Base

__all__ = ["Base"]
