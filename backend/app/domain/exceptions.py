"""Domain-specific exceptions independent of HTTP or database frameworks."""


class DomainError(Exception):
    """Base error for business rule violations."""


class InvalidStateTransitionError(DomainError):
    """Raised when a booking or escrow transition violates domain rules."""


class InsufficientBalanceError(DomainError):
    """Raised when a wallet balance cannot cover a requested hold or payout."""
