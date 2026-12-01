# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["TemporaryCredentialCreateParams"]


class TemporaryCredentialCreateParams(TypedDict, total=False):
    account_id: Required[str]
    """Cloudflare account ID that owns the R2 resource."""

    bucket: Required[str]
    """Name of the R2 bucket."""

    parent_access_key_id: Required[Annotated[str, PropertyInfo(alias="parentAccessKeyId")]]
    """Access key ID of the parent R2 API token.

    The temporary credentials cannot exceed this token's permissions.
    """

    ttl_seconds: Required[Annotated[float, PropertyInfo(alias="ttlSeconds")]]
    """
    Lifetime of the temporary credentials in seconds, up to 604800 seconds (7 days).
    """

    actions: List[
        Literal[
            "HeadBucket",
            "HeadObject",
            "GetObject",
            "GetBucketLocation",
            "ListObjectsV1",
            "ListObjectsV2",
            "ListMultipartUploads",
            "ListParts",
            "PutObject",
            "DeleteObject",
            "DeleteObjects",
            "DeleteObjectsByPrefix",
            "CopyObject",
            "CreateMultipartUpload",
            "UploadPart",
            "UploadPartCopy",
            "AbortMultipartUpload",
            "CompleteMultipartUpload",
        ]
    ]
    """S3 actions allowed on the credentials; requests for any other action are denied.

    For example, `["GetObject", "HeadObject"]` allows reading objects without
    listing them. Exactly one of `permission` or `actions` must be provided. The
    parent token must have Object Read & Write permission if any action writes, and
    Object Read otherwise.
    """

    objects: SequenceNotStr[str]
    """Optional object paths to scope the credentials to."""

    permission: Literal["admin-read-write", "admin-read-only", "object-read-write", "object-read-only"]
    """Permissions allowed on the credentials.

    Exactly one of `permission` or `actions` must be provided.
    """

    prefixes: SequenceNotStr[str]
    """Optional prefix paths to scope the credentials to."""
