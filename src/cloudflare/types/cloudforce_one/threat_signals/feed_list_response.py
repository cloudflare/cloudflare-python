# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["FeedListResponse", "Feed"]


class Feed(BaseModel):
    id: str

    category_id: Optional[str] = None
    """Feed category identifier. Null when unset."""

    category_name: Optional[str] = None
    """Display name of the feed category. Null when unset or unresolvable."""

    created_at: str

    curated_feed_id: Optional[str] = None
    """Curated catalog feed this subscription was created from. Null for custom feeds."""

    display_name: Optional[str] = None

    enabled: bool

    last_polled_at: Optional[str] = None

    poll_interval_s: int

    source_type: str
    """`custom` for a feed added by URL, `curated` for a curated catalog feed."""

    status: str
    """Polling health: `active`, or `error` after a failed poll."""

    subscribed_at: Optional[str] = None

    tagging_enabled: bool
    """When enabled, new articles from this feed are tagged automatically by AI.

    Changes apply to articles processed afterwards.
    """

    title: Optional[str] = None

    updated_at: str

    url: str


class FeedListResponse(BaseModel):
    count: int
    """Number of feeds on this page."""

    custom_feed_count: int
    """The current count of custom feeds for the account."""

    custom_feed_limit: int
    """The resolved custom feed limit for the account."""

    feeds: List[Feed]

    page: int

    per_page: int

    total_count: int
