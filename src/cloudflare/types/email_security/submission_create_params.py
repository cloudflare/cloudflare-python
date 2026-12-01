# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = ["SubmissionCreateParams", "Variant0", "Variant0Message", "Variant1", "Variant1Message"]


class Variant0(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    messages: Required[Iterable[Variant0Message]]

    type: Required[Literal["reclassification"]]


class Variant0Message(TypedDict, total=False):
    alert_id: Required[str]
    """Alert ID of the detection to reclassify."""

    expected_disposition: Required[Literal["MALICIOUS", "SUSPICIOUS", "SPOOF", "SPAM", "BULK", "NONE"]]
    """The disposition a message is submitted to have."""

    escalated_submission_id: str
    """
    Submission ID of the original user submission, when reclassifying an escalated
    user report.
    """


class Variant1(TypedDict, total=False):
    account_id: Required[str]
    """Identifier."""

    messages: Required[Iterable[Variant1Message]]

    type: Required[Literal["missed_detection"]]


class Variant1Message(TypedDict, total=False):
    expected_disposition: Required[Literal["MALICIOUS", "SUSPICIOUS", "SPOOF", "SPAM", "BULK", "NONE"]]
    """The disposition a message is submitted to have."""

    message_id: Required[str]
    """Message-ID header value of the reported message."""

    postfix_id: Required[str]
    """The identifier of the message."""

    recipient_emails: Required[SequenceNotStr[str]]
    """Recipient email addresses of the reported message."""

    eml_content: str
    """Base64 encoded content of the EML file."""

    escalated_submission_id: str
    """
    Submission ID of the original user submission, when escalating an escalated user
    report.
    """


SubmissionCreateParams: TypeAlias = Union[Variant0, Variant1]
