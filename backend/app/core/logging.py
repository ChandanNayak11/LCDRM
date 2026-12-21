"""Structured application logging setup and correlation ID context."""

import logging


def setup_logging(debug: bool = False) -> None:
    """Configure root logger format and level."""
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
