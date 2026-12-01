# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["PreviewTokenCreateParams"]


class PreviewTokenCreateParams(TypedDict, total=False):
    act: Required[str]
    """The preview action type.

    Required for request parsing but not used in token generation. Typically set to
    "preview".
    """

    target: Required[str]
    """The target custom page type to preview (e.g.

    "block:waf"). Encoded as the "endpoint" claim in the resulting JWT.
    """

    url: Required[str]
    """The URL of the custom page content to preview.

    Encoded as the "zone" claim in the resulting JWT.
    """

    account_id: str
    """The Account ID to use for this endpoint. Mutually exclusive with the Zone ID."""

    zone_id: str
    """The Zone ID to use for this endpoint. Mutually exclusive with the Account ID."""
