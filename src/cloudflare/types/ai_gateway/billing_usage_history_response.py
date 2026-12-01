# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel

__all__ = ["BillingUsageHistoryResponse", "History"]


class History(BaseModel):
    id: str
    """Usage summary identifier."""

    aggregated_value: float
    """AI Gateway usage cost in the window, in US dollars."""

    end_time: float
    """End of the window (exclusive), as a Unix timestamp in seconds."""

    start_time: float
    """Start of the window, as a Unix timestamp in seconds."""


class BillingUsageHistoryResponse(BaseModel):
    history: List[History]
    """Usage cost per window of `value_grouping_window`."""
