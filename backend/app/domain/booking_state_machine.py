"""Pure domain state machine for booking lifecycle transitions.

Valid flow (Page 5):
REQUESTED -> CONFIRMED -> IN_PROGRESS -> COMPLETED / CANCELLED
(plus cancellation rules before completion).
"""

from app.domain.enums import BookingStatus

ALLOWED_BOOKING_TRANSITIONS: dict[BookingStatus, set[BookingStatus]] = {
    BookingStatus.REQUESTED: {BookingStatus.CONFIRMED, BookingStatus.CANCELLED},
    BookingStatus.CONFIRMED: {BookingStatus.IN_PROGRESS, BookingStatus.CANCELLED},
    BookingStatus.IN_PROGRESS: {BookingStatus.COMPLETED, BookingStatus.CANCELLED},
    BookingStatus.COMPLETED: set(),
    BookingStatus.CANCELLED: set(),
}


def can_transition_booking(current: BookingStatus, target: BookingStatus) -> bool:
    """Return True if transitioning booking status from current to target is allowed."""
    return target in ALLOWED_BOOKING_TRANSITIONS.get(current, set())
