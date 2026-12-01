# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ScriptExecuteParams"]


class ScriptExecuteParams(TypedDict, total=False):
    account_id: Required[str]
    """Account ID."""

    code: Required[str]
    """Function body executed against the selected library's runner."""

    library: Literal["playwright", "puppeteer"]
    """Library the script runs with. Defaults to raw CDP when omitted."""

    target_id: Annotated[str, PropertyInfo(alias="targetId")]
    """Page target the script attaches to. Defaults to the session's first page."""

    api_timeout: Annotated[int, PropertyInfo(alias="timeout")]
    """Maximum script run time in milliseconds."""
