# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel

__all__ = ["EmailUnsubscribeResponse"]


class EmailUnsubscribeResponse(BaseModel):
    """Response body for the POST unsubscribe endpoint.

    name and token are not returned.
    """

    id: Optional[str] = None
    """The unique identifier of a notification policy"""

    account_id: Optional[str] = None
    """The account id"""

    email: Optional[str] = None
