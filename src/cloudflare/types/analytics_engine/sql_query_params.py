# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["SqlQueryParams"]


class SqlQueryParams(TypedDict, total=False):
    account_id: Required[str]

    body: Required[str]
    """Supply a SQL query to run against your Analytics Engine datasets.

    Use only SELECT statements. The service validates the query against a restricted
    SQL grammar before execution.
    """
