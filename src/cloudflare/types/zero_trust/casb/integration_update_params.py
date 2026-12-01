# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List
from typing_extensions import Literal, Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["IntegrationUpdateParams", "Config", "ConfigGitlab"]


class IntegrationUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    config: Config
    """Vendor-specific integration configuration."""

    credentials: Dict[str, object]
    """Partial credential fields to merge with existing."""

    dlp_profiles: SequenceNotStr[str]
    """List of DLP profile IDs to associate with the integration."""

    name: str
    """Name of the integration."""

    permissions: SequenceNotStr[str]
    """List of permission scopes granted to the integration."""

    use_cases: List[Literal["casb", "ces", "auto_remediation"]]
    """
    List of use case or feature slugs to enroll (e.g., ['casb', 'ces',
    'auto_remediation']).
    """


class ConfigGitlab(TypedDict, total=False):
    """GitLab-specific configuration. Accepted only for GitLab integrations."""

    group_ids: SequenceNotStr[str]
    """Selected top-level GitLab group IDs as string-encoded positive integers."""

    project_ids: SequenceNotStr[str]
    """Selected GitLab project IDs as string-encoded positive integers."""


class Config(TypedDict, total=False):
    """Vendor-specific integration configuration."""

    gitlab: ConfigGitlab
    """GitLab-specific configuration. Accepted only for GitLab integrations."""
