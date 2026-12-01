# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ....._utils import PropertyInfo

__all__ = ["TraceListParams"]


class TraceListParams(TypedDict, total=False):
    account_id: Required[str]

    agent: str
    """Only include work in which an Agent with this gen_ai.agent.name took part.

    With service, both must match the same Agent.
    """

    cursor: str
    """Opaque cursor from result_info.cursors.after in the previous response.

    Send it with the same filters; its window replaces from and to.
    """

    from_: Annotated[int, PropertyInfo(alias="from")]
    """Start of the search window, as Unix epoch milliseconds.

    Defaults to 24 hours before to. Clamped to the 7-day retention boundary; the
    effective value is in result_info.from.
    """

    per_page: int
    """Maximum items to return per page. Defaults to 20."""

    service: str
    """Only include work in which an Agent of this Worker service took part."""

    to: int
    """End of the search window, as Unix epoch milliseconds. Defaults to now."""
