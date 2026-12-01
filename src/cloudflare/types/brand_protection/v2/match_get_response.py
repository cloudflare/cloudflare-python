# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["MatchGetResponse", "Match", "MatchPublicScans", "MatchMatchDetail"]


class MatchPublicScans(BaseModel):
    submission_id: str


class MatchMatchDetail(BaseModel):
    ai_verdict: Optional[Literal["confirmed", "rejected", "unavailable", "not_sent"]] = None

    dismissed: bool
    """Individual dismissed state for this specific match."""

    edit_distance: Optional[int] = None

    match_category: Optional[str] = None

    match_id: int
    """ID of the match. Accepted by the legacy `match_ids` format."""

    quality: Literal["high", "low"]

    query_id: int
    """ID of the domain query that produced this match."""

    query_tag: Optional[str] = None
    """Tag associated with the query, if one exists."""


class Match(BaseModel):
    ai_verdict: Optional[Literal["confirmed", "rejected", "unavailable", "not_sent"]] = None

    domain: str
    """The matched domain name."""

    edit_distance: Optional[int] = None

    first_seen: str
    """When the domain was matched.

    For multi-query requests, the most recent match time across the requested
    queries.
    """

    match_category: Optional[str] = None

    public_scans: Optional[MatchPublicScans] = None

    quality: Literal["high", "low"]

    registrar: Optional[str] = None
    """Registrar of the matched domain, if known."""

    scan_status: str

    scan_submission_id: Optional[int] = None

    source: Optional[str] = None

    dismissed: Optional[bool] = None
    """Whether the match is dismissed.

    Only present for single-query requests. For multi-query requests, use the
    dismissed field in each match_details entry.
    """

    domain_id: Optional[int] = None
    """ID of the matched domain.

    Present only when `include_domain_id=true`. Use it with `query_id` to dismiss or
    undismiss the match.
    """

    match_details: Optional[List[MatchMatchDetail]] = None
    """Per-match detail objects with query metadata and individual dismissed state.

    Only present when multiple query_ids are requested.
    """


class MatchGetResponse(BaseModel):
    matches: List[Match]

    total: int
    """Number of matching domains available for pagination.

    For requests with several `query_id` values, matches are deduplicated from at
    most 5,000 query-domain rows, so `total` can be lower than the actual number of
    matches.
    """
