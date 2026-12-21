"""Wallet & escrow ledger endpoints (Page 5):
- GET  /api/v1/wallet/me
- POST /api/v1/wallet/topup
- POST /api/v1/wallet/settle/{booking_id}
- GET  /api/v1/wallet/transactions
"""

from fastapi import APIRouter

router = APIRouter()
