# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, TypedDict

__all__ = ["DatabaseListParams"]


class DatabaseListParams(TypedDict, total=False):
    account_id: Required[str]
    """Account identifier tag."""

    fields: List[
        Literal[
            "uuid", "name", "created_at", "version", "jurisdiction", "num_tables", "file_size", "recommendation_count"
        ]
    ]
    """Comma-separated list of fields to include for each database.

    When omitted, every field except `recommendation_count` is returned.
    """

    name: str
    """a database name to search for."""

    page: float
    """Page number of paginated results."""

    per_page: float
    """Number of items per page."""
