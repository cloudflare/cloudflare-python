# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ......_models import BaseModel

__all__ = ["ByDatasetListResponse", "Indicator", "IndicatorRelatedEvent", "IndicatorTag", "Pagination"]


class IndicatorRelatedEvent(BaseModel):
    dataset_id: str = FieldInfo(alias="datasetId")

    event_id: str = FieldInfo(alias="eventId")

    event_date: Optional[str] = FieldInfo(alias="eventDate", default=None)
    """ISO 8601 date of the related event.

    Null for legacy relationships created before event-date tracking was added.
    """


class IndicatorTag(BaseModel):
    category_id: Optional[str] = FieldInfo(alias="categoryId", default=None)
    """The UUID of the tag category, or null when the tag is uncategorized."""

    category_name: Optional[str] = FieldInfo(alias="categoryName", default=None)

    uuid: Optional[str] = None

    value: Optional[str] = None


class Indicator(BaseModel):
    created_at: datetime = FieldInfo(alias="createdAt")

    indicator_type: str = FieldInfo(alias="indicatorType")

    updated_at: datetime = FieldInfo(alias="updatedAt")

    uuid: str

    value: str

    dataset_id: Optional[str] = FieldInfo(alias="datasetId", default=None)
    """The dataset ID this indicator belongs to. Included in list responses."""

    related_events: Optional[List[IndicatorRelatedEvent]] = FieldInfo(alias="relatedEvents", default=None)
    """Related events, capped by `relatedEventsLimit` (default 2).

    Check `relatedEventsHasMore` to detect a capped list; pass
    `relatedEventsLimit=-1` to retrieve all of them.
    """

    related_events_has_more: Optional[bool] = FieldInfo(alias="relatedEventsHasMore", default=None)
    """
    True when this indicator appears in more events than `relatedEvents` contains
    because `relatedEventsLimit` capped the list. Pass `relatedEventsLimit=-1` to
    retrieve every related event.
    """

    tags: Optional[List[IndicatorTag]] = None

    tlp: Optional[str] = None
    """Traffic Light Protocol designation.

    UPPERCASE. Possible values: CLEAR, GREEN, AMBER, AMBER-STRICT, RED, PURPLE. Null
    when not set.
    """


class Pagination(BaseModel):
    page: float

    page_size: float = FieldInfo(alias="pageSize")

    total_count: float = FieldInfo(alias="totalCount")

    total_pages: float = FieldInfo(alias="totalPages")


class ByDatasetListResponse(BaseModel):
    indicators: List[Indicator]

    pagination: Pagination

    failed_shard_count: Optional[float] = FieldInfo(alias="failedShardCount", default=None)
    """Number of shards that failed or timed out. Present only with partialResults."""

    partial_results: Optional[bool] = FieldInfo(alias="partialResults", default=None)
    """Present and true when one or more shards failed or timed out.

    Indicators from those shards may be missing from this page and from totalCount.
    """
