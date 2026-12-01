# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["SummaryGetParams"]


class SummaryGetParams(TypedDict, total=False):
    account_id: Required[str]

    direction: Literal["asc", "desc"]
    """Sort direction."""

    order_by: Literal["last_event", "event_count", "max_risk_level"]
    """Field to sort the users by."""

    page: int
    """Page number, starting at 1."""

    per_page: int
    """Number of results per page. The server uses 100 for a larger value."""
