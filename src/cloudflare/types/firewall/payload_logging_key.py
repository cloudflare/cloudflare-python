# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["PayloadLoggingKey"]


class PayloadLoggingKey(BaseModel):
    public_key: str
    """
    Defines the X25519 public key, as standard base64 of exactly 32 bytes, that
    encrypts matched payloads. Cloudflare stores only the public key; keep the
    private key to decrypt logged payloads.
    """
