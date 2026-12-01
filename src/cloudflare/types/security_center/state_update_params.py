# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["StateUpdateParams"]


class StateUpdateParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    scans_enabled: Required[bool]
    """Enable or disable scans for the account."""
