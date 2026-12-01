# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["TopupStatusResponse"]


class TopupStatusResponse(BaseModel):
    payment_intent_id: str
    """Top-up identifier from the request."""

    status: Literal["completed", "pending"]
    """
    `completed` once the top-up payment is processed and its credits are added to
    the balance, `pending` until then.
    """
