# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from ..shared.certificate_request_type import CertificateRequestType

__all__ = ["OriginCACertificate"]


class OriginCACertificate(BaseModel):
    id: Optional[str] = None
    """The x509 serial number of the Origin CA certificate."""

    certificate: Optional[str] = None
    """The Origin CA certificate. Will be newline-encoded."""

    csr: Optional[str] = None
    """The Certificate Signing Request (CSR). Must be newline-encoded."""

    expires_on: Optional[str] = None
    """When the certificate will expire."""

    hostnames: Optional[List[str]] = None
    """
    Array of hostnames or wildcard names bound to the certificate. Hostnames must be
    fully qualified domain names (FQDNs) belonging to zones on your account (e.g.,
    `example.com` or `sub.example.com`). Wildcards are supported only as a `*.`
    prefix for a single level (e.g., `*.example.com`). Double wildcards
    (`*.*.example.com`) and interior wildcards (`foo.*.example.com`) are not
    allowed. The wildcard suffix must be a multi-label domain (`*.example.com` is
    valid, but `*.com` is not). Unicode/IDN hostnames are accepted and automatically
    converted to punycode.
    """

    request_type: Optional[CertificateRequestType] = None
    """
    Signature type desired on certificate ("origin-rsa" (rsa), "origin-ecc" (ecdsa),
    or "keyless-certificate" (for Keyless SSL servers).
    """

    requested_validity: Optional[Literal[7, 30, 90, 365, 730, 1095, 5475]] = None
    """The number of days for which the certificate was requested to be valid.

    Only returned in the Create Certificate response, where it echoes the requested
    value. Not returned when getting or listing certificates.
    """

    revoked_at: Optional[datetime] = None
    """When the certificate was revoked."""
