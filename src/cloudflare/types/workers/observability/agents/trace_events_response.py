# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ....._models import BaseModel

__all__ = [
    "TraceEventsResponse",
    "TraceEventsResponseItem",
    "TraceEventsResponseItemMetadata",
    "TraceEventsResponseItemWorkers",
    "TraceEventsResponseItemWorkersUnionMember0",
    "TraceEventsResponseItemWorkersUnionMember0Gateway",
    "TraceEventsResponseItemWorkersUnionMember0Preview",
    "TraceEventsResponseItemWorkersUnionMember0ScriptVersion",
    "TraceEventsResponseItemWorkersUnionMember1",
    "TraceEventsResponseItemWorkersUnionMember1DiagnosticsChannelEvent",
    "TraceEventsResponseItemWorkersUnionMember1Gateway",
    "TraceEventsResponseItemWorkersUnionMember1Preview",
    "TraceEventsResponseItemWorkersUnionMember1ScriptVersion",
]


class TraceEventsResponseItemMetadata(BaseModel):
    """Structured metadata extracted from the event.

    These fields are indexed and available for filtering and aggregation.
    """

    id: str
    """Unique event ID. Use as the cursor value for offset-based pagination."""

    account: Optional[str] = None
    """Cloudflare account identifier."""

    cloud_service: Optional[str] = FieldInfo(alias="cloudService", default=None)
    """Cloudflare product that generated this event (e.g. workers, pages)."""

    cold_start: Optional[int] = FieldInfo(alias="coldStart", default=None)

    cost: Optional[int] = None
    """Estimated cost units for this invocation."""

    duration: Optional[int] = None
    """Span duration in milliseconds."""

    end_time: Optional[int] = FieldInfo(alias="endTime", default=None)
    """Span end time as a Unix epoch in milliseconds."""

    end_time_ns: Optional[str] = FieldInfo(alias="endTimeNs", default=None)
    """Span end time as a Unix epoch in nanoseconds."""

    error: Optional[str] = None
    """Error message, present when the log represents an error."""

    error_template: Optional[str] = FieldInfo(alias="errorTemplate", default=None)
    """Templatized version of the error message used for grouping similar errors."""

    event_size: Optional[int] = FieldInfo(alias="eventSize", default=None)
    """Size of the stored telemetry event in bytes."""

    fingerprint: Optional[str] = None
    """Content-based fingerprint used to group similar events."""

    level: Optional[str] = None
    """Log level (e.g. log, debug, info, warn, error)."""

    message: Optional[str] = None
    """Log message text."""

    message_template: Optional[str] = FieldInfo(alias="messageTemplate", default=None)
    """Templatized version of the log message used for grouping similar messages."""

    metric_name: Optional[str] = FieldInfo(alias="metricName", default=None)
    """Metric name when the event represents a metric data point."""

    origin: Optional[str] = None
    """Origin of the event (e.g. fetch, scheduled, queue)."""

    parent_span_id: Optional[str] = FieldInfo(alias="parentSpanId", default=None)
    """Span ID of the parent span in the trace hierarchy."""

    provider: Optional[str] = None
    """Infrastructure provider identifier."""

    rayid: Optional[str] = FieldInfo(alias="rayId", default=None)
    """
    Cloudflare Ray ID from the `cf-ray` header of the request that triggered the
    invocation.
    """

    region: Optional[str] = None
    """Cloudflare data center / region that handled the request."""

    request_id: Optional[str] = FieldInfo(alias="requestId", default=None)
    """Cloudflare request ID that ties all logs from a single invocation together."""

    service: Optional[str] = None
    """Worker script name that produced this event."""

    span_id: Optional[str] = FieldInfo(alias="spanId", default=None)
    """Span ID for this individual unit of work within a trace."""

    span_name: Optional[str] = FieldInfo(alias="spanName", default=None)
    """Human-readable name for this span."""

    span_status: Optional[Literal["unset", "ok", "error"]] = FieldInfo(alias="spanStatus", default=None)
    """OpenTelemetry span status.

    Present only on spans. `unset` when the span did not set a status, including
    spans recorded before status was captured.
    """

    span_status_message: Optional[str] = FieldInfo(alias="spanStatusMessage", default=None)
    """OpenTelemetry span status message.

    Present only on spans when the status is `error` and a message was set.
    """

    stack_id: Optional[str] = FieldInfo(alias="stackId", default=None)
    """Stack / deployment identifier."""

    start_time: Optional[int] = FieldInfo(alias="startTime", default=None)
    """Span start time as a Unix epoch in milliseconds."""

    start_time_ns: Optional[str] = FieldInfo(alias="startTimeNs", default=None)
    """Span start time as a Unix epoch in nanoseconds."""

    status_code: Optional[int] = FieldInfo(alias="statusCode", default=None)
    """HTTP response status code returned by the Worker."""

    timestamp_ns: Optional[str] = FieldInfo(alias="timestampNs", default=None)
    """Event time as a Unix epoch in nanoseconds."""

    trace_duration: Optional[int] = FieldInfo(alias="traceDuration", default=None)
    """Total duration of the entire trace in milliseconds."""

    trace_id: Optional[str] = FieldInfo(alias="traceId", default=None)
    """Distributed trace ID linking spans across services."""

    transaction_name: Optional[str] = FieldInfo(alias="transactionName", default=None)
    """Logical transaction name for this request."""

    trigger: Optional[str] = None
    """What triggered the invocation (e.g. GET /users, POST /orders, queue message)."""

    type: Optional[str] = None
    """Event type classifier (e.g. cf-worker-event, cf-worker-log)."""

    url: Optional[str] = None
    """Request URL that triggered the Worker invocation."""


class TraceEventsResponseItemWorkersUnionMember0Gateway(BaseModel):
    request_id: str = FieldInfo(alias="requestId")

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class TraceEventsResponseItemWorkersUnionMember0Preview(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None

    slug: Optional[str] = None


class TraceEventsResponseItemWorkersUnionMember0ScriptVersion(BaseModel):
    id: Optional[str] = None

    message: Optional[str] = None

    tag: Optional[str] = None


class TraceEventsResponseItemWorkersUnionMember0(BaseModel):
    event_type: Literal[
        "fetch",
        "scheduled",
        "alarm",
        "cron",
        "queue",
        "email",
        "tail",
        "rpc",
        "jsrpc",
        "websocket",
        "workflow",
        "unknown",
    ] = FieldInfo(alias="eventType")

    script_name: str = FieldInfo(alias="scriptName")

    durable_object_id: Optional[str] = FieldInfo(alias="durableObjectId", default=None)

    entrypoint: Optional[str] = None

    event: Optional[Dict[str, object]] = None

    execution_model: Optional[Literal["durableObject", "stateless"]] = FieldInfo(alias="executionModel", default=None)

    gateway: Optional[TraceEventsResponseItemWorkersUnionMember0Gateway] = None

    outcome: Optional[str] = None

    preview: Optional[TraceEventsResponseItemWorkersUnionMember0Preview] = None

    request_id: Optional[str] = FieldInfo(alias="requestId", default=None)

    script_version: Optional[TraceEventsResponseItemWorkersUnionMember0ScriptVersion] = FieldInfo(
        alias="scriptVersion", default=None
    )

    span_id: Optional[str] = FieldInfo(alias="spanId", default=None)

    trace_id: Optional[str] = FieldInfo(alias="traceId", default=None)

    truncated: Optional[bool] = None


class TraceEventsResponseItemWorkersUnionMember1DiagnosticsChannelEvent(BaseModel):
    channel: str

    message: str

    timestamp: float


class TraceEventsResponseItemWorkersUnionMember1Gateway(BaseModel):
    request_id: str = FieldInfo(alias="requestId")

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class TraceEventsResponseItemWorkersUnionMember1Preview(BaseModel):
    id: Optional[str] = None

    name: Optional[str] = None

    slug: Optional[str] = None


class TraceEventsResponseItemWorkersUnionMember1ScriptVersion(BaseModel):
    id: Optional[str] = None

    message: Optional[str] = None

    tag: Optional[str] = None


class TraceEventsResponseItemWorkersUnionMember1(BaseModel):
    cpu_time_ms: float = FieldInfo(alias="cpuTimeMs")

    event_type: Literal[
        "fetch",
        "scheduled",
        "alarm",
        "cron",
        "queue",
        "email",
        "tail",
        "rpc",
        "jsrpc",
        "websocket",
        "workflow",
        "unknown",
    ] = FieldInfo(alias="eventType")

    outcome: str

    script_name: str = FieldInfo(alias="scriptName")

    wall_time_ms: float = FieldInfo(alias="wallTimeMs")

    diagnostics_channel_events: Optional[List[TraceEventsResponseItemWorkersUnionMember1DiagnosticsChannelEvent]] = (
        FieldInfo(alias="diagnosticsChannelEvents", default=None)
    )

    dispatch_namespace: Optional[str] = FieldInfo(alias="dispatchNamespace", default=None)

    durable_object_id: Optional[str] = FieldInfo(alias="durableObjectId", default=None)

    entrypoint: Optional[str] = None

    event: Optional[Dict[str, object]] = None

    execution_model: Optional[Literal["durableObject", "stateless"]] = FieldInfo(alias="executionModel", default=None)

    gateway: Optional[TraceEventsResponseItemWorkersUnionMember1Gateway] = None

    preview: Optional[TraceEventsResponseItemWorkersUnionMember1Preview] = None

    request_id: Optional[str] = FieldInfo(alias="requestId", default=None)

    script_version: Optional[TraceEventsResponseItemWorkersUnionMember1ScriptVersion] = FieldInfo(
        alias="scriptVersion", default=None
    )

    span_id: Optional[str] = FieldInfo(alias="spanId", default=None)

    trace_id: Optional[str] = FieldInfo(alias="traceId", default=None)

    truncated: Optional[bool] = None


TraceEventsResponseItemWorkers: TypeAlias = Union[
    TraceEventsResponseItemWorkersUnionMember0, TraceEventsResponseItemWorkersUnionMember1
]


class TraceEventsResponseItem(BaseModel):
    """
    A single telemetry event representing a log line, span, or metric data point emitted by a Worker.
    """

    metadata: TraceEventsResponseItemMetadata = FieldInfo(alias="$metadata")
    """Structured metadata extracted from the event.

    These fields are indexed and available for filtering and aggregation.
    """

    dataset: str
    """The dataset this event belongs to (e.g. cloudflare-workers)."""

    source: Union[str, Dict[str, object]]
    """Raw log payload.

    May be a string or a structured object depending on how the log was emitted.
    """

    timestamp: int
    """Event timestamp as a Unix epoch in milliseconds."""

    containers: Optional[Dict[str, object]] = FieldInfo(alias="$containers", default=None)
    """
    Cloudflare Containers event information that enriches your logs for identifying
    and debugging issues.
    """

    workers: Optional[TraceEventsResponseItemWorkers] = FieldInfo(alias="$workers", default=None)
    """
    Cloudflare Workers event information that enriches your logs for identifying and
    debugging issues.
    """


TraceEventsResponse: TypeAlias = List[TraceEventsResponseItem]
