"""Real-time chat & WebSocket endpoints (Page 6):
- GET /api/v1/conversations/{id}/messages  (cursor-paginated history)
- WS  /api/v1/ws/conversations/{id}        (JWT-authenticated WebSocket + Redis Pub/Sub)
"""

from fastapi import APIRouter

router = APIRouter()
