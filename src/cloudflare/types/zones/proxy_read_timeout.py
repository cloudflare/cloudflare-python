# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ProxyReadTimeout"]


class ProxyReadTimeout(BaseModel):
    """Maximum time in seconds between two read operations from origin."""

    id: Literal["proxy_read_timeout"]
    """ID of the zone setting."""

    value: Union[str, float, bool, List[str], object]
    """Value of the zone setting, in seconds. Notes: Value must be between 1 and 6000"""

    editable: Optional[Literal[True, False]] = None
    """
    Whether or not this setting can be modified for this zone (based on your
    Cloudflare plan level).
    """

    modified_on: Optional[datetime] = None
    """last time this setting was modified."""
