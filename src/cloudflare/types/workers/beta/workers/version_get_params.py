# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["VersionGetParams"]


class VersionGetParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    worker_id: Required[str]
    """Identifier for the Worker, which can be ID or name."""

    include: Literal["modules", "modules,sourcemaps"]
    """Optional properties to include in the response.

    `modules` includes the `modules` property, which contains code and may add
    several megabytes to the response size. `modules,sourcemaps` also includes the
    version's source maps in `modules`.
    """
