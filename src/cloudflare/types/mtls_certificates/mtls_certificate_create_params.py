# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["MTLSCertificateCreateParams"]


class MTLSCertificateCreateParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    ca: Required[bool]
    """Indicates whether the certificate is a CA or leaf certificate."""

    certificates: Required[str]
    """The uploaded root CA certificate.

    Responses return the certificates as Cloudflare stores them, re-encoded as PEM,
    not byte for byte as uploaded. Each certificate block ends with a newline,
    base64 lines are wrapped at 64 characters, text between blocks is dropped, and a
    chain may be reordered. Compare certificates by their decoded content rather
    than as strings.
    """

    name: str
    """Optional unique name for the certificate. Only used for human readability."""

    private_key: str
    """The private key for the certificate.

    This field is only needed for specific use cases such as using a custom
    certificate with Zero Trust's block page.
    """
