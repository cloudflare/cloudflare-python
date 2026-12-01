# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["KeylessCertificateListParams"]


class KeylessCertificateListParams(TypedDict, total=False):
    zone_id: Required[str]
    """Identifier."""

    page: int
    """Page number of Keyless SSL configurations, starting at 1."""

    per_page: int
    """Number of Keyless SSL configurations per page."""
