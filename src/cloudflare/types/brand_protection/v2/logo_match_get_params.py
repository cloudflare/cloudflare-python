# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["LogoMatchGetParams"]


class LogoMatchGetParams(TypedDict, total=False):
    account_id: Required[str]

    query_id: Required[str]
    """ID of the logo query whose matches to list."""

    download: str
    """
    Set to `true` to include each matched image as base64 data in `image_data`, with
    its MIME type in `content_type`.
    """

    limit: str
    """Maximum number of matches to return. Defaults to 50."""

    offset: str
    """Number of matches to skip, for pagination. Defaults to 0."""

    order: Literal["asc", "desc"]
    """Sort direction: `asc` or `desc`. Defaults to `desc`."""

    order_by: Annotated[Literal["matchedAt", "domain", "similarityScore", "registrar"], PropertyInfo(alias="orderBy")]
    """Field to sort by: `matchedAt`, `domain`, `similarityScore`, or `registrar`.

    Defaults to `matchedAt`.
    """
