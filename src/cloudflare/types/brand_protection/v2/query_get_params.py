# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["QueryGetParams"]


class QueryGetParams(TypedDict, total=False):
    account_id: Required[str]

    id: str
    """ID of a domain query.

    When set, `result` is that single query object instead of an array, and `page`
    and `per_page` are ignored.
    """

    page: int
    """Page number for paginated list requests.

    Defaults to 1 when only per_page is supplied. Omit page and per_page to return
    every query.
    """

    per_page: int
    """Number of queries per page for paginated list requests.

    Defaults to 100 when only page is supplied. Maximum 100. Omit page and per_page
    to return every query.
    """
