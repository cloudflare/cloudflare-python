# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["IssueGetResponse", "Issue", "IssueActivity", "IssueMember"]


class IssueActivity(BaseModel):
    id: str

    created: float

    inactivity_seconds: Optional[float] = FieldInfo(alias="inactivitySeconds", default=None)

    initiated_by: Literal["automatic", "manual"] = FieldInfo(alias="initiatedBy")

    issue_count: float = FieldInfo(alias="issueCount")

    issue_id: str = FieldInfo(alias="issueId")

    last_error: Optional[str] = FieldInfo(alias="lastError", default=None)

    policy_id: str = FieldInfo(alias="policyId")

    status: Literal["pending", "succeeded", "failed"]

    terminal_at: Optional[float] = FieldInfo(alias="terminalAt", default=None)

    threshold: Optional[float] = None

    type: Literal["notification"]

    automation_id: Optional[str] = FieldInfo(alias="automationId", default=None)

    automation_name: Optional[str] = FieldInfo(alias="automationName", default=None)

    automation_revision: Optional[float] = FieldInfo(alias="automationRevision", default=None)

    scope: Optional[Literal["account", "service"]] = None

    trigger_type: Optional[Literal["occurrence_threshold", "recurrence_after_inactivity"]] = FieldInfo(
        alias="triggerType", default=None
    )


class IssueMember(BaseModel):
    fingerprint: str

    issue_id: str = FieldInfo(alias="issueId")

    title: str


class Issue(BaseModel):
    id: str

    activity: List[IssueActivity]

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

    members: Optional[List[IssueMember]] = None

    type: Optional[str] = None


class IssueGetResponse(BaseModel):
    issue: Issue
