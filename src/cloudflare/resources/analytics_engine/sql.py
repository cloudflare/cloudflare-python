# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.analytics_engine import sql_query_params
from ...types.analytics_engine.sql_query_response import SqlQueryResponse

__all__ = ["SqlResource", "AsyncSqlResource"]


class SqlResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SqlResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return SqlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SqlResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return SqlResourceWithStreamingResponse(self)

    def query(
        self,
        *,
        account_id: str,
        body: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SqlQueryResponse:
        """Executes a SQL query against Workers Analytics Engine data.

        Pass the SQL query
        in the request body as plain text. The response uses newline-delimited JSON
        (NDJSON) by default, or a single JSON object when the query includes a FORMAT
        JSON clause. Prefer this method for longer queries that may exceed URL length
        limits.

        Args:
          body: Supply a SQL query to run against your Analytics Engine datasets. Use only
              SELECT statements. The service validates the query against a restricted SQL
              grammar before execution.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/analytics_engine/sql", account_id=account_id),
            body=maybe_transform(body, sql_query_params.SqlQueryParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SqlQueryResponse,
        )


class AsyncSqlResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSqlResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSqlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSqlResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncSqlResourceWithStreamingResponse(self)

    async def query(
        self,
        *,
        account_id: str,
        body: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SqlQueryResponse:
        """Executes a SQL query against Workers Analytics Engine data.

        Pass the SQL query
        in the request body as plain text. The response uses newline-delimited JSON
        (NDJSON) by default, or a single JSON object when the query includes a FORMAT
        JSON clause. Prefer this method for longer queries that may exceed URL length
        limits.

        Args:
          body: Supply a SQL query to run against your Analytics Engine datasets. Use only
              SELECT statements. The service validates the query against a restricted SQL
              grammar before execution.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/analytics_engine/sql", account_id=account_id),
            body=await async_maybe_transform(body, sql_query_params.SqlQueryParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SqlQueryResponse,
        )


class SqlResourceWithRawResponse:
    def __init__(self, sql: SqlResource) -> None:
        self._sql = sql

        self.query = to_raw_response_wrapper(
            sql.query,
        )


class AsyncSqlResourceWithRawResponse:
    def __init__(self, sql: AsyncSqlResource) -> None:
        self._sql = sql

        self.query = async_to_raw_response_wrapper(
            sql.query,
        )


class SqlResourceWithStreamingResponse:
    def __init__(self, sql: SqlResource) -> None:
        self._sql = sql

        self.query = to_streamed_response_wrapper(
            sql.query,
        )


class AsyncSqlResourceWithStreamingResponse:
    def __init__(self, sql: AsyncSqlResource) -> None:
        self._sql = sql

        self.query = async_to_streamed_response_wrapper(
            sql.query,
        )
