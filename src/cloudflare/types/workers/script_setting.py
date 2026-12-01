# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .scripts.consumer_script import ConsumerScript

__all__ = [
    "ScriptSetting",
    "Observability",
    "ObservabilityAgents",
    "ObservabilityIssues",
    "ObservabilityLogs",
    "ObservabilityTraces",
]


class ObservabilityAgents(BaseModel):
    """Agents observability settings for the Worker."""

    enabled: Optional[bool] = None
    """Whether Agents observability is enabled for the Worker."""

    head_sampling_rate: Optional[float] = None
    """The sampling rate for Agents observability.

    From 0 to 1 (1 = 100%, 0.1 = 10%). Defaults to the root head_sampling_rate.
    """

    persist: Optional[bool] = None
    """Whether Agents observability data is persisted for the Worker."""


class ObservabilityIssues(BaseModel):
    """Real-time Issues settings for the Worker."""

    enabled: Optional[bool] = None
    """Whether real-time Issues are enabled for the Worker."""


class ObservabilityLogs(BaseModel):
    """Log settings for the Worker."""

    enabled: bool
    """Whether logs are enabled for the Worker."""

    invocation_logs: bool
    """
    Whether
    [invocation logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs)
    are enabled for the Worker.
    """

    destinations: Optional[List[str]] = None
    """A list of destinations where logs will be exported to."""

    head_sampling_rate: Optional[float] = None
    """The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1."""

    persist: Optional[bool] = None
    """Whether log persistence is enabled for the Worker."""


class ObservabilityTraces(BaseModel):
    """Trace settings for the Worker."""

    destinations: Optional[List[str]] = None
    """A list of destinations where traces will be exported to."""

    enabled: Optional[bool] = None
    """Whether traces are enabled for the Worker."""

    head_sampling_rate: Optional[float] = None
    """The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1."""

    persist: Optional[bool] = None
    """Whether trace persistence is enabled for the Worker."""

    propagation_policy: Optional[Literal["authenticated", "accept"]] = None
    """
    Controls how inbound trace context (traceparent/tracestate) headers on incoming
    requests are handled. "authenticated" honors inbound trace context only when
    accompanied by a valid trace auth token. "accept" unconditionally accepts
    inbound trace context. Requires the trace propagation feature to be enabled.
    Returns null when the trace propagation feature is not enabled for the account.
    """


class Observability(BaseModel):
    """Observability settings for the Worker."""

    enabled: bool
    """Whether observability is enabled for the Worker."""

    agents: Optional[ObservabilityAgents] = None
    """Agents observability settings for the Worker."""

    head_sampling_rate: Optional[float] = None
    """The sampling rate for incoming requests.

    From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
    """

    issues: Optional[ObservabilityIssues] = None
    """Real-time Issues settings for the Worker."""

    logs: Optional[ObservabilityLogs] = None
    """Log settings for the Worker."""

    redact_query_string: Optional[bool] = None
    """Whether query strings are removed from request URLs in logs and traces."""

    traces: Optional[ObservabilityTraces] = None
    """Trace settings for the Worker."""


class ScriptSetting(BaseModel):
    logpush: Optional[bool] = None
    """Whether Logpush is turned on for the Worker."""

    observability: Optional[Observability] = None
    """Observability settings for the Worker."""

    tags: Optional[List[str]] = None
    """Tags associated with the Worker."""

    tail_consumers: Optional[List[ConsumerScript]] = None
    """List of Workers that will consume logs from the attached Worker."""
