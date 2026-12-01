# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["LogListParams", "Filter"]


class LogListParams(TypedDict, total=False):
    account_id: Required[str]

    cached: bool

    direction: Literal["asc", "desc"]

    end_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    feedback: Literal[0, 1]

    filters: Iterable[Filter]

    max_cost: float

    max_duration: float

    max_tokens_in: float

    max_tokens_out: float

    max_total_tokens: float

    meta_info: bool

    min_cost: float

    min_duration: float

    min_tokens_in: float

    min_tokens_out: float

    min_total_tokens: float

    model: str
    """Model filter."""

    model_type: str

    order_by: Literal["created_at", "provider", "model", "model_type", "success", "cached"]

    order_by_direction: Literal["asc", "desc"]

    page: int
    """Page number, from 1.

    A high page reads every page before it again. To read further back in a listing
    sorted by created_at, ask for page 1 again with a created_at lt filter set to
    the created_at of the last log returned. Logs in the same millisecond as that
    log can be left out: to include them, set the filter 1 ms later and drop the
    logs already returned.
    """

    per_page: int

    provider: str

    request_content_type: str

    response_content_type: str

    search: str
    """Free-text search over log metadata."""

    start_date: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    success: bool


class Filter(TypedDict, total=False):
    key: Required[
        Literal[
            "id",
            "created_at",
            "request_content_type",
            "response_content_type",
            "request_type",
            "success",
            "cached",
            "provider",
            "model",
            "model_type",
            "cost",
            "tokens",
            "tokens_in",
            "tokens_out",
            "duration",
            "feedback",
            "event_id",
            "metadata.key",
            "metadata.value",
            "authentication",
            "wholesale",
            "compatibilityMode",
            "dlp_action",
            "user_agent",
        ]
    ]

    operator: Required[Literal["eq", "neq", "contains", "lt", "gt"]]

    value: Required[SequenceNotStr[Union[Optional[str], float, bool]]]
    """Filter values."""
