# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["TrustSettingReplaceResponse"]


class TrustSettingReplaceResponse(BaseModel):
    grant_trust_to_all_accounts_in_org: bool
    """
    Whether all accounts in the organization are trusted to use this account's
    cross-account Access resources.
    """

    trusting_accounts: Optional[List[str]] = None
    """
    Explicit account IDs trusted to use this account's cross-account Access
    resources. At most 100 unique valid account IDs are accepted. Omitted from
    responses when empty.
    """
