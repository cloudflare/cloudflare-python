# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import TypeAlias

from ...._models import BaseModel

__all__ = ["QueryListResponse", "QueryListResponseItem"]


class QueryListResponseItem(BaseModel):
    id: int
    """Unique identifier for the saved query"""

    account_id: int
    """Account ID"""

    alert_enabled: bool
    """Send an hourly notification when new events match this saved view.

    Receive it by adding the view to a Threat Events saved query notification
    policy.
    """

    alert_rollup_enabled: bool
    """Deprecated: saved-query alerting and rules were removed. Always false."""

    created_at: str
    """Creation timestamp"""

    name: str
    """Name of the saved query"""

    query_json: str
    """JSON string containing the query parameters"""

    rule_enabled: bool
    """Deprecated: saved-query alerting and rules were removed. Always false."""

    updated_at: str
    """Last update timestamp"""

    user_email: str
    """Email of the user who created the query"""

    custom_threat_feed_id: Optional[int] = None
    """Deprecated: saved-query alerting and rules were removed. Always null."""

    rule_list_id: Optional[str] = None
    """Deprecated: saved-query alerting and rules were removed. Always null."""

    rule_scope: Optional[str] = None
    """Deprecated: saved-query alerting and rules were removed. Always null."""


QueryListResponse: TypeAlias = List[QueryListResponseItem]
