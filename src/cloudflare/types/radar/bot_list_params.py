# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["BotListParams"]


class BotListParams(TypedDict, total=False):
    bot_category: Annotated[
        Literal[
            "ACADEMIC_RESEARCH",
            "ADVERTISING_AND_MARKETING",
            "AI_ASSISTANT",
            "AI_CRAWLER",
            "COMMERCE",
            "FEED_FETCHER",
            "MONITORING_AND_ANALYTICS",
            "OTHER",
            "PAGE_PREVIEW",
            "SEARCH_ENGINE_CRAWLER",
            "SEARCH_ENGINE_OPTIMIZATION",
            "SECURITY",
            "ACCESSIBILITY",
            "AGGREGATOR",
            "AI_SEARCH",
            "ARCHIVER",
            "SOCIAL_MEDIA_MARKETING",
            "WEBHOOKS",
        ],
        PropertyInfo(alias="botCategory"),
    ]
    """Filters results by bot category.

    `ACCESSIBILITY`, `AGGREGATOR`, `AI_SEARCH`, `ARCHIVER`, `SOCIAL_MEDIA_MARKETING`
    and `WEBHOOKS` are deprecated legacy categories that match only that exact
    category.
    """

    bot_operator: Annotated[str, PropertyInfo(alias="botOperator")]
    """Filters results by bot operator."""

    bot_verification_status: Annotated[Literal["VERIFIED"], PropertyInfo(alias="botVerificationStatus")]
    """Filters results by bot verification status."""

    format: Literal["JSON", "CSV"]
    """Format in which results will be returned."""

    kind: Literal["AGENT", "BOT"]
    """Filters results by bot kind.

    Deprecated: the Verified Bot / Signed Agent distinction is being removed.
    """

    limit: int
    """Limits the number of objects returned in the response."""

    offset: int
    """Skips the specified number of objects before fetching the results."""
