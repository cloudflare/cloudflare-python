# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["PreviewTokenCreateResponse"]


class PreviewTokenCreateResponse(BaseModel):
    cep_jwt: str
    """A signed JWT token used to authenticate the preview request."""
