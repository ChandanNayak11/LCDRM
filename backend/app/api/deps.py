"""FastAPI dependency injection helpers (get_db, get_current_user, RBAC guards)."""

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.infrastructure.database import get_db_session


def get_db() -> Generator[Session, None, None]:
    """Provide a request-scoped SQLAlchemy session."""
    yield from get_db_session()


# TODO: Implement get_current_user() and require_permission(permission: str)
# after auth_service and JWT utilities in app.core.security are wired up.
