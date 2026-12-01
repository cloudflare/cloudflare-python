# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["BehaviourUpdateParams", "Behaviors"]


class BehaviourUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    behaviors: Required[Dict[str, Behaviors]]
    """Settings for each behavior to update, keyed by behavior ID."""


class Behaviors(TypedDict, total=False):
    """Settings for one risk behavior.

    Supply risk_level, points, or both. When you supply both,
    points must be in the range of risk_level. When you supply only one, the server derives the
    other.
    """

    enabled: Required[bool]
    """Whether the behavior counts toward the risk score."""

    points: Optional[int]
    """Risk score points of the behavior.

    A null value is the same as an omitted value.
    """

    risk_level: Literal["info", "low", "medium", "high"]
    """Risk level of a behavior or an event."""
