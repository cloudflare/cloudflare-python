# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["QueueListParams"]


class QueueListParams(TypedDict, total=False):
    account_id: Required[str]
    """A Resource identifier."""

    page: int
    """Page number of queues, starting at 1."""

    per_page: int
    """Number of queues per page.

    Takes precedence over the legacy perPage query parameter.
    """
