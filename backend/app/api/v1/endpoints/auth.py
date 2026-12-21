"""Auth endpoints (Page 4):
- POST /api/v1/auth/login
- POST /api/v1/auth/refresh
- POST /api/v1/auth/logout
- POST /api/v1/auth/forgot-password
- POST /api/v1/auth/reset-password
- GET  /api/v1/auth/me
"""

from fastapi import APIRouter

router = APIRouter()
