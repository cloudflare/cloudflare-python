# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel

__all__ = ["SpendingLimitGetResponse", "Config"]


class Config(BaseModel):
    """Spending limit configuration."""

    amount: Optional[float] = None
    """Spending limit amount in cents."""

    duration: Optional[str] = None
    """Window the limit applies to: `daily`, `weekly`, or `monthly`."""

    strategy: Optional[str] = None
    """Window type: `fixed` or `sliding`."""


class SpendingLimitGetResponse(BaseModel):
    config: Config
    """Spending limit configuration."""

    enabled: bool
    """Whether a spending limit is enforced for the account."""
