# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SearchGlobalParams"]


class SearchGlobalParams(TypedDict, total=False):
    query: Required[str]
    """String used to perform the search operation."""

    exclude: List[
        Literal[
            "ADM1S",
            "ASNS",
            "BOTS",
            "BOT_OPERATORS",
            "CERTIFICATE_AUTHORITIES",
            "CERTIFICATE_LOGS",
            "ORIGINS",
            "ORIGIN_REGIONS",
            "INDUSTRIES",
            "LOCATIONS",
            "NOTEBOOKS",
            "TLDS",
            "VERTICALS",
        ]
    ]
    """Search types excluded from results."""

    format: Literal["JSON", "CSV"]
    """Format in which results will be returned."""

    include: List[
        Literal[
            "ADM1S",
            "ASNS",
            "BOTS",
            "BOT_OPERATORS",
            "CERTIFICATE_AUTHORITIES",
            "CERTIFICATE_LOGS",
            "ORIGINS",
            "ORIGIN_REGIONS",
            "INDUSTRIES",
            "LOCATIONS",
            "NOTEBOOKS",
            "TLDS",
            "VERTICALS",
        ]
    ]
    """Search types included in results."""

    limit: int
    """Limits the number of objects returned in the response."""

    limit_per_group: Annotated[float, PropertyInfo(alias="limitPerGroup")]
    """Limits the number of objects per search category."""
