# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["Prefix"]


class Prefix(BaseModel):
    id: Optional[str] = None
    """Identifier of an IP Prefix."""

    account_id: Optional[str] = None
    """Identifier of a Cloudflare account."""

    advertised: Optional[bool] = None
    """Prefix advertisement status to the Internet.

    This field is only not 'null' if on demand is enabled.
    """

    advertised_modified_at: Optional[datetime] = None
    """Last time the advertisement status was changed.

    This field is only not 'null' if on demand is enabled.
    """

    approved: Optional[str] = None
    """Approval state of the prefix (P = pending, V = approved).

    Approval does not advertise the prefix or activate traffic.
    """

    asn: Optional[int] = None
    """Autonomous System Number (ASN) the prefix will be advertised under.

    Use 13335 for Cloudflare's ASN, or your own ASN as an integer without the AS
    prefix. The IRR route and RPKI ROA must authorize this ASN.
    """

    asn_ownership_validation_state: Optional[Literal["pending", "valid", "missing", "invalid"]] = None
    """
    State of ASN ownership validation for a customer-owned Autonomous System Number
    (ASN). Returned when an ASN ownership validation result exists. Omitted when
    validation does not apply, such as for Cloudflare-owned ASNs. Verification is
    reused for prefixes with the same account and ASN. Refer to
    [ASN ownership validation states](https://developers.cloudflare.com/byoip/troubleshooting/prefix-validation/#asn-ownership-validation)
    for state meanings and resolutions.
    """

    aspa_validation_state: Optional[Literal["pending", "valid", "invalid"]] = None
    """
    State of Autonomous System Provider Authorization (ASPA) validation for a
    customer-owned ASN. Returned when an ASPA validation result exists. Publishing
    an ASPA is optional. A published ASPA must authorize AS13335 as a provider. An
    invalid result blocks approval. If omitted, no ASPA validation result is
    available. Omission does not indicate successful validation or confirm that no
    ASPA exists. Refer to
    [ASPA validation states](https://developers.cloudflare.com/byoip/troubleshooting/prefix-validation/#aspa-validation)
    for state meanings and resolutions, and
    [ASPA authorization](https://developers.cloudflare.com/byoip/concepts/route-filtering-rpki/#aspa-authorization)
    for publication guidance.
    """

    cidr: Optional[str] = None
    """IP Prefix in Classless Inter-Domain Routing format."""

    created_at: Optional[datetime] = None

    delegate_loa_creation: Optional[bool] = None
    """
    Whether Cloudflare is allowed to generate the LOA document on behalf of the
    prefix owner.
    """

    description: Optional[str] = None
    """Description of the prefix."""

    irr_validation_state: Optional[str] = None
    """State of one kind of validation for an IP prefix."""

    loa_document_id: Optional[str] = None
    """Identifier for the uploaded LOA document."""

    modified_at: Optional[datetime] = None

    on_demand_enabled: Optional[bool] = None
    """
    Whether advertisement of the prefix to the Internet may be dynamically enabled
    or disabled.
    """

    on_demand_locked: Optional[bool] = None
    """
    Whether advertisement status of the prefix is locked, meaning it cannot be
    changed.
    """

    ownership_validation_state: Optional[str] = None
    """State of one kind of validation for an IP prefix."""

    ownership_validation_token: Optional[str] = None
    """Token used to verify ownership of the prefix and, when applicable, its ASN.

    Use the same token for both checks. Refer to the
    [BYOIP onboarding guide](https://developers.cloudflare.com/byoip/get-started/)
    for verification instructions.
    """

    rpki_validation_state: Optional[str] = None
    """State of one kind of validation for an IP prefix."""
