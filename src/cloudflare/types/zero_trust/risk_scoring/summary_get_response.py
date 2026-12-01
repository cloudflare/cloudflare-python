# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["SummaryGetResponse", "User"]


class User(BaseModel):
    """Risk summary of one user."""

    email: str
    """Email address of the user."""

    event_count: int
    """Number of risk events of the user."""

    last_event: datetime
    """Time of the most recent risk event of the user."""

    max_risk_level: Literal["unset", "info", "low", "medium", "high"]
    """Highest risk level.

    The value is unset when no event maps to a configured behavior.
    """

    name: str
    """Name of the user."""

    user_id: str
    """User ID (UUID v4)."""


class SummaryGetResponse(BaseModel):
    """Risk summary of the users in an account."""

    users: List[User]
    """Users on this page, with their risk summary."""
