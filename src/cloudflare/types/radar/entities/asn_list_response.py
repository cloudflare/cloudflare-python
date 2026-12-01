# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["ASNListResponse", "ASN", "ASNEstimatedUsers"]


class ASNEstimatedUsers(BaseModel):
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

    aka: Optional[str] = None

    org_name: Optional[str] = FieldInfo(alias="orgName", default=None)

    website: Optional[str] = None


class ASNListResponse(BaseModel):
    asns: List[ASN]
