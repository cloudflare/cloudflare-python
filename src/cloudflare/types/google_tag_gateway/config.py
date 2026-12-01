# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["Config"]


class Config(BaseModel):
    """Google Tag Gateway configuration for a zone."""

    enabled: bool
    """Enables or disables Google Tag Gateway for this zone."""

    endpoint: str
    """Specifies the endpoint path for proxying Google Tag Manager requests.

    Use an absolute path starting with '/', with no nested paths and alphanumeric
    characters only (e.g. /metrics).
    """

    measurement_id: str = FieldInfo(alias="measurementId")
    """Specify the Google Tag Manager container or measurement ID (e.g.

    GTM-XXXXXXX or G-XXXXXXXXXX).
    """

    hide_original_ip: Optional[bool] = FieldInfo(alias="hideOriginalIp", default=None)
    """Deprecated.

    This value is stored but has no effect on traffic. Optional in requests: if
    omitted, the previously stored value is kept. Responses always include it.
    """

    set_up_tag: Optional[bool] = FieldInfo(alias="setUpTag", default=None)
    """Set up the associated Google Tag on the zone automatically when enabled."""
