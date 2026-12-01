# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["TrustSettingReplaceParams"]


class TrustSettingReplaceParams(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    grant_trust_to_all_accounts_in_org: Required[bool]
    """
    Whether all accounts in the organization are trusted to use this account's
    cross-account Access resources.
    """

    trusting_accounts: SequenceNotStr[str]
    """
    Explicit account IDs trusted to use this account's cross-account Access
    resources. At most 100 unique valid account IDs are accepted. Omitted from
    responses when empty.
    """
