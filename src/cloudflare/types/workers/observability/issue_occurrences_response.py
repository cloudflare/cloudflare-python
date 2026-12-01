# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = [
    "IssueOccurrencesResponse",
    "IssueOccurrencesResponseItem",
    "IssueOccurrencesResponseItemError",
    "IssueOccurrencesResponseItemInvocation",
    "IssueOccurrencesResponseItemTrail",
    "IssueOccurrencesResponseItemTrailUnionMember0",
    "IssueOccurrencesResponseItemTrailUnionMember1",
    "IssueOccurrencesResponseItemWorker",
    "IssueOccurrencesResponseItemWorkerScriptVersion",
    "IssueOccurrencesResponseItemContext",
    "IssueOccurrencesResponseItemRequest",
]


class IssueOccurrencesResponseItemError(BaseModel):
    handled: bool

    mechanism: Literal["structured-log", "error-log", "stack-log", "http-status", "exception", "outcome"]

    message: str

    name: str

    signature: str

    stack: Optional[str] = None


class IssueOccurrencesResponseItemInvocation(BaseModel):
    id: str
    """Worker invocation request ID."""

    trace_id: str = FieldInfo(alias="traceId")

    type: str

    batch_size: Optional[float] = FieldInfo(alias="batchSize", default=None)

    cron: Optional[str] = None

    jsrpc_method: Optional[str] = FieldInfo(alias="jsrpcMethod", default=None)

    mail_from: Optional[str] = FieldInfo(alias="mailFrom", default=None)

    method: Optional[str] = None

    path: Optional[str] = None

    queue: Optional[str] = None

    raw_size: Optional[float] = FieldInfo(alias="rawSize", default=None)

    rayid: Optional[str] = FieldInfo(alias="rayId", default=None)

    rcpt_to: Optional[str] = FieldInfo(alias="rcptTo", default=None)

    scheduled_time: Optional[float] = FieldInfo(alias="scheduledTime", default=None)

    span_id: Optional[str] = FieldInfo(alias="spanId", default=None)

    status_code: Optional[int] = FieldInfo(alias="statusCode", default=None)

    url: Optional[str] = None
    """Redacted request URL without query parameters."""

    websocket_close_code: Optional[float] = FieldInfo(alias="websocketCloseCode", default=None)

    websocket_event: Optional[str] = FieldInfo(alias="websocketEvent", default=None)


class IssueOccurrencesResponseItemTrailUnionMember0(BaseModel):
    level: str

    message: str

    timestamp: float

    type: Literal["log"]


class IssueOccurrencesResponseItemTrailUnionMember1(BaseModel):
    name: str

    ongoing: bool

    span_id: str = FieldInfo(alias="spanId")

    timestamp: float

    type: Literal["span"]

    parent_span_id: Optional[str] = FieldInfo(alias="parentSpanId", default=None)


IssueOccurrencesResponseItemTrail: TypeAlias = Union[
    IssueOccurrencesResponseItemTrailUnionMember0, IssueOccurrencesResponseItemTrailUnionMember1
]


class IssueOccurrencesResponseItemWorkerScriptVersion(BaseModel):
    id: str

    tag: Optional[str] = None


class IssueOccurrencesResponseItemWorker(BaseModel):
    execution_model: str = FieldInfo(alias="executionModel")

    script_name: str = FieldInfo(alias="scriptName")

    script_tags: List[str] = FieldInfo(alias="scriptTags")

    dispatch_namespace: Optional[str] = FieldInfo(alias="dispatchNamespace", default=None)

    entrypoint: Optional[str] = None

    script_version: Optional[IssueOccurrencesResponseItemWorkerScriptVersion] = FieldInfo(
        alias="scriptVersion", default=None
    )


class IssueOccurrencesResponseItemContext(BaseModel):
    account: Optional[str] = None

    session: Optional[str] = None

    user: Optional[str] = None


class IssueOccurrencesResponseItemRequest(BaseModel):
    headers: Dict[str, str]


class IssueOccurrencesResponseItem(BaseModel):
    id: str
    """Unique occurrence ID."""

    error: IssueOccurrencesResponseItemError

    invocation: IssueOccurrencesResponseItemInvocation

    timestamp: float
    """Occurrence timestamp as Unix epoch milliseconds."""

    trail: List[IssueOccurrencesResponseItemTrail]

    worker: IssueOccurrencesResponseItemWorker

    context: Optional[IssueOccurrencesResponseItemContext] = None

    request: Optional[IssueOccurrencesResponseItemRequest] = None


IssueOccurrencesResponse: TypeAlias = List[IssueOccurrencesResponseItem]
