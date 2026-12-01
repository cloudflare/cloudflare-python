# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ZoneTagDeleteParams"]


class ZoneTagDeleteParams(TypedDict, total=False):
    zone_id: Required[str]
    """Zone ID is required only for zone-level resources"""

    resource_id: Required[str]
    """The ID of the resource to remove tags from."""

    resource_type: Required[
        Literal[
            "access_application_policy",
            "api_gateway_operation",
            "custom_certificate",
            "custom_hostname",
            "dns_record",
            "healthcheck",
            "load_balancer",
            "managed_client_certificate",
            "worker_route",
            "zone",
            "zone_ruleset",
        ]
    ]
    """The type of the resource."""

    access_application_id: str
    """Access application ID identifier.

    Required for access_application_policy resources.
    """

    if_match: Annotated[str, PropertyInfo(alias="If-Match")]
