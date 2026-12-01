# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ....._utils import PropertyInfo

__all__ = ["AutomationUpdateParams"]


class AutomationUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    policy_id: Required[Annotated[str, PropertyInfo(alias="policyId")]]

    after_inactivity_seconds: Annotated[int, PropertyInfo(alias="afterInactivitySeconds")]

    after_occurrences: Annotated[int, PropertyInfo(alias="afterOccurrences")]

    enabled: bool

    name: str

    service: str
