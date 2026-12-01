# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Literal, TypeAlias

from ....._models import BaseModel

__all__ = ["ConfigCreateResponse", "UnionMember0", "UnionMember1", "UnionMember2"]


class UnionMember0(BaseModel):
    amount: float
    """Auto top-up amount in cents from the request."""

    threshold: float
    """Balance threshold in cents from the request."""


class UnionMember1(BaseModel):
    amount: float
    """Auto top-up amount in cents from the request."""

    status: Literal["configured"]
    """Auto top-up is saved."""

    threshold: float
    """Balance threshold in cents from the request."""


class UnionMember2(BaseModel):
    amount: float
    """Auto top-up amount in cents from the request."""

    client_secret: str
    """Client secret used to complete card authentication."""

    setup_intent_id: str
    """Card setup identifier to send back as `setup_intent_id` once authenticated."""

    status: Literal["requires_action"]
    """The card must be authenticated with `client_secret` before auto top-up is saved.

    Then send the request again with `setup_intent_id`.
    """

    threshold: float
    """Balance threshold in cents from the request."""


ConfigCreateResponse: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2]
