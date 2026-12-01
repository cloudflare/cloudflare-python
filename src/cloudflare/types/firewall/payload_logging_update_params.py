# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["PayloadLoggingUpdateParams"]


class PayloadLoggingUpdateParams(TypedDict, total=False):
    public_key: Required[str]
    """
    Defines the X25519 public key, as standard base64 of exactly 32 bytes, that
    encrypts matched payloads. Cloudflare stores only the public key; keep the
    private key to decrypt logged payloads.
    """

    account_id: str
    """The Account ID to use for this endpoint. Mutually exclusive with the Zone ID."""

    zone_id: str
    """The Zone ID to use for this endpoint. Mutually exclusive with the Account ID."""
