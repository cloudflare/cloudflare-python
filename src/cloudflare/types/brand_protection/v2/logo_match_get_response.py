# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["LogoMatchGetResponse", "Match"]


class Match(BaseModel):
    id: int
    """ID of the logo match."""

    domain: Optional[str] = None
    """Domain where the matching image was found, if known."""

    matched_at: Optional[str] = None
    """When the match was recorded."""

    query_id: int
    """ID of the logo query that produced this match."""

    registrar: Optional[str] = None
    """Registrar of `domain`, if known."""

    similarity_score: float
    """Visual similarity between the matched image and the query logo.

    Higher is closer.
    """

    url_scan_id: Optional[str] = None

    content_type: Optional[str] = None
    """MIME type of the matched image (only present when download=true)"""

    image_data: Optional[str] = None
    """Base64-encoded matched image (only present when download=true)"""


class LogoMatchGetResponse(BaseModel):
    matches: List[Match]

    total: int
