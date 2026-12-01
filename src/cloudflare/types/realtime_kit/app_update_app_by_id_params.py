# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AppUpdateAppByIDParams"]


class AppUpdateAppByIDParams(TypedDict, total=False):
    account_id: Required[str]
    """The account identifier tag."""

    name: Required[str]
    """The app name.

    Leading and trailing whitespace is removed, and the name must contain at least
    one non-whitespace character.
    """
