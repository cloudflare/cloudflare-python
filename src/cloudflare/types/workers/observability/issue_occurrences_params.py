# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["IssueOccurrencesParams"]


class IssueOccurrencesParams(TypedDict, total=False):
    account_id: Required[str]

    cursor: str
    """Opaque cursor returned in result_info.cursors.after."""

    per_page: int
