"""Domain enums: roles, booking statuses, ledger entry types, report sort/filter enums."""

from enum import StrEnum


class UserRole(StrEnum):
    END_USER = "end_user"
    PROVIDER = "provider"
    MODERATOR = "moderator"
    SUPER_ADMIN = "super_admin"


class BookingStatus(StrEnum):
    REQUESTED = "REQUESTED"
    CONFIRMED = "CONFIRMED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class LedgerEntryType(StrEnum):
    TOPUP = "TOPUP"
    ESCROW_HOLD = "ESCROW_HOLD"
    ESCROW_RELEASE = "ESCROW_RELEASE"
    REFUND = "REFUND"
    PAYOUT = "PAYOUT"
