# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["BillingInvoiceHistoryResponse", "Invoice", "Pagination"]


class Invoice(BaseModel):
    amount_due: float
    """Amount due, in US cents."""

    amount_paid: float
    """Amount paid, in US cents."""

    amount_remaining: float
    """Amount still owed, in US cents."""

    currency: str
    """Lowercase ISO 4217 currency code."""

    id: Optional[str] = None
    """Invoice number, as printed on the invoice, rather than an identifier.

    Null until the invoice is finalized.
    """

    attempt_count: Optional[float] = None
    """Number of payment attempts."""

    attempted: Optional[bool] = None
    """Whether payment was attempted."""

    auto_advance: Optional[bool] = None
    """Whether the invoice is finalized and collected without an explicit action.

    False for top-up invoices, which are charged when the top-up is made.
    """

    created: Optional[float] = None
    """When the invoice was created, as a Unix timestamp in seconds."""

    created_by: Optional[str] = None
    """What created the invoice. Always `AI_GATEWAY`."""

    description: Optional[str] = None
    """Invoice description."""

    invoice_origin: Optional[str] = None
    """How the top-up was made: `auto` or `manual`."""

    invoice_pdf: Optional[str] = None
    """URL of the invoice PDF. Null until the invoice is finalized."""

    status: Optional[str] = None
    """Invoice status: `draft`, `open`, `paid`, `uncollectible`, or `void`."""


class Pagination(BaseModel):
    """Pagination details. Results come in a single page."""

    has_more: bool
    """Whether more invoices match than returned."""

    page: float
    """Page number. Always 1."""

    per_page: float
    """Page size."""

    total_count: float
    """Number of matching invoices."""


class BillingInvoiceHistoryResponse(BaseModel):
    invoices: List[Invoice]
    """Top-up invoices matching `type`, up to 100."""

    pagination: Pagination
    """Pagination details. Results come in a single page."""
