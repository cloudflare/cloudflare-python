# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["IssueSummaryResponse"]


class IssueSummaryResponse(BaseModel):
    active_issues: float = FieldInfo(alias="activeIssues")

    active_occurrences: float = FieldInfo(alias="activeOccurrences")

    last_issue: Optional[float] = FieldInfo(alias="lastIssue", default=None)

    resolved_issues: float = FieldInfo(alias="resolvedIssues")
