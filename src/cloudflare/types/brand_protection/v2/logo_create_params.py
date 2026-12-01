# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["LogoCreateParams"]


class LogoCreateParams(TypedDict, total=False):
    account_id: Required[str]

    image_data: Required[str]
    """Base64 encoded image data.

    Can include data URI prefix (e.g., 'data:image/png;base64,...') or just the
    base64 string. Supported formats: PNG, JPEG, GIF, WebP, BMP, and SVG. ICO is
    also accepted when the data includes a `data:image/x-icon;base64,` prefix.
    """

    similarity_threshold: Required[float]
    """Minimum similarity score (0-1) required for visual matches"""

    tag: Required[str]
    """Name of the logo query. Must be unique among the account's logo queries."""

    search_lookback: bool
    """
    If true, also search previously scanned images for matches above the similarity
    threshold. Defaults to `true`.
    """
