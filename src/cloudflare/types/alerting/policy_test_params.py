# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["PolicyTestParams"]


class PolicyTestParams(TypedDict, total=False):
    account_id: Required[str]
    """The account id"""

    severity: Literal[0, 1, 2, 3, 4]
    """Severity level for the test alert. Defaults to INFO (1) if omitted."""

    source: str
    """Source identifier for the test alert."""

    state_correlation_id: str
    """Correlation ID for stateful test alerts. Required when state_event is set."""

    state_event: Literal[0, 1, 2]
    """State event type for stateful test alerts. Use with state_correlation_id."""
