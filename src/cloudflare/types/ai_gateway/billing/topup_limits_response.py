# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel

__all__ = ["TopupLimitsResponse"]


class TopupLimitsResponse(BaseModel):
    currency: str
    """ISO 4217 currency code."""

    max_cents: int
    """Maximum allowed top-up amount in cents."""

    min_cents: int
    """Minimum allowed top-up amount in cents."""
