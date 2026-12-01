# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["ActiveAccountRegion"]


class ActiveAccountRegion(BaseModel):
    region_key: Optional[str] = None
    """
    The key of the account's active Data Localization Suite region, or `null` if the
    account has not selected a region.
    """
