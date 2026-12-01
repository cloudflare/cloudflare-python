# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .sql import (
    SqlResource,
    AsyncSqlResource,
    SqlResourceWithRawResponse,
    AsyncSqlResourceWithRawResponse,
    SqlResourceWithStreamingResponse,
    AsyncSqlResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource

__all__ = ["AnalyticsEngineResource", "AsyncAnalyticsEngineResource"]


class AnalyticsEngineResource(SyncAPIResource):
    @cached_property
    def sql(self) -> SqlResource:
        return SqlResource(self._client)

    @cached_property
    def with_raw_response(self) -> AnalyticsEngineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AnalyticsEngineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AnalyticsEngineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AnalyticsEngineResourceWithStreamingResponse(self)


class AsyncAnalyticsEngineResource(AsyncAPIResource):
    @cached_property
    def sql(self) -> AsyncSqlResource:
        return AsyncSqlResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAnalyticsEngineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAnalyticsEngineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAnalyticsEngineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncAnalyticsEngineResourceWithStreamingResponse(self)


class AnalyticsEngineResourceWithRawResponse:
    def __init__(self, analytics_engine: AnalyticsEngineResource) -> None:
        self._analytics_engine = analytics_engine

    @cached_property
    def sql(self) -> SqlResourceWithRawResponse:
        return SqlResourceWithRawResponse(self._analytics_engine.sql)


class AsyncAnalyticsEngineResourceWithRawResponse:
    def __init__(self, analytics_engine: AsyncAnalyticsEngineResource) -> None:
        self._analytics_engine = analytics_engine

    @cached_property
    def sql(self) -> AsyncSqlResourceWithRawResponse:
        return AsyncSqlResourceWithRawResponse(self._analytics_engine.sql)


class AnalyticsEngineResourceWithStreamingResponse:
    def __init__(self, analytics_engine: AnalyticsEngineResource) -> None:
        self._analytics_engine = analytics_engine

    @cached_property
    def sql(self) -> SqlResourceWithStreamingResponse:
        return SqlResourceWithStreamingResponse(self._analytics_engine.sql)


class AsyncAnalyticsEngineResourceWithStreamingResponse:
    def __init__(self, analytics_engine: AsyncAnalyticsEngineResource) -> None:
        self._analytics_engine = analytics_engine

    @cached_property
    def sql(self) -> AsyncSqlResourceWithStreamingResponse:
        return AsyncSqlResourceWithStreamingResponse(self._analytics_engine.sql)
