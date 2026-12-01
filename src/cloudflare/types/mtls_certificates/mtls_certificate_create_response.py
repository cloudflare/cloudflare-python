# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["MTLSCertificateCreateResponse"]


class MTLSCertificateCreateResponse(BaseModel):
    id: Optional[str] = None
    """Certificate identifier tag."""

    ca: Optional[bool] = None
    """Indicates whether the certificate is a CA or leaf certificate."""

    certificates: Optional[str] = None
    """The uploaded root CA certificate.

    Responses return the certificates as Cloudflare stores them, re-encoded as PEM,
    not byte for byte as uploaded. Each certificate block ends with a newline,
    base64 lines are wrapped at 64 characters, text between blocks is dropped, and a
    chain may be reordered. Compare certificates by their decoded content rather
    than as strings.
    """

    expires_on: Optional[datetime] = None
    """When the certificate expires."""

    issuer: Optional[str] = None
    """The certificate authority that issued the certificate."""

    name: Optional[str] = None
    """Optional unique name for the certificate. Only used for human readability."""

    serial_number: Optional[str] = None
    """The certificate serial number."""

    signature: Optional[str] = None
    """The type of hash used for the certificate."""

    type: Optional[Literal["custom", "gateway_managed", "access_managed"]] = None
    """The type of the certificate, indicating how it was created and who manages it."""

    updated_at: Optional[datetime] = None
    """This is the time the certificate was updated."""

    uploaded_on: Optional[datetime] = None
    """This is the time the certificate was uploaded."""
