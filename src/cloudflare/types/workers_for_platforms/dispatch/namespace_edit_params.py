# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["NamespaceEditParams"]


class NamespaceEditParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    name: str
    """The name of the dispatch namespace.

    If set, must match the namespace's current name. Dispatch namespaces cannot be
    renamed.
    """

    trusted_workers: bool
    """Whether the Workers in the namespace are executed in a "trusted" manner.

    When a Worker is trusted, it has access to the shared caches for the zone in the
    Cache API, and has access to the `request.cf` object on incoming Requests. When
    a Worker is untrusted, caches are not shared across the zone, and `request.cf`
    is undefined. By default, Workers in a namespace are "untrusted".
    """
