# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from .dns import DNS
from .edge_ips import EdgeIPs
from ..._models import BaseModel
from .origin_dns import OriginDNS
from .origin_port import OriginPort

__all__ = ["AppUpdateResponse", "SpectrumConfigAppConfig", "SpectrumConfigPaygoAppConfig"]


class SpectrumConfigAppConfig(BaseModel):
    id: str
    """App identifier."""

    created_on: datetime
    """When the Application was created."""

    dns: DNS
    """The name and type of DNS record for the Spectrum application."""

    modified_on: datetime
    """When the Application was last modified."""

    protocol: str
    """The port configuration at Cloudflare's edge.

    May specify a single port, for example `"tcp/1000"`, or a range of ports, for
    example `"tcp/1000-2000"`.
    """

    traffic_type: Literal["direct", "http", "https", "worker"]
    """Determines how data travels from the edge to your origin.

    When set to "direct", Spectrum will send traffic directly to your origin, and
    the application's type is derived from the `protocol`. When set to "http" or
    "https", Spectrum will apply Cloudflare's HTTP/HTTPS features as it sends
    traffic to your origin, and the application type matches this property exactly.
    When set to "worker", traffic is sent to the Worker specified by
    `origin_worker_id`.
    """

    argo_smart_routing: Optional[bool] = None
    """
    Enables Argo Smart Routing for this application. Notes: Only available for TCP
    or UDP applications with traffic_type set to "direct".
    """

    edge_alpn_protocols: Optional[List[str]] = None
    """
    ALPN protocol IDs the edge offers on client TLS connections, in preference
    order, for example `["h2"]` for gRPC or `["postgresql"]` for PostgreSQL direct
    TLS. When set, clients that offer none of these protocols, or no ALPN at all,
    are disconnected. Empty means no ALPN. Notes: Requires tls "flexible", "full" or
    "strict", and is not available with traffic_type "ftp". IDs are case-sensitive
    and unique, each 1 to 255 bytes; the list encodes to at most 65535 bytes,
    counting each ID plus one length byte.
    """

    edge_ips: Optional[EdgeIPs] = None
    """The anycast edge IP configuration for the hostname of this application."""

    ip_firewall: Optional[bool] = None
    """
    Enables IP Access Rules for this application. Notes: Only available for TCP
    applications.
    """

    origin_direct: Optional[List[str]] = None
    """List of origin IP addresses.

    Array may contain multiple IP addresses for load balancing.
    """

    origin_dns: Optional[OriginDNS] = None
    """The name and type of DNS record for the Spectrum application."""

    origin_port: Optional[OriginPort] = None
    """The destination port at the origin.

    Only specified in conjunction with origin_dns. May use an integer to specify a
    single origin port, for example `1000`, or a string to specify a range of origin
    ports, for example `"1000-2000"`. Notes: If specifying a port range, the number
    of ports in the range must match the number of ports specified in the "protocol"
    field.
    """

    origin_worker_id: Optional[str] = None
    """Optional Worker script tag (worker ID) to use as the application's origin.

    Requires traffic_type "worker"; mutually exclusive with origin_direct,
    origin_dns, origin_port, proxy_protocol, and argo_smart_routing. For TCP
    applications, tls may be "off" or "flexible"; UDP applications require tls
    "off".
    """

    origin_worker_name: Optional[str] = None
    """Name of the Worker origin.

    Omitted when the Worker is not found or its name cannot be resolved.
    """

    origin_worker_status: Optional[Literal["available", "not_found", "unknown"]] = None
    """Lookup status of the Worker origin.

    Unknown indicates that its name could not be resolved. Only returned for Worker
    origins.
    """

    proxy_protocol: Optional[Literal["off", "v1", "v2", "simple"]] = None
    """Enables Proxy Protocol to the origin.

    Refer to
    [Enable Proxy protocol](https://developers.cloudflare.com/spectrum/getting-started/proxy-protocol/)
    for implementation details on PROXY Protocol V1, PROXY Protocol V2, and Simple
    Proxy Protocol.
    """

    tls: Optional[Literal["off", "flexible", "full", "strict"]] = None
    """The type of TLS termination associated with the application."""

    virtual_network_id: Optional[str] = None
    """
    Optional UUID of a virtual network for routing origin traffic through tunnel
    virtual networks.
    """


class SpectrumConfigPaygoAppConfig(BaseModel):
    id: str
    """App identifier."""

    created_on: datetime
    """When the Application was created."""

    dns: DNS
    """The name and type of DNS record for the Spectrum application."""

    modified_on: datetime
    """When the Application was last modified."""

    protocol: str
    """The port configuration at Cloudflare's edge.

    May specify a single port, for example `"tcp/1000"`, or a range of ports, for
    example `"tcp/1000-2000"`.
    """

    origin_direct: Optional[List[str]] = None
    """List of origin IP addresses.

    Array may contain multiple IP addresses for load balancing.
    """

    origin_worker_id: Optional[str] = None
    """Optional Worker script tag (worker ID) to use as the application's origin.

    Requires traffic_type "worker"; mutually exclusive with origin_direct,
    origin_dns, origin_port, proxy_protocol, and argo_smart_routing. For TCP
    applications, tls may be "off" or "flexible"; UDP applications require tls
    "off".
    """

    origin_worker_name: Optional[str] = None
    """Name of the Worker origin.

    Omitted when the Worker is not found or its name cannot be resolved.
    """

    origin_worker_status: Optional[Literal["available", "not_found", "unknown"]] = None
    """Lookup status of the Worker origin.

    Unknown indicates that its name could not be resolved. Only returned for Worker
    origins.
    """

    traffic_type: Union[Literal["direct", "worker"], str, None] = None
    """Determines how traffic is sent to the origin.

    If absent or empty, defaults to "direct". Direct mode uses origin_direct. Worker
    mode requires origin_worker_id, TCP or UDP with a single port, and CNAME DNS;
    origin_worker_id and origin_direct are mutually exclusive. A PAYG zone may have
    at most one Worker application per transport (one TCP and one UDP); creating
    another for the same transport, or converting another application to Worker
    while that quota is full, is rejected with error code 11034 and HTTP status 400.
    """


AppUpdateResponse: TypeAlias = Union[SpectrumConfigAppConfig, SpectrumConfigPaygoAppConfig]
