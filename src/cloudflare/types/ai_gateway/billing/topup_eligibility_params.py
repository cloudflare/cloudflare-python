# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["TopupEligibilityParams", "PaymentMethod"]


class TopupEligibilityParams(TypedDict, total=False):
    account_id: Required[str]

    contract_version: int
    """Not accepted: any value answers 400.

    Read the current eligibility with GET /topup/eligibility.
    """

    payment_methods: Iterable[PaymentMethod]
    """The account's payment methods.

    Omit it, or send an empty list, when there are none.
    """


class PaymentMethod(TypedDict, total=False):
    default: bool
    """Whether this is the account default payment method."""

    last_four: str
    """Last 4 digits, for display copy only."""

    type: str
    """Payment-method type.

    Absent or unrecognized is treated as non-card (does not error). Known values:
    PAYPAL, CREDIT_CARD, APPLE_PAY, GOOGLE_PAY, ACH_DIRECT_DEBIT, SEPA_DEBIT,
    CASHAPP, LINK, CRYPTO.
    """
