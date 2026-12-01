# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["ContainerUsageResponse", "Maximum", "Usage", "Utilization"]


class Maximum(BaseModel):
    """Lists account limits for the resources reported in usage."""

    disk_mb: int
    """Maximum disk in MB for the account."""

    memory_mib: int
    """Maximum memory in MiB for the account."""

    vcpus: float
    """Maximum vCPU for the account."""


class Usage(BaseModel):
    """Lists current resource consumption for active and assigned instances."""

    disk_mb: int

    instances: int

    memory_mib: int

    vcpus: float


class Utilization(BaseModel):
    """Live resource utilization percentages.

    A value of 100 represents full utilization. Values can exceed 100 when usage exceeds quota. The API omits fields whose corresponding maximum is zero.
    """

    disk_mb: Optional[float] = None
    """Live disk usage as a percentage of maximum disk."""

    memory_mib: Optional[float] = None
    """Live memory usage as a percentage of maximum memory."""

    vcpus: Optional[float] = None
    """Live vCPU usage as a percentage of maximum vCPU."""


class ContainerUsageResponse(BaseModel):
    """Current live usage, maximum limits, and utilization percentages for your account.

    Usage includes active and assigned instances and is a current snapshot, not a historical or billable metric.
    """

    maximum: Maximum
    """Lists account limits for the resources reported in usage."""

    usage: Usage
    """Lists current resource consumption for active and assigned instances."""

    utilization: Utilization
    """Live resource utilization percentages.

    A value of 100 represents full utilization. Values can exceed 100 when usage
    exceeds quota. The API omits fields whose corresponding maximum is zero.
    """
