# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["IssueUpdateResponse", "Member"]


class Member(BaseModel):
    fingerprint: str

    issue_id: str = FieldInfo(alias="issueId")

    title: str


class IssueUpdateResponse(BaseModel):
    id: str

    count: float

    created: float

    first_observed: float = FieldInfo(alias="firstObserved")

    last_observed: float = FieldInfo(alias="lastObserved")

    service: str

    status: Literal["active", "resolved", "ignored"]

    status_updated: float = FieldInfo(alias="statusUpdated")

    title: str

    updated: float

    fingerprint: Optional[str] = None

    members: Optional[List[Member]] = None

    type: Optional[str] = None
