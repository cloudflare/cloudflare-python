# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RegionUpdateParams"]


class RegionUpdateParams(TypedDict, total=False):
    account_id: Required[str]
    """Cloudflare account ID"""

    region_key: Required[str]
    """The key of a Data Localization Suite region."""
