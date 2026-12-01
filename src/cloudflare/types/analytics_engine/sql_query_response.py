# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List

from ..._models import BaseModel

__all__ = ["SqlQueryResponse", "Meta"]


class Meta(BaseModel):
    name: str
    """Column name."""

    type: str
    """Column data type."""


class SqlQueryResponse(BaseModel):
    """Response structure when FORMAT JSON is specified in the query.

    Contains the query result rows, column metadata, and a row count.
    """

    data: List[Dict[str, object]]
    """Array of result rows.

    Each row is an object with keys corresponding to the selected columns.
    """

    meta: List[Meta]
    """Column metadata describing the name and type of each column in the result set."""

    rows: int
    """Total number of rows in the result set."""
