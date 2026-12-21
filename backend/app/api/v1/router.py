"""Aggregates all API v1 endpoint routers."""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    bookings,
    catalog,
    chat,
    dashboard,
    media,
    notifications,
    profiles,
    reports,
    wallet,
)

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(catalog.router, prefix="/catalog", tags=["Catalog"])
api_router.include_router(bookings.router, prefix="/bookings", tags=["Bookings"])
api_router.include_router(wallet.router, prefix="/wallet", tags=["Wallet"])
api_router.include_router(profiles.router, prefix="/profiles", tags=["Profiles"])
api_router.include_router(chat.router, tags=["Chat"])
api_router.include_router(notifications.router, tags=["Notifications"])
api_router.include_router(media.router, prefix="/files", tags=["Media Vault"])
api_router.include_router(reports.router, prefix="/reports", tags=["Reports"])
