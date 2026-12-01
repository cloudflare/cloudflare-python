# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["SecurityTXTUpdateParams"]


class SecurityTXTUpdateParams(TypedDict, total=False):
    zone_id: Required[str]
    """Identifier."""

    contact: Required[SequenceNotStr[str]]
    """Methods that researchers should use for reporting vulnerabilities.

    Can be a URI for an email address, phone number, or URL.
    """

    expires: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """
    RFC3339-formatted date and time string indicating the time that, after which,
    the contents of the security.txt file should be considered stale. It is
    recommended that this value is less than a year into the future.
    """

    acknowledgments: SequenceNotStr[str]
    """Link(s) to a page where security researchers are recognised for their reports."""

    canonical: SequenceNotStr[str]
    """Canonical URI where the security.txt file is located."""

    enabled: bool
    """Whether or not to serve the security.txt file in this zone.

    If false, security.txt requests will pass through to the origin server.
    """

    encryption: SequenceNotStr[str]
    """
    URI(s) pointing to a location where an encryption key that researchers should
    use for encrypted communications can be retrieved. The key itself must not
    appear in this field.
    """

    hiring: SequenceNotStr[str]
    """Link(s) to any security-related job positions."""

    policy: SequenceNotStr[str]
    """Link(s) to where a vulnerability disclosure policy is located."""

    preferred_languages: str
    """
    Comma-separated list of natural languages that are preferred when submitting
    security reports. Language codes should be as defined in RFC5646.
    """
