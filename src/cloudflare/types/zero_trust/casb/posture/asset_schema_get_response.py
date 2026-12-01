# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ....._models import BaseModel

__all__ = ["AssetSchemaGetResponse"]


class AssetSchemaGetResponse(BaseModel):
    asset_class: str
    """Asset class identifier (PascalCase), e.g. AnthropicApiKey."""

    origin: Literal["system", "cloudflare", "custom"]
    """
    Who defines the asset class: `system` for built-in asset classes, `cloudflare`
    for asset types provided by Cloudflare, and `custom` for the account's own asset
    types.
    """

    schema_: Dict[str, object] = FieldInfo(alias="schema")
    """
    Fields and related attributes a custom finding type may reference for this asset
    class, as a JSON Schema. Top-level properties are `asset` and, when related
    resources exist, `associated`.
    """

    id: Optional[str] = None
    """Unique identifier. Present for `cloudflare` and `custom` asset types."""

    content_schema: Optional[Dict[str, object]] = None
    """JSON Schema subset describing the content of each asset of this type.

    The top level is an `object` with `properties` and an optional `required` list.
    Property names must be 1 to 32 letters, digits or underscores. A property may be
    nullable by listing `null` alongside its type.
    """

    display_name: Optional[str] = None
    """Human-readable name. Present for `cloudflare` and `custom` asset types."""

    version: Optional[int] = None
    """Current version. Present for `cloudflare` and `custom` asset types."""
