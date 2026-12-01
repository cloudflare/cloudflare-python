# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ActiveSessionKickParticipantsResponse", "Data", "DataParticipant"]


class DataParticipant(BaseModel):
    id: str
    """ID of the participant"""


class Data(BaseModel):
    action: Optional[Literal["kick"]] = None

    participants: Optional[List[DataParticipant]] = None
    """Participants the kick was requested for."""


class ActiveSessionKickParticipantsResponse(BaseModel):
    data: Optional[Data] = None

    success: Optional[bool] = None
