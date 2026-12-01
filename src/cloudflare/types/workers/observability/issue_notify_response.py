# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["IssueNotifyResponse", "Run"]


class Run(BaseModel):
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

    automation_id: Optional[str] = FieldInfo(alias="automationId", default=None)

    automation_name: Optional[str] = FieldInfo(alias="automationName", default=None)

    automation_revision: Optional[float] = FieldInfo(alias="automationRevision", default=None)

    scope: Optional[Literal["account", "service"]] = None

    trigger_type: Optional[Literal["occurrence_threshold", "recurrence_after_inactivity"]] = FieldInfo(
        alias="triggerType", default=None
    )


class IssueNotifyResponse(BaseModel):
    run: Run
