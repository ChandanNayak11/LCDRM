"""Booking endpoints (Page 5):
- POST  /api/v1/bookings
- GET   /api/v1/bookings/me
- PATCH /api/v1/bookings/{id}/confirm
- PATCH /api/v1/bookings/{id}/complete
- POST  /api/v1/bookings/{id}/cancel
"""

from fastapi import APIRouter

router = APIRouter()
