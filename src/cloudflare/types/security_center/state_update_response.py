# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["StateUpdateResponse"]


class StateUpdateResponse(BaseModel):
    recent_dormant_reactivation: bool
    """
    Whether the account was recently reactivated from a dormant state (used to show
    the reactivation banner).
    """

    scans_enabled: bool
    """Whether on-demand and scheduled scans are enabled for the account."""
