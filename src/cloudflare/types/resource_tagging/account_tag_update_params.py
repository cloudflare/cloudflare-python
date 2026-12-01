# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = [
    "AccountTagUpdateParams",
    "ResourceTaggingSetTagsRequestAccountLevelWorkerVersion",
    "ResourceTaggingSetTagsRequestAccountLevelBase",
]


class ResourceTaggingSetTagsRequestAccountLevelWorkerVersion(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    resource_id: Required[str]
    """Identifies the unique resource."""

    resource_type: Required[Literal["worker_version"]]
    """Enum for worker_version resource type."""

    worker_id: Required[str]
    """Worker ID is required only for worker_version resources"""

    tags: Dict[str, str]
    """Contains key-value pairs of tags.

    Keys may contain at most 256 characters. Values may contain at most 1024
    characters and may be empty for key-only tags.
    """

    if_match: Annotated[str, PropertyInfo(alias="If-Match")]


class ResourceTaggingSetTagsRequestAccountLevelBase(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    resource_id: Required[str]
    """Identifies the unique resource."""

    resource_type: Required[
        Literal[
            "access_application",
            "access_group",
            "access_service_token",
            "account",
            "account_ruleset",
            "ai_gateway",
            "ai_search_instance",
            "ai_search_namespace",
            "alerting_policy",
            "alerting_webhook",
            "app_library_application",
            "cloudflared_tunnel",
            "cws_deployment",
            "cws_policy",
            "cws_policy_set",
            "cws_workload",
            "d1_database",
            "device",
            "durable_object_namespace",
            "gateway_list",
            "gateway_rule",
            "image",
            "infrastructure_target",
            "kv_namespace",
            "load_balancer_monitor",
            "load_balancer_pool",
            "namespace_worker",
            "pages_project",
            "queue",
            "r2_bucket",
            "resource_share",
            "stream_live_input",
            "stream_video",
            "vectorize_index",
            "worker",
        ]
    ]
    """
    Enum for base account-level resource types (those with no extra required
    fields).
    """

    tags: Dict[str, str]
    """Contains key-value pairs of tags.

    Keys may contain at most 256 characters. Values may contain at most 1024
    characters and may be empty for key-only tags.
    """

    if_match: Annotated[str, PropertyInfo(alias="If-Match")]


AccountTagUpdateParams: TypeAlias = Union[
    ResourceTaggingSetTagsRequestAccountLevelWorkerVersion, ResourceTaggingSetTagsRequestAccountLevelBase
]
