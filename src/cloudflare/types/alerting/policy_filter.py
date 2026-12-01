# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["PolicyFilter"]


class PolicyFilter(BaseModel):
    """
    Optional filters that allow you to be alerted only on a subset of events for that alert type based on some criteria. This is only available for select alert types. See alert type documentation for more details.
    """

    actions: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    affected_asns: Optional[List[str]] = None
    """Used for configuring radar_notification"""

    affected_components: Optional[List[str]] = None
    """Used for configuring incident_alert"""

    affected_locations: Optional[List[str]] = None
    """Used for configuring radar_notification"""

    airport_code: Optional[List[str]] = None
    """Used for configuring maintenance_event_notification"""

    alert_trigger_preferences: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    alert_trigger_preferences_long_window: Optional[List[str]] = None
    """Usage depends on specific alert type.

    Takes at most one value, a duration such as `4h`. custom_analytics requires it
    when alert_trigger_preferences is slo, zscore_spike, zscore_drop or
    zscore_spike_and_drop. There it must be at most 24h, and for the z-score types
    at least six times alert_trigger_preferences_short_window.
    """

    alert_trigger_preferences_minimum_threshold: Optional[List[str]] = None
    """Usage depends on specific alert type.

    Takes at most one value, a number as a string.
    """

    alert_trigger_preferences_operator: Optional[List[Literal["<", ">", "<=", ">=", "==", "!="]]] = None
    """Used for configuring custom_analytics, which requires it.

    Takes exactly one value, the operator that compares the result with
    alert_trigger_preferences_value. It must be `<` unless alert_trigger_preferences
    is threshold.
    """

    alert_trigger_preferences_short_window: Optional[List[str]] = None
    """Usage depends on specific alert type.

    Takes at most one value, a duration such as `5m`. custom_analytics requires it,
    and it must be at least 1m there. queues_lag_alert requires it, at least 5m.
    """

    alert_trigger_preferences_value: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    check_id: Optional[List[str]] = None
    """Used for configuring magic_endpoint_healthcheck_alert.

    Takes one or more health check IDs, each a UUID. That alert type requires
    check_id together with alert_trigger_preferences set to slo, a numeric
    alert_trigger_preferences_value, and selectors set to failures.
    """

    enabled: Optional[List[str]] = None
    """Used for configuring load_balancing_pool_enablement_alert"""

    environment: Optional[List[str]] = None
    """Used for configuring pages_event_alert"""

    event: Optional[List[str]] = None
    """Used for configuring pages_event_alert"""

    event_source: Optional[List[str]] = None
    """Used for configuring load_balancing_health_alert"""

    event_type: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    execution_interval: Optional[List[str]] = None
    """Used for configuring custom_analytics when source is sql_api.

    Other sources reject it. Takes at most one value, how often the query runs, as a
    duration in whole seconds such as `5m`. It can't be shorter than the minimum for
    the query, which is 1m, or 10m for Log Explorer datasets. If it's omitted, the
    API sets it to that minimum.
    """

    group_by: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    health_check_id: Optional[List[str]] = None
    """Used for configuring health_check_status_notification"""

    incident_impact: Optional[
        List[
            Literal[
                "INCIDENT_IMPACT_NONE", "INCIDENT_IMPACT_MINOR", "INCIDENT_IMPACT_MAJOR", "INCIDENT_IMPACT_CRITICAL"
            ]
        ]
    ] = None
    """Used for configuring incident_alert"""

    input_id: Optional[List[str]] = None
    """Used for configuring stream_live_notifications"""

    insight_class: Optional[List[str]] = None
    """Used for configuring security_insights_alert"""

    limit: Optional[List[str]] = None
    """Used for configuring billing_usage_alert"""

    logo_tag: Optional[List[str]] = None
    """Used for configuring logo_match_alert"""

    megabits_per_second: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l4_alert"""

    new_health: Optional[List[str]] = None
    """Used for configuring load_balancing_health_alert"""

    new_status: Optional[List[str]] = None
    """Used for configuring tunnel_health_event"""

    packets_per_second: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l4_alert"""

    pool_id: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    pop_names: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    product: Optional[List[str]] = None
    """Used for configuring billing_usage_alert"""

    project_id: Optional[List[str]] = None
    """Used for configuring pages_event_alert"""

    protocol: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l4_alert"""

    query_id: Optional[List[str]] = None
    """
    Used for configuring stakeout_saved_query_daily_digest_alert and
    stakeout_saved_query_immediate_alert, which require it. Takes exactly one value,
    the saved query ID.
    """

    query_tag: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    requests_per_second: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l7_alert"""

    selectors: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    services: Optional[List[str]] = None
    """Used for configuring clickhouse_alert_fw_ent_anomaly"""

    slo: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    source: Optional[List[Literal["workers_analytics_engine", "sql_api"]]] = None
    """Used for configuring custom_analytics, which requires it.

    Takes exactly one value, the dataset the alert queries.
    """

    status: Optional[List[str]] = None
    """Used for configuring health_check_status_notification"""

    target_hostname: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l7_alert"""

    target_ip: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l4_alert"""

    target_zone_name: Optional[List[str]] = None
    """Used for configuring advanced_ddos_attack_l7_alert"""

    token_id: Optional[List[str]] = None
    """Access service token IDs to include for expiring_service_token_alert.

    Omit this property to include all current and future service tokens.
    """

    total_spend_dollars: Optional[List[str]] = None
    """Used for configuring billing_budget_alert.

    Takes exactly one value, the budget threshold in US dollars, as a string greater
    than zero.
    """

    traffic_exclusions: Optional[List[Literal["security_events"]]] = None
    """Used for configuring traffic_anomalies_alert"""

    tunnel_id: Optional[List[str]] = None
    """Used for configuring tunnel_health_event"""

    tunnel_name: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    type: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    where: Optional[List[str]] = None
    """Usage depends on specific alert type"""

    zones: Optional[List[str]] = None
    """Usage depends on specific alert type"""
