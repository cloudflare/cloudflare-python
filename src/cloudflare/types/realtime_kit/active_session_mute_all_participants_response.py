# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ActiveSessionMuteAllParticipantsResponse", "Data"]


class Data(BaseModel):
    action: Optional[Literal["mute-all"]] = None

    muted_participants_count: Optional[float] = None
    """
    Number of connections (peers) whose microphone was unmuted and has been muted by
    this request.
    """


class ActiveSessionMuteAllParticipantsResponse(BaseModel):
    data: Optional[Data] = None

    success: Optional[bool] = None
