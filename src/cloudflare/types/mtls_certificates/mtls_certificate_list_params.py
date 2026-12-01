# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, TypedDict

__all__ = ["MTLSCertificateListParams"]


class MTLSCertificateListParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    limit: int
    """Alias for per_page.

    Defaults to 50 when neither per_page nor limit is provided. Takes precedence
    over per_page. Values above 1000 are capped at 1000.
    """

    offset: int
    """Number of results to skip.

    Defaults to 0. Takes precedence over page, including when offset is 0.
    """

    page: int
    """Page number, starting at 1. Defaults to 1. Ignored when offset is provided."""

    per_page: int
    """Number of results per page.

    Defaults to 50 when neither per_page nor limit is provided. Ignored when limit
    is provided. Values above 1000 are capped at 1000.
    """

    type: List[Literal["custom", "gateway_managed", "access_managed"]]
    """Filters results by certificate type. Multiple types can be comma-separated."""
