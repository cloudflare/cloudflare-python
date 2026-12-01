# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel

__all__ = ["OverrideCodeCreateResponse"]


class OverrideCodeCreateResponse(BaseModel):
    code: str
    """Uninstall protection override code."""
