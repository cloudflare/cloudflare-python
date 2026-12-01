# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ....._models import BaseModel

__all__ = [
    "MaintenanceConfigGetResponse",
    "MaintenanceConfig",
    "MaintenanceConfigCompaction",
    "MaintenanceConfigSnapshotExpiration",
]


class MaintenanceConfigCompaction(BaseModel):
    """Configures compaction settings for table optimization."""

    state: Literal["enabled", "disabled"]
    """Specifies the state of maintenance operations."""

    target_size_mb: Literal["64", "128", "256", "512"]
    """Sets the target file size for compaction in megabytes. Defaults to "128"."""

    next_eligible_at: Optional[datetime] = None
    """Earliest time when the scheduler can claim this operation. Null when disabled."""

    next_eligible_reason: Optional[
        Literal["disabled", "held_after_user_error", "running", "no_credential", "scheduled"]
    ] = None
    """Why the operation is not eligible to run before next_eligible_at.

    Returned by the per-table GET only, and absent from the update response.
    `held_after_user_error` means a customer-caused failure holds the lease until it
    expires.
    """


class MaintenanceConfigSnapshotExpiration(BaseModel):
    max_snapshot_age: str
    """Specifies the maximum age for snapshots."""

    min_snapshots_to_keep: int
    """Specifies the minimum number of snapshots to retain. Defaults to 100."""

    state: Literal["enabled", "disabled"]
    """Specifies the state of maintenance operations."""

    next_eligible_at: Optional[datetime] = None
    """Earliest time when the scheduler can claim this operation. Null when disabled."""

    next_eligible_reason: Optional[
        Literal["disabled", "held_after_user_error", "running", "no_credential", "scheduled"]
    ] = None
    """Why the operation is not eligible to run before next_eligible_at.

    Returned by the per-table GET only, and absent from the update response.
    `held_after_user_error` means a customer-caused failure holds the lease until it
    expires.
    """


class MaintenanceConfig(BaseModel):
    """Configures maintenance for the table."""

    compaction: Optional[MaintenanceConfigCompaction] = None
    """Configures compaction settings for table optimization."""

    interval: Optional[str] = None
    """Scheduling interval between normal table maintenance runs."""

    snapshot_expiration: Optional[MaintenanceConfigSnapshotExpiration] = None


class MaintenanceConfigGetResponse(BaseModel):
    """Contains table maintenance configuration."""

    maintenance_config: MaintenanceConfig
    """Configures maintenance for the table."""
