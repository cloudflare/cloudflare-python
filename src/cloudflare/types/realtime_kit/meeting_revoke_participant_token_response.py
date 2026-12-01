# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["MeetingRevokeParticipantTokenResponse", "Data"]


class Data(BaseModel):
    """Data returned by the operation"""

    token: str
    """The revoked participant authentication token."""


class MeetingRevokeParticipantTokenResponse(BaseModel):
    data: Data
    """Data returned by the operation"""

    success: bool
    """Success status of the operation"""
