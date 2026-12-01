# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["ArticleListParams"]


class ArticleListParams(TypedDict, total=False):
    account_id: Required[str]

    article_id: SequenceNotStr[str]
    """Repeatable article UUID filter.

    Returns the union of matching account-owned articles; use this to list every
    Threat Signals article referenced by an indicator's sources.
    """

    cursor: str
    """Opaque cursor from a previous response's `next_cursor`.

    When provided, pagination, ordering, totals, and article filters come from the
    cursor. Sending `per_page`, `sort`, `include_total`, or any article filter
    alongside it returns a 400 `CursorFilterConflictError`.
    """

    feed_category: str
    """Exact match on a feed's legacy free-form category after trimming.

    Omit to include every category; to filter by the categories shown on feeds, use
    feed_category_id.
    """

    feed_category_id: List[
        Literal[
            "b12a0fd6-f7b9-5393-9ef3-f888d506c550",
            "d5b70eaa-626f-5761-b55b-6d9590df49fb",
            "3b572d2b-890d-5286-9433-f18c85079030",
            "17f90d3b-37d3-5241-8ad4-7d6abbc2006c",
            "c68f28e9-7e8f-5d4b-853b-f3076893a9ee",
            "bb0e4a94-38ab-5c14-80a7-28cee9f4b139",
            "b1ef66d9-a73c-58dc-b269-22d34dfd11f4",
            "ab02a976-0a20-5c76-a553-7f6325afacfe",
        ]
    ]
    """
    Repeatable feed category UUID filter, using the ids from the feed categories
    list. An article matches when its feed has any selected category; feeds without
    a category never match.
    """

    feed_id: SequenceNotStr[str]
    """Repeatable feed UUID filter.

    An article matches any selected feed. Omit to include articles from every
    account feed.
    """

    fetched_after: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Include articles fetched at or after this ISO 8601 date-time with Z or a numeric
    UTC offset; normalized to UTC.
    """

    fetched_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Include articles fetched at or before this ISO 8601 date-time with Z or a
    numeric UTC offset; normalized to UTC.
    """

    include_total: bool
    """When true on the first page, count matching articles and return an exact total.

    Defaults to false; cursor pages do not recalculate totals.
    """

    min_relevance: Literal["low", "medium", "high"]
    """Beta.

    Return only articles at or above this relevance band for pir_id, or for any
    active PIR when pir_id is omitted. Excludes articles that have not been scored.
    """

    per_page: int
    """Number of articles per cursor page, from 1 to 100. Defaults to 20."""

    pir_id: str
    """Beta.

    Active Priority Intelligence Requirement to report, filter, and sort relevance
    by. Omit to use each article's most relevant active PIR. Returns a 400 error
    unless the PIR is active.
    """

    published_after: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Include articles published at or after this ISO 8601 date-time with Z or a
    numeric UTC offset; normalized to UTC.
    """

    published_before: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Include articles published at or before this ISO 8601 date-time with Z or a
    numeric UTC offset; normalized to UTC.
    """

    read: bool
    """Filter by read state.

    Accepts true, false, 1, or 0; omit to include read and unread articles.
    """

    search: str
    """
    NFC-normalized, trimmed literal substring filter on article titles; ASCII
    case-insensitive, from 1 to 500 characters.
    """

    severity: List[Literal["informational", "low", "medium", "high", "critical"]]
    """Beta.

    Repeatable intrinsic severity band filter. An article matches any selected band,
    the band reported as its severity. Excludes articles without a severity. Like
    the severity field, severity is reported only while the account has an active
    Priority Intelligence Requirement; otherwise no articles match.
    """

    sort: str
    """Sort by fetched_at, published_at, title, or relevance (beta).

    Prefix the field with - for descending order; defaults to -fetched_at.
    -relevance lists the most relevant articles first, by pir_id or by each
    article's most relevant active PIR, with unscored articles last.
    """

    source_type: Literal["curated", "custom"]
    """Filter by curated or custom feed source. Omit to include both source types."""

    tag: str
    """Legacy human-readable tag-value filter.

    Ignored when tag_id is supplied; prefer tag_id.
    """

    tag_applied_by: Literal["ai", "analyst", "system"]
    """Assignment provenance filter.

    When combined with tag_id or tag_category_id, the matching assignment must have
    this provenance.
    """

    tag_category: str
    """Legacy category-name disambiguator for tag.

    It has no effect without tag; prefer tag_category_id.
    """

    tag_category_id: SequenceNotStr[str]
    """Repeatable tag-category UUID filter.

    An article matches any selected category; when tag_id is also present, the tag
    and category groups are ANDed.
    """

    tag_id: SequenceNotStr[str]
    """Repeatable tag UUID filter. An article matches any selected tag."""
