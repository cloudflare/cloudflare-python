# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["ASNGetResponse", "ASN", "ASNEstimatedUsers", "ASNEstimatedUsersLocation", "ASNRelated"]


class ASNEstimatedUsersLocation(BaseModel):
    location_alpha2: str = FieldInfo(alias="locationAlpha2")

    location_name: str = FieldInfo(alias="locationName")

    estimated_users: Optional[int] = FieldInfo(alias="estimatedUsers", default=None)
    """Estimated users per location."""


class ASNEstimatedUsers(BaseModel):
    locations: List[ASNEstimatedUsersLocation]

    estimated_users: Optional[int] = FieldInfo(alias="estimatedUsers", default=None)
    """Total estimated users."""


class ASNRelated(BaseModel):
    asn: int

    category: Optional[Literal["ACCESS_ISP", "HOSTING_CLOUD_CONTENT", "ORGANIZATION"]] = None
    """
    Inferred network type of the AS: `ACCESS_ISP` (networks connecting end users,
    plus transit), `HOSTING_CLOUD_CONTENT` (hosting providers, clouds and CDNs) or
    `ORGANIZATION` (enterprises, universities, governments, banks and IXP route
    servers). `null` when the AS is not classified.
    """

    name: str

    aka: Optional[str] = None

    estimated_users: Optional[int] = FieldInfo(alias="estimatedUsers", default=None)
    """Total estimated users."""


class ASN(BaseModel):
    asn: int

    category: Optional[Literal["ACCESS_ISP", "HOSTING_CLOUD_CONTENT", "ORGANIZATION"]] = None
    """
    Inferred network type of the AS: `ACCESS_ISP` (networks connecting end users,
    plus transit), `HOSTING_CLOUD_CONTENT` (hosting providers, clouds and CDNs) or
    `ORGANIZATION` (enterprises, universities, governments, banks and IXP route
    servers). `null` when the AS is not classified.
    """

    country: str

    country_name: str = FieldInfo(alias="countryName")

    estimated_users: ASNEstimatedUsers = FieldInfo(alias="estimatedUsers")

    name: str

    org_name: str = FieldInfo(alias="orgName")

    related: List[ASNRelated]

    source: str
    """Regional Internet Registry."""

    website: str

    aka: Optional[str] = None

    confidence_level: Optional[int] = FieldInfo(alias="confidenceLevel", default=None)
    """Omitted when `includeConfidenceLevel` is `false`."""


class ASNGetResponse(BaseModel):
    asn: ASN
