# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "SearchGlobalResponse",
    "Search",
    "SearchEntity",
    "SearchEntityUnionMember0",
    "SearchEntityUnionMember1",
    "SearchEntityUnionMember1Parent",
]


class SearchEntityUnionMember0(BaseModel):
    aka: Optional[str] = None
    """Alternative name of the AS."""

    asn: int
    """AS number."""

    category: Optional[Literal["ACCESS_ISP", "HOSTING_CLOUD_CONTENT", "ORGANIZATION"]] = None
    """
    Inferred network type of the AS: `ACCESS_ISP` (networks connecting end users,
    plus transit), `HOSTING_CLOUD_CONTENT` (hosting providers, clouds and CDNs) or
    `ORGANIZATION` (enterprises, universities, governments, banks and IXP route
    servers). `null` when the AS is not classified.
    """

    country: Optional[str] = None
    """Alpha-2 code of the country or territory where the AS is registered."""

    name: Optional[str] = None
    """AS name."""


class SearchEntityUnionMember1Parent(BaseModel):
    """Parent geolocation (country for `adm1`, `adm1` for `adm2`)."""

    code: Optional[str] = None
    """Code of the parent: alpha-2 code for a country, subdivision code for an `adm1`."""

    name: str
    """Localized name of the parent geolocation."""

    type: str
    """Type of the parent geolocation, such as `COUNTRY` or `ADM1`."""


class SearchEntityUnionMember1(BaseModel):
    geo_id: str = FieldInfo(alias="geoId")
    """GeoNames ID of the geolocation."""

    name: str
    """Localized name of the geolocation."""

    parent: Optional[SearchEntityUnionMember1Parent] = None
    """Parent geolocation (country for `adm1`, `adm1` for `adm2`)."""


SearchEntity: TypeAlias = Union[Optional[SearchEntityUnionMember0], Optional[SearchEntityUnionMember1]]


class Search(BaseModel):
    code: str

    name: str

    type: str

    entity: Optional[SearchEntity] = None
    """Matched entity: an AS for `asn` results, a geolocation for `adm1` and `adm2`.

    Null for other types.
    """


class SearchGlobalResponse(BaseModel):
    search: List[Search]
