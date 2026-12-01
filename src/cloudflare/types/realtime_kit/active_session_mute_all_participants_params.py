# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ActiveSessionMuteAllParticipantsParams"]


class ActiveSessionMuteAllParticipantsParams(TypedDict, total=False):
    account_id: Required[str]
    """The account identifier tag."""

    app_id: Required[str]
    """The app identifier tag."""

    allow_unmute: bool
    """This field is ignored.

    Muted participants can unmute themselves if their preset allows them to produce
    audio.
    """
