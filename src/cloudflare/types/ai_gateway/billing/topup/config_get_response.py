# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ....._models import BaseModel

__all__ = ["ConfigGetResponse"]


class ConfigGetResponse(BaseModel):
    amount: Optional[float] = None
    """Amount in cents that each auto top-up adds. 0 when auto top-up is off."""

    threshold: Optional[float] = None
    """Balance threshold in cents that triggers an auto top-up.

    0 when auto top-up is off.
    """

    disabled_reason: Optional[str] = FieldInfo(alias="disabledReason", default=None)
    """Why auto top-up was stopped. Present only once it stopped."""

    error: Optional[str] = None
    """Message from the failure that stopped auto top-up.

    Present only once it stopped.
    """

    last_failed_at: Optional[float] = FieldInfo(alias="lastFailedAt", default=None)
    """When auto top-up was stopped, as a Unix timestamp in milliseconds.

    Present only once it stopped.
    """
