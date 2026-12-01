# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["SubmissionCreateResponse", "Result"]


class Result(BaseModel):
    id: str

    accepted: bool

    error: Optional[str] = None


class SubmissionCreateResponse(BaseModel):
    results: List[Result]
