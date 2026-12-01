# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["IssueListParams"]


class IssueListParams(TypedDict, total=False):
    account_id: Required[str]

    order: Literal["asc", "desc"]

    order_by: Annotated[
        Literal[
            "id",
            "service",
            "title",
            "type",
            "status",
            "statusUpdated",
            "count",
            "firstObserved",
            "lastObserved",
            "created",
            "updated",
        ],
        PropertyInfo(alias="orderBy"),
    ]

    page: int

    per_page: Annotated[int, PropertyInfo(alias="perPage")]

    search: str

    service: str

    status: Literal["active", "resolved", "ignored"]

    type: str
