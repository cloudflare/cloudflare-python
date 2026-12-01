# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ScriptCreateParams"]


class ScriptCreateParams(TypedDict, total=False):
    account_id: Required[str]
    """Account ID."""

    code: Required[str]
    """Function body executed against the selected library's runner."""

    browser: Literal["kitesurf"]
    """Rendering backend for this script.

    Set to `kitesurf` to run it on Kitesurf (beta), which supports CDP only and
    rejects `keep_alive`, `lab` and `recording`.
    """

    keep_alive: float
    """Keep-alive time in milliseconds"""

    lab: bool
    """Use experimental browser."""

    recording: bool
    """Record the browser session. Retrieve it with `GET /recording/:session_id`."""

    library: Literal["playwright", "puppeteer"]
    """Library the script runs with. Defaults to raw CDP when omitted."""

    api_timeout: Annotated[int, PropertyInfo(alias="timeout")]
    """Maximum script run time in milliseconds."""
