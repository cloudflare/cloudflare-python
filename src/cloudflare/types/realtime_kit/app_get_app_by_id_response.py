# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["AppGetAppByIDResponse", "Data"]


class Data(BaseModel):
    id: Optional[str] = None

    created_at: Optional[datetime] = None

    name: Optional[str] = None


class AppGetAppByIDResponse(BaseModel):
    data: Optional[Data] = None

    success: Optional[bool] = None
