# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ....._models import BaseModel

__all__ = ["AssetSchemaListResponse", "AssetClass"]


class AssetClass(BaseModel):
    asset_class: str
    """Asset class identifier (PascalCase), e.g. AnthropicUser."""

    origin: Literal["system", "cloudflare", "custom"]
    """
    Who defines the asset class: `system` for built-in asset classes, `cloudflare`
    for asset types provided by Cloudflare, and `custom` for the account's own asset
    types.
    """

    id: Optional[str] = None
    """Unique identifier. Present for `cloudflare` and `custom` asset types."""

    display_name: Optional[str] = None
    """Human-readable name. Present for `cloudflare` and `custom` asset types."""

    version: Optional[int] = None
    """Current version. Present for `cloudflare` and `custom` asset types."""


class AssetSchemaListResponse(BaseModel):
    asset_classes: List[AssetClass]
    """Asset classes belonging to this vendor, sorted by asset_class."""

    vendor: str
    """Canonical vendor enum value, e.g. GOOGLE_WORKSPACE."""
