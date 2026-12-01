# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["MatcherParam"]


class MatcherParam(TypedDict, total=False):
    """Matching pattern to forward your actions."""

    type: Required[Literal["all", "literal"]]
    """Type of matcher."""

    field: Literal["to"]
    """Field for type matcher. Required for `literal` matchers, and must be `to`."""

    value: str
    """Value for matcher."""
