# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ASNGetParams"]


class ASNGetParams(TypedDict, total=False):
    format: Literal["JSON", "CSV"]
    """Format in which results will be returned."""

    include_confidence_level: Annotated[bool, PropertyInfo(alias="includeConfidenceLevel")]
    """Include the traffic data confidence level in the response.

    Set to `false` to skip it and get a faster response.
    """
