# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["OverrideCodeCreateParams"]


class OverrideCodeCreateParams(TypedDict, total=False):
    account_id: Required[str]

    duration_hours: Required[int]
    """Number of hours for which the override code should remain valid."""

    scope: Required[Literal["account", "device"]]
    """Whether the code applies to every device in the account or one physical device."""

    type: Required[Literal["uninstall_protection"]]
    """The feature that the override code applies to."""

    device_id: str
    """Physical device ID.

    Required when scope is device and forbidden when scope is account.
    """
