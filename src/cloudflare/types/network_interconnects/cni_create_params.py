# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["CNICreateParams", "Magic", "BGP"]


class CNICreateParams(TypedDict, total=False):
    account_id: Required[str]
    """Customer account tag"""

    account: Required[str]
    """Customer account tag"""

    interconnect: Required[str]

    magic: Required[Magic]

    bgp: Optional[BGP]
    """BGP Control settings.

    For GCP CNIs, omitting this field or setting it to null enables BGP with the
    Google ASN and AdvertiseOnly mode by default. For other CNI types, omission or
    null leaves BGP disabled.
    """


class Magic(TypedDict, total=False):
    conduit_name: Required[str]

    description: Required[str]

    mtu: Required[int]


class BGP(TypedDict, total=False):
    """BGP Control settings.

    For GCP CNIs, omitting this field or setting it to null enables BGP with the Google ASN and AdvertiseOnly mode by default. For other CNI types, omission or null leaves BGP disabled.
    """

    customer_asn: Required[int]
    """ASN used on the customer end of the BGP session"""

    extra_prefixes: Required[SequenceNotStr[str]]
    """
    Extra set of static prefixes to advertise to the customer's end of the session
    Prefixes containing host bits will be normalized to contain network bits only.
    Duplicates are not allowed.
    """

    md5_key: Optional[str]
    """MD5 key to use for session authentication.

    Note that _this is not a security measure_. MD5 is not a valid security
    mechanism, and the key is not treated as a secret value. This is _only_
    supported for preventing misconfiguration, not for defending against malicious
    attacks.

    The MD5 key, if set, must be of non-zero length and consist only of the
    following types of character:

    - ASCII alphanumerics: `[a-zA-Z0-9]`
    - Special characters in the set `'!@#$%^&*()+[]{}<>/.,;:_-~`= \\||`

    In other words, MD5 keys may contain any printable ASCII character aside from
    newline (0x0A), quotation mark (`"`), vertical tab (0x0B), carriage return
    (0x0D), tab (0x09), form feed (0x0C), and the question mark (`?`). Requests
    specifying an MD5 key with one or more of these disallowed characters will be
    rejected.
    """
