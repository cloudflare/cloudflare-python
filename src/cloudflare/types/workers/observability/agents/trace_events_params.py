# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ....._utils import PropertyInfo

__all__ = ["TraceEventsParams"]


class TraceEventsParams(TypedDict, total=False):
    account_id: Required[str]

    cursor: str
    """Opaque cursor from result_info.cursors.after in the previous response.

    Send it with the same filters; its window replaces from and to.
    """

    from_: Annotated[int, PropertyInfo(alias="from")]
    """Optional.

    Narrows the search, which by default covers the full 7-day retention, so any
    retained Trace ID can be fetched without a window. Start as Unix epoch
    milliseconds; the effective value is in result_info.from.
    """

    per_page: int
    """Maximum items to return per page. Defaults to 100."""

    to: int
    """Optional. Narrows the search; end as Unix epoch milliseconds. Defaults to now."""
