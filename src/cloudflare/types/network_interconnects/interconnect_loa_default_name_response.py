# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["InterconnectLOADefaultNameResponse"]


class InterconnectLOADefaultNameResponse(BaseModel):
    name: str
    """The default customer name for the interconnect"""
