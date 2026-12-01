# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["RiskScoringGetResponse", "Event"]


class Event(BaseModel):
    """One risk event of a user."""

    id: str
    """ID of the behavior that caused the event."""

    name: str
    """Name of the behavior that caused the event."""

    points: int
    """Risk score points of a behavior."""

    risk_level: Literal["info", "low", "medium", "high"]
    """Risk level of a behavior or an event."""

    timestamp: datetime
    """Time of the event."""

    event_details: Optional[Dict[str, object]] = None
    """Details of the event.

    The fields depend on the behavior. The server omits the field when the details
    are not valid JSON.
    """


class RiskScoringGetResponse(BaseModel):
    """Risk level, last reset time, and risk events of one user."""

    email: str
    """Email address of the user."""

    events: List[Event]
    """Risk events of the user on this page."""

    last_reset_time: Optional[datetime] = None
    """Time of the last risk score reset of the user.

    The value is null when the score was never reset.
    """

    name: str
    """Name of the user."""

    risk_level: Optional[Literal["info", "low", "medium", "high"]] = None
    """Risk level of a behavior or an event."""
