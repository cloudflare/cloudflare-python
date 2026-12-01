# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["IssueNotifyParams"]


class IssueNotifyParams(TypedDict, total=False):
    account_id: Required[str]

    policy_id: Annotated[str, PropertyInfo(alias="policyId")]
