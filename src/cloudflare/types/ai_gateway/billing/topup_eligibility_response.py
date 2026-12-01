# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["TopupEligibilityResponse", "DisplayPaymentMethod"]


class DisplayPaymentMethod(BaseModel):
    """Card to reference in the UI, e.g. "use card ending 1234"."""

    last4: str
    """Last 4 digits of the card."""

    brand: Optional[str] = None
    """Card brand, when known."""


class TopupEligibilityResponse(BaseModel):
    account_payment_method_state: Literal["NONE", "UNSUPPORTED_ONLY", "SUPPORTED_PRESENT", "UNKNOWN"]
    """Account-level payment-method state derived from the provided list."""

    aig_customer_state: Literal["RESOLVED", "RESOLUTION_FAILED"]
    """AI Gateway billing profile resolution outcome."""

    aig_default_payment_method_state: Literal["PRESENT", "MISSING"]
    """Whether AI Gateway billing has a default payment method."""

    display_payment_method: Optional[DisplayPaymentMethod] = None
    """Card to reference in the UI, e.g. "use card ending 1234"."""

    eligible: bool
    """True only when reason === ELIGIBLE."""

    reason: Literal[
        "ELIGIBLE",
        "NO_ACCOUNT_PAYMENT_METHOD",
        "UNSUPPORTED_ACCOUNT_PAYMENT_METHOD",
        "ACCOUNT_PAYMENT_METHOD_NOT_DEFAULT",
        "ACCOUNT_PAYMENT_METHOD_NOT_LINKED_TO_AIG",
        "CONTRACT_BILLING_NOT_SELF_SERVE",
        "AIG_CUSTOMER_RESOLUTION_FAILED",
        "PENDING_3DS_AUTHENTICATION",
        "PAYMENT_AUTHENTICATION_FAILED",
    ]
    """Canonical eligibility outcome for display and support triage."""

    recommended_action: Literal[
        "NONE",
        "ADD_SUPPORTED_PAYMENT_METHOD",
        "USE_EXISTING_CARD",
        "SET_CARD_AS_DEFAULT",
        "CONTACT_SUPPORT",
        "RESUME_AUTHENTICATION",
        "RETRY",
    ]
    """Machine-readable next step."""

    recoverable: bool
    """Whether the customer can resolve this themselves (vs contact support)."""
