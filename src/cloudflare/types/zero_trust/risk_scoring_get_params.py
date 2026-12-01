# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["RiskScoringGetParams", "Timestamp"]


class RiskScoringGetParams(TypedDict, total=False):
    account_id: Required[str]

    direction: Literal["asc", "desc"]
    """Sort direction."""

    order_by: Literal["timestamp", "risk_level"]
    """Field to sort the events by."""

    page: int
    """Page number, starting at 1."""

    per_page: int
    """Number of results per page. The server uses 100 for a larger value."""

    time_zone: str
    """IANA time zone name.

    The server validates the value. The value does not change the response.
    """

    timestamp: Timestamp


class Timestamp(TypedDict, total=False):
    between: str
    """Time range as <start_seconds>:<end_seconds> in Unix epoch seconds.

    The start must be before the end.
    """
