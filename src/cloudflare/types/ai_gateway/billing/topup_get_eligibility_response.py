# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = [
    "TopupGetEligibilityResponse",
    "AutoTopup",
    "AutoTopupConfig",
    "AutoTopupLimits",
    "ManualTopup",
    "ManualTopupLimits",
    "PaymentMethod",
]


class AutoTopupConfig(BaseModel):
    """Configured threshold and amount.

    Null unless `state` is `active` or `needs_confirmation`.
    """

    amount_cents: int
    """Amount in cents that each auto top-up adds."""

    threshold_cents: int
    """Balance threshold in cents that triggers an auto top-up."""


class AutoTopupLimits(BaseModel):
    """Allowed auto top-up values."""

    amount_max_cents: int
    """Maximum auto top-up amount in cents."""

    amount_min_cents: int
    """Minimum auto top-up amount in cents."""

    threshold_min_cents: int
    """Minimum threshold in cents."""


class AutoTopup(BaseModel):
    """Auto top-up state."""

    can_configure: bool
    """Whether auto top-up can be set up or changed now."""

    config: Optional[AutoTopupConfig] = None
    """Configured threshold and amount.

    Null unless `state` is `active` or `needs_confirmation`.
    """

    limits: AutoTopupLimits
    """Allowed auto top-up values."""

    payment_method_id: Optional[str] = None
    """Payment method auto top-up charges or, once stopped, the one it stopped on.

    Null when there is none to name.
    """

    state: Literal["first_topup_required", "not_configured", "active", "needs_confirmation", "stopped"]
    """`first_topup_required`: auto top-up can be set up after the first manual top-up.

    `not_configured`: auto top-up is off. `active`: auto top-up is on.
    `needs_confirmation`: auto top-up is on, but its card has to be confirmed or
    replaced. `stopped`: auto top-up was turned off; `stopped_reason` says why, when
    known.
    """

    stopped_reason: Optional[
        Literal[
            "payment_method_removed",
            "payment_method_changed",
            "expired_card",
            "payment_method_not_supported",
            "prepaid_card_not_supported",
            "payment_declined",
            "amount_out_of_range",
        ]
    ] = None
    """Why auto top-up stopped.

    Present only when `state` is `stopped` and the reason is known.
    """


class ManualTopupLimits(BaseModel):
    """Allowed manual top-up amounts."""

    currency: Literal["USD"]
    """Currency of the amounts. Always `USD`."""

    max_cents: int
    """Maximum top-up amount in cents."""

    min_cents: int
    """Minimum top-up amount in cents."""


class ManualTopup(BaseModel):
    """Manual top-up availability."""

    available: bool
    """Whether a manual top-up can be made now. True only when `status` is `ready`."""

    default_payment_method_id: Optional[str] = None
    """
    Payment method to preselect: the default when it can pay, otherwise the first
    that can. Null when none can.
    """

    limits: ManualTopupLimits
    """Allowed manual top-up amounts."""


class PaymentMethod(BaseModel):
    id: str
    """Payment method identifier."""

    is_default: bool
    """Whether this is the account's default payment method."""

    type: Literal["card", "apple_pay", "google_pay", "link", "paypal", "other"]
    """Payment method type.

    A card saved in a wallet has the wallet type and its card details. `link` is a
    card saved with Link, which has card details, or a Link payment that no card
    funds, which has none.
    """

    usable: bool
    """Whether this payment method can pay for a top-up."""

    brand: Optional[str] = None
    """Card brand. Present for cards, including cards saved in a wallet."""

    exp_month: Optional[int] = None
    """Expiration month, 1 to 12.

    Present for cards, including cards saved in a wallet.
    """

    exp_year: Optional[int] = None
    """Four-digit expiration year.

    Present for cards, including cards saved in a wallet.
    """

    last4: Optional[str] = None
    """Last 4 digits. Present for cards, including cards saved in a wallet."""

    unusable_reason: Optional[
        Literal["payment_method_not_supported", "expired_card", "prepaid_card_not_supported", "card_not_3ds_capable"]
    ] = None
    """Why this payment method can't pay for a top-up.

    Present only when `usable` is false.
    """


class TopupGetEligibilityResponse(BaseModel):
    auto_topup: AutoTopup
    """Auto top-up state."""

    contract_version: Literal[2]
    """Response contract version. Always `2`."""

    evaluated_at: datetime
    """When eligibility was evaluated, as an ISO 8601 timestamp."""

    manual_topup: ManualTopup
    """Manual top-up availability."""

    payment_methods: List[PaymentMethod]
    """The account's payment methods, and whether each can pay for a top-up."""

    reason: Literal[
        "NONE",
        "CONTRACT_BILLING",
        "ACCOUNT_RESTRICTED",
        "ELIGIBILITY_UNAVAILABLE",
        "NO_ELIGIBLE_PAYMENT_METHOD",
        "DAILY_LIMIT_REACHED",
    ]
    """What prevents a manual top-up, or `NONE`.

    `CONTRACT_BILLING`: the account is billed by contract. `ACCOUNT_RESTRICTED`: the
    account is restricted. `ELIGIBILITY_UNAVAILABLE`: eligibility could not be
    determined. `NO_ELIGIBLE_PAYMENT_METHOD`: no payment method can pay for a
    top-up. `DAILY_LIMIT_REACHED`: the account reached its daily top-up limit.
    """

    status: Literal["ready", "blocked", "unavailable"]
    """
    `ready` when a manual top-up is available, `blocked` when `reason` prevents one,
    or `unavailable` when eligibility could not be determined and the request can be
    retried.
    """
