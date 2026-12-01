# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel

__all__ = ["EmailDetailsResponse"]


class EmailDetailsResponse(BaseModel):
    """Response body for the GET show-unsubscribe-details endpoint.

    All fields are populated.
    """

    id: Optional[str] = None
    """The unique identifier of a notification policy"""

    token: Optional[str] = None

    account_id: Optional[str] = None
    """The account id"""

    email: Optional[str] = None

    name: Optional[str] = None
    """Name of the policy."""
