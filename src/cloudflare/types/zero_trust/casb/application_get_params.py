# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["ApplicationGetParams"]


class ApplicationGetParams(TypedDict, total=False):
    account_id: Required[str]

    environment: Literal["fedramp", "standard"]
    """Environment to request (standard, fedramp).

    The result follows the account's FedRAMP entitlement: FedRAMP-enabled accounts
    always receive FedRAMP applications and other accounts receive standard
    applications. Any other non-empty value returns 400.
    """
