# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ....._models import BaseModel

__all__ = ["TraceListResponse"]


class TraceListResponse(BaseModel):
    agents: List[str]
    """
    Sorted distinct gen_ai.agent.name values of authorized Agent invocations in the
    Trace within the effective window. Includes every Agent in the Trace, not only
    those matching the agent filter.
    """

    conversation_ids: List[str] = FieldInfo(alias="conversationIds")
    """
    Sorted distinct gen_ai.conversation.id values of authorized Agent invocations in
    the Trace within the effective window. Empty when none are recorded.
    """

    error_count: int = FieldInfo(alias="errorCount")
    """Agent spans that recorded an error."""

    input_tokens: Optional[float] = FieldInfo(alias="inputTokens", default=None)
    """
    Input tokens reported by chat spans in the authorized Trace window; null when
    none report input usage. Informational, not billing data.
    """

    last_activity_ms: int = FieldInfo(alias="lastActivityMs")
    """
    Latest start of an authorized Agent invocation in the Trace within the effective
    window, as Unix epoch milliseconds. The Trace list is ordered by this value,
    newest first.
    """

    llm_call_count: int = FieldInfo(alias="llmCallCount")
    """Recorded chat spans in the authorized Trace window."""

    llm_error_count: int = FieldInfo(alias="llmErrorCount")
    """Recorded chat spans with a nonempty error or ERROR status."""

    models: List[str]
    """
    Sorted distinct response models, falling back to request models, from chat spans
    in the authorized Trace window.
    """

    output_tokens: Optional[float] = FieldInfo(alias="outputTokens", default=None)
    """
    Output tokens reported by chat spans in the authorized Trace window; null when
    none report output usage. Informational, not billing data.
    """

    providers: List[str]
    """Sorted distinct GenAI providers from chat spans in the authorized Trace window."""

    root_span_name: str = FieldInfo(alias="rootSpanName")
    """Name of the first Agent span in the Trace."""

    root_transaction_name: str = FieldInfo(alias="rootTransactionName")
    """Transaction name of the first Agent span in the Trace."""

    services: List[str]
    """Authorized Worker services represented in the trace."""

    spans: float
    """Agent spans in the Trace."""

    tool_call_count: int = FieldInfo(alias="toolCallCount")
    """Recorded execute_tool spans in the authorized Trace window.

    Custom-named approval spans are not counted.
    """

    tool_error_count: int = FieldInfo(alias="toolErrorCount")
    """Recorded execute_tool spans with a nonempty error or ERROR status."""

    total_tokens: Optional[float] = FieldInfo(alias="totalTokens", default=None)
    """Input plus output tokens; null if either direction is unreported.

    Does not add cache or reasoning breakdowns.
    """

    trace_duration_ms: float = FieldInfo(alias="traceDurationMs")
    """Duration of the Trace's Agent activity, in milliseconds."""

    trace_end_ms: float = FieldInfo(alias="traceEndMs")
    """End of the Trace's Agent activity, as Unix epoch milliseconds."""

    trace_id: str = FieldInfo(alias="traceId")
    """Unique identifier for the distributed trace."""

    trace_start_ms: float = FieldInfo(alias="traceStartMs")
    """Start of the Trace's Agent activity, as Unix epoch milliseconds."""

    errors: Optional[List[str]] = None
    """Error messages encountered during the trace, if any."""
