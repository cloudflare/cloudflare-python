# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from .deployment_group import DeploymentGroup

__all__ = ["DeploymentGroupListResponse"]

DeploymentGroupListResponse: TypeAlias = List[DeploymentGroup]
