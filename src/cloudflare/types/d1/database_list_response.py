# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["DatabaseListResponse"]


class DatabaseListResponse(BaseModel):
    created_at: Optional[datetime] = None
    """Specifies the timestamp the resource was created as an ISO8601 string."""

    file_size: Optional[float] = None
    """The D1 database's size, in bytes."""

    jurisdiction: Optional[Literal["eu", "fedramp", "us"]] = None
    """Specify the location to restrict the D1 database to run and store data.

    If this option is present, the location hint is ignored.
    """

    name: Optional[str] = None
    """D1 database name."""

    num_tables: Optional[float] = None
    """The number of tables in the D1 database.

    This count is no longer accurate and should not be relied upon.
    """

    recommendation_count: Optional[int] = None
    """Number of current index recommendations for the database.

    To list them, use
    `GET /accounts/{account_id}/d1/insights/recommendations?database_id={database_id}`.

    Only returned when requested with `fields`. Left out of every database when D1
    Insights is turned off for the account, or when the count is unavailable, so a
    missing value means unknown, not `0`.
    """

    uuid: Optional[str] = None
    """D1 database identifier (UUID)."""

    version: Optional[str] = None
