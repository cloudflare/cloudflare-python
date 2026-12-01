# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ....._models import BaseModel

__all__ = ["AutomationListResponse", "Automation"]


class Automation(BaseModel):
    id: str

    ans_policy_id: str = FieldInfo(alias="ansPolicyId")

    created: float

    created_by_user_id: Optional[str] = FieldInfo(alias="createdByUserId", default=None)

    enabled: bool

    inactivity_seconds: Optional[float] = FieldInfo(alias="inactivitySeconds", default=None)

    name: str

    revision: float

    scope: Literal["account", "service"]

    service: Optional[str] = None

    service_type: Optional[str] = FieldInfo(alias="serviceType", default=None)

    threshold: Optional[float] = None

    trigger_type: Literal["occurrence_threshold", "recurrence_after_inactivity"] = FieldInfo(alias="triggerType")

    updated: float

    updated_by_user_id: Optional[str] = FieldInfo(alias="updatedByUserId", default=None)


class AutomationListResponse(BaseModel):
    automations: List[Automation]
