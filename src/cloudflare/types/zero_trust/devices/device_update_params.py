# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Required, TypedDict

__all__ = ["DeviceUpdateParams"]


class DeviceUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    tags: Dict[str, str]
    """Replaces all tags assigned to the physical device.

    An empty object removes all tags.
    """
