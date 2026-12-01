# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["SecurityTXTGetResponse"]


class SecurityTXTGetResponse(BaseModel):
    """Configuration of the zone security.txt file"""

    contact: List[str]
    """Methods that researchers should use for reporting vulnerabilities.

    Can be a URI for an email address, phone number, or URL.
    """

    expires: datetime
    """
    RFC3339-formatted date and time string indicating the time that, after which,
    the contents of the security.txt file should be considered stale. It is
    recommended that this value is less than a year into the future.
    """

    acknowledgments: Optional[List[str]] = None
    """Link(s) to a page where security researchers are recognised for their reports."""

    canonical: Optional[List[str]] = None
    """Canonical URI where the security.txt file is located."""

    enabled: Optional[bool] = None
    """Whether or not to serve the security.txt file in this zone.

    If false, security.txt requests will pass through to the origin server.
    """

    encryption: Optional[List[str]] = None
    """
    URI(s) pointing to a location where an encryption key that researchers should
    use for encrypted communications can be retrieved. The key itself must not
    appear in this field.
    """

    hiring: Optional[List[str]] = None
    """Link(s) to any security-related job positions."""

    policy: Optional[List[str]] = None
    """Link(s) to where a vulnerability disclosure policy is located."""

    preferred_languages: Optional[str] = None
    """
    Comma-separated list of natural languages that are preferred when submitting
    security reports. Language codes should be as defined in RFC5646.
    """
