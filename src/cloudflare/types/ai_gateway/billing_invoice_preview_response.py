# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = [
    "BillingInvoicePreviewResponse",
    "InvoiceLine",
    "InvoiceLinePeriod",
    "InvoiceLinePricing",
    "InvoiceLinePretaxCreditAmount",
]


class InvoiceLinePeriod(BaseModel):
    """Period the line item covers."""

    end: float
    """End of the period, as a Unix timestamp in seconds."""

    start: float
    """Start of the period, as a Unix timestamp in seconds."""


class InvoiceLinePricing(BaseModel):
    """Line item pricing."""

    unit_amount_decimal: Optional[str] = None
    """Unit price in US cents, as a decimal string."""


class InvoiceLinePretaxCreditAmount(BaseModel):
    amount: float
    """Credit applied, in US cents."""

    type: str
    """Credit type: `credit_balance_transaction` or `discount`."""

    credit_balance_transaction: Optional[str] = None
    """
    Credit balance transaction identifier, when `type` is
    `credit_balance_transaction`.
    """

    discount: Optional[str] = None
    """Discount identifier, when `type` is `discount`."""


class InvoiceLine(BaseModel):
    amount: float
    """Line item amount, in US cents."""

    currency: str
    """Lowercase ISO 4217 currency code."""

    description: Optional[str] = None
    """Line item description."""

    period: InvoiceLinePeriod
    """Period the line item covers."""

    pricing: InvoiceLinePricing
    """Line item pricing."""

    quantity: float
    """Quantity billed."""

    pretax_credit_amounts: Optional[List[InvoiceLinePretaxCreditAmount]] = None
    """Credits applied to the line item before tax."""


class BillingInvoicePreviewResponse(BaseModel):
    id: str
    """Invoice number, as printed on the invoice, rather than an identifier.

    Empty until the invoice is finalized.
    """

    amount_due: float
    """Amount due, in US cents."""

    amount_paid: float
    """Amount paid, in US cents."""

    amount_remaining: float
    """Amount still owed, in US cents."""

    currency: str
    """Lowercase ISO 4217 currency code."""

    invoice_lines: List[InvoiceLine]
    """Invoice line items."""

    period_end: float
    """End of the billing period, as a Unix timestamp in seconds."""

    period_start: float
    """Start of the billing period, as a Unix timestamp in seconds."""

    status: Literal["draft", "open", "paid", "uncollectible", "void"]
    """Invoice status."""
