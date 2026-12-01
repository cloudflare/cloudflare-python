# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["BehaviourUpdateResponse", "Behaviors"]


class Behaviors(BaseModel):
    """A risk behavior and its configuration."""

    description: str
    """Explains what the behavior detects."""

    enabled: bool
    """Whether the behavior counts toward the risk score."""

    name: str
    """Display name of the behavior."""

    points: int
    """Risk score points of a behavior."""

    risk_level: Literal["info", "low", "medium", "high"]
    """Risk level of a behavior or an event."""


class BehaviourUpdateResponse(BaseModel):
    """Risk behaviors, keyed by behavior ID."""

    behaviors: Dict[str, Behaviors]
    """Risk behaviors, keyed by behavior ID."""
