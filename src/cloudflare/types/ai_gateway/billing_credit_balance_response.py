# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BillingCreditBalanceResponse", "PaymentMethod", "TopupConfig"]


class PaymentMethod(BaseModel):
    """The default payment method's card.

    Null when there is no default, it isn't a card, or it couldn't be read.
    """

    brand: Optional[str] = None
    """Card brand, such as `visa`."""

    last4: Optional[str] = None
    """Last 4 digits of the card."""


class TopupConfig(BaseModel):
    """Auto top-up configuration, as GET /topup/config returns it."""

    amount: Optional[float] = None
    """Amount in cents that each auto top-up adds. 0 when auto top-up is off."""

    threshold: Optional[float] = None
    """Balance threshold in cents that triggers an auto top-up.

    0 when auto top-up is off.
    """

    disabled_reason: Optional[str] = FieldInfo(alias="disabledReason", default=None)
    """Why auto top-up was stopped. Present only once it stopped."""

    error: Optional[str] = None
    """Message from the failure that stopped auto top-up.

    Present only once it stopped.
    """

    last_failed_at: Optional[float] = FieldInfo(alias="lastFailedAt", default=None)
    """When auto top-up was stopped, as a Unix timestamp in milliseconds.

    Present only once it stopped.
    """


class BillingCreditBalanceResponse(BaseModel):
    balance: float
    """Credit balance in US cents.

    Can be fractional, because usage is deducted in fractions of a cent, and is
    negative when usage overdraws it.
    """

    has_default_payment_method: bool
    """Whether AI Gateway billing has a default payment method for the account."""

    payment_method: Optional[PaymentMethod] = None
    """The default payment method's card.

    Null when there is no default, it isn't a card, or it couldn't be read.
    """

    topup_config: TopupConfig
    """Auto top-up configuration, as GET /topup/config returns it."""

    first_topup_success: Optional[bool] = None
    """Whether the account completed its first top-up.

    Auto top-up can be set up only after it.
    """
