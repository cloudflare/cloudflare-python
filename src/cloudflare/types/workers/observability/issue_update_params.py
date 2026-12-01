# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["IssueUpdateParams"]


class IssueUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    status: Literal["active", "resolved", "ignored"]

    title: str
