# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime

from ...._models import BaseModel

__all__ = [
    "IntegrationListResponse",
    "AuthMethod",
    "Config",
    "ConfigGitlab",
    "ConfigGitlabGroup",
    "ConfigGitlabProject",
]


class AuthMethod(BaseModel):
    """The integration's authentication method."""

    id: str

    display_name: str


class ConfigGitlabGroup(BaseModel):
    id: str
    """GitLab resource ID as a string-encoded positive integer."""

    display_name: str
    """Human-readable GitLab resource name."""

    path: str
    """Full GitLab resource path."""


class ConfigGitlabProject(BaseModel):
    id: str
    """GitLab resource ID as a string-encoded positive integer."""

    display_name: str
    """Human-readable GitLab resource name."""

    path: str
    """Full GitLab resource path."""


class ConfigGitlab(BaseModel):
    """GitLab-specific configuration. Present only for GitLab integrations."""

    groups: List[ConfigGitlabGroup]
    """Selected top-level GitLab groups."""

    projects: List[ConfigGitlabProject]
    """Selected GitLab projects."""


class Config(BaseModel):
    """Vendor-specific integration configuration."""

    gitlab: Optional[ConfigGitlab] = None
    """GitLab-specific configuration. Present only for GitLab integrations."""


class IntegrationListResponse(BaseModel):
    """Serializer for v2 integration list responses."""

    id: str
    """Integration ID."""

    application: Dict[str, Optional[str]]

    auth_method: Optional[AuthMethod] = None
    """The integration's authentication method."""

    config: Config
    """Vendor-specific integration configuration."""

    created: datetime
    """When the integration was created."""

    is_paused: bool
    """Whether the user paused the integration."""

    name: str
    """Name of the integration."""

    status: str
    """Integration status."""

    updated: datetime
    """When the integration was last updated."""

    use_cases: List[str]
    """Use cases enabled for the integration."""
