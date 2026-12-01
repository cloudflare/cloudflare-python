# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["MatchGetParams"]


class MatchGetParams(TypedDict, total=False):
    account_id: Required[str]

    query_id: Required[SequenceNotStr[str]]
    """ID of a domain query, or a comma-separated list of domain query IDs.

    When you pass several IDs, matches are deduplicated by domain and each match
    includes a `match_details` array with per-query metadata and dismissed state.
    """

    domain_search: str
    """Return only matches whose domain contains this text (case-insensitive)."""

    include_dismissed: str
    """Set to `false` to exclude dismissed matches.

    Dismissed matches are included when this is omitted or `true`.
    """

    include_domain_id: str
    """Set to `true` to include `domain_id` on each match.

    Required to dismiss or undismiss a match. Defaults to `false`.
    """

    limit: str
    """Maximum number of matches to return. Defaults to 50."""

    offset: str
    """Number of matches to skip, for pagination. Defaults to 0."""

    order: Literal["asc", "desc"]
    """Sort direction: `asc` or `desc`.

    Defaults to `desc`. For single-query requests, `asc` applies only when `orderBy`
    is set.
    """

    order_by: Annotated[Literal["domain", "first_seen", "registrar"], PropertyInfo(alias="orderBy")]
    """Field to sort by: `domain`, `first_seen`, or `registrar`.

    Defaults to `first_seen`.
    """

    quality: Literal["high", "low"]
    """Filter matches by quality. Options: 'high' or 'low'"""
