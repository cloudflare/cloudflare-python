# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ....._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._wrappers import ResultWrapper
from .....pagination import SyncCursorPagination, AsyncCursorPagination
from ....._base_client import AsyncPaginator, make_request_options
from .....types.workers.observability.agents import trace_get_params, trace_list_params, trace_events_params
from .....types.workers.observability.agents.trace_get_response import TraceGetResponse
from .....types.workers.observability.agents.trace_list_response import TraceListResponse
from .....types.workers.observability.agents.trace_events_response import TraceEventsResponse

__all__ = ["TracesResource", "AsyncTracesResource"]


class TracesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TracesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return TracesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TracesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return TracesResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        account_id: str,
        agent: str | Omit = omit,
        cursor: str | Omit = omit,
        from_: int | Omit = omit,
        per_page: int | Omit = omit,
        service: str | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPagination[TraceListResponse]:
        """
        Lists Traces with Agent activity in the window, newest activity first, including
        work without a Conversation ID. The window defaults to the last 24 hours. Each
        summary covers the Trace's Agent spans (invoke_agent, chat, execute_tool): the
        Agents and Conversation IDs seen, duration, token usage, models, providers, and
        LLM call, tool call and error counts.

        Args:
          agent: Only include work in which an Agent with this gen_ai.agent.name took part. With
              service, both must match the same Agent.

          cursor: Opaque cursor from result_info.cursors.after in the previous response. Send it
              with the same filters; its window replaces from and to.

          from_: Start of the search window, as Unix epoch milliseconds. Defaults to 24 hours
              before to. Clamped to the 7-day retention boundary; the effective value is in
              result_info.from.

          per_page: Maximum items to return per page. Defaults to 20.

          service: Only include work in which an Agent of this Worker service took part.

          to: End of the search window, as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/workers/observability/agents/traces", account_id=account_id),
            page=SyncCursorPagination[TraceListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent": agent,
                        "cursor": cursor,
                        "from_": from_,
                        "per_page": per_page,
                        "service": service,
                        "to": to,
                    },
                    trace_list_params.TraceListParams,
                ),
            ),
            model=TraceListResponse,
        )

    def events(
        self,
        trace_id: str,
        *,
        account_id: str,
        cursor: str | Omit = omit,
        from_: int | Omit = omit,
        per_page: int | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TraceEventsResponse:
        """
        Returns a page of a Trace's Agent spans (invoke_agent, chat, execute_tool) and
        their events, newest first. Trace and span IDs are the same as in the Worker's
        trace, and each span's parentSpanId links it into the Agent tree. Searches the
        full 7-day retention unless from or to narrow it. Continue with
        result_info.cursors.after; one page may not hold the whole tree.

        Args:
          trace_id: Trace ID: 32 hexadecimal characters, matched case-insensitively.

          cursor: Opaque cursor from result_info.cursors.after in the previous response. Send it
              with the same filters; its window replaces from and to.

          from_: Optional. Narrows the search, which by default covers the full 7-day retention,
              so any retained Trace ID can be fetched without a window. Start as Unix epoch
              milliseconds; the effective value is in result_info.from.

          per_page: Maximum items to return per page. Defaults to 100.

          to: Optional. Narrows the search; end as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not trace_id:
            raise ValueError(f"Expected a non-empty value for `trace_id` but received {trace_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/agents/traces/{trace_id}/events",
                account_id=account_id,
                trace_id=trace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "from_": from_,
                        "per_page": per_page,
                        "to": to,
                    },
                    trace_events_params.TraceEventsParams,
                ),
                post_parser=ResultWrapper[TraceEventsResponse]._unwrapper,
            ),
            cast_to=cast(Type[TraceEventsResponse], ResultWrapper[TraceEventsResponse]),
        )

    def get(
        self,
        trace_id: str,
        *,
        account_id: str,
        from_: int | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TraceGetResponse:
        """
        Returns the summary of one Trace with Agent activity, with the same fields as
        the Trace list. Searches the full 7-day retention unless from or to narrow it.
        List the Trace's Agent spans with /agents/traces/{traceId}/events.

        Args:
          trace_id: Trace ID: 32 hexadecimal characters, matched case-insensitively.

          from_: Optional. Narrows the search, which by default covers the full 7-day retention,
              so any retained Trace ID can be fetched without a window. Start as Unix epoch
              milliseconds; the effective value is in result_info.from.

          to: Optional. Narrows the search; end as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not trace_id:
            raise ValueError(f"Expected a non-empty value for `trace_id` but received {trace_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/agents/traces/{trace_id}",
                account_id=account_id,
                trace_id=trace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    trace_get_params.TraceGetParams,
                ),
                post_parser=ResultWrapper[TraceGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[TraceGetResponse], ResultWrapper[TraceGetResponse]),
        )


class AsyncTracesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTracesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTracesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTracesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncTracesResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        account_id: str,
        agent: str | Omit = omit,
        cursor: str | Omit = omit,
        from_: int | Omit = omit,
        per_page: int | Omit = omit,
        service: str | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[TraceListResponse, AsyncCursorPagination[TraceListResponse]]:
        """
        Lists Traces with Agent activity in the window, newest activity first, including
        work without a Conversation ID. The window defaults to the last 24 hours. Each
        summary covers the Trace's Agent spans (invoke_agent, chat, execute_tool): the
        Agents and Conversation IDs seen, duration, token usage, models, providers, and
        LLM call, tool call and error counts.

        Args:
          agent: Only include work in which an Agent with this gen_ai.agent.name took part. With
              service, both must match the same Agent.

          cursor: Opaque cursor from result_info.cursors.after in the previous response. Send it
              with the same filters; its window replaces from and to.

          from_: Start of the search window, as Unix epoch milliseconds. Defaults to 24 hours
              before to. Clamped to the 7-day retention boundary; the effective value is in
              result_info.from.

          per_page: Maximum items to return per page. Defaults to 20.

          service: Only include work in which an Agent of this Worker service took part.

          to: End of the search window, as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/workers/observability/agents/traces", account_id=account_id),
            page=AsyncCursorPagination[TraceListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent": agent,
                        "cursor": cursor,
                        "from_": from_,
                        "per_page": per_page,
                        "service": service,
                        "to": to,
                    },
                    trace_list_params.TraceListParams,
                ),
            ),
            model=TraceListResponse,
        )

    async def events(
        self,
        trace_id: str,
        *,
        account_id: str,
        cursor: str | Omit = omit,
        from_: int | Omit = omit,
        per_page: int | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TraceEventsResponse:
        """
        Returns a page of a Trace's Agent spans (invoke_agent, chat, execute_tool) and
        their events, newest first. Trace and span IDs are the same as in the Worker's
        trace, and each span's parentSpanId links it into the Agent tree. Searches the
        full 7-day retention unless from or to narrow it. Continue with
        result_info.cursors.after; one page may not hold the whole tree.

        Args:
          trace_id: Trace ID: 32 hexadecimal characters, matched case-insensitively.

          cursor: Opaque cursor from result_info.cursors.after in the previous response. Send it
              with the same filters; its window replaces from and to.

          from_: Optional. Narrows the search, which by default covers the full 7-day retention,
              so any retained Trace ID can be fetched without a window. Start as Unix epoch
              milliseconds; the effective value is in result_info.from.

          per_page: Maximum items to return per page. Defaults to 100.

          to: Optional. Narrows the search; end as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not trace_id:
            raise ValueError(f"Expected a non-empty value for `trace_id` but received {trace_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/agents/traces/{trace_id}/events",
                account_id=account_id,
                trace_id=trace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "from_": from_,
                        "per_page": per_page,
                        "to": to,
                    },
                    trace_events_params.TraceEventsParams,
                ),
                post_parser=ResultWrapper[TraceEventsResponse]._unwrapper,
            ),
            cast_to=cast(Type[TraceEventsResponse], ResultWrapper[TraceEventsResponse]),
        )

    async def get(
        self,
        trace_id: str,
        *,
        account_id: str,
        from_: int | Omit = omit,
        to: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TraceGetResponse:
        """
        Returns the summary of one Trace with Agent activity, with the same fields as
        the Trace list. Searches the full 7-day retention unless from or to narrow it.
        List the Trace's Agent spans with /agents/traces/{traceId}/events.

        Args:
          trace_id: Trace ID: 32 hexadecimal characters, matched case-insensitively.

          from_: Optional. Narrows the search, which by default covers the full 7-day retention,
              so any retained Trace ID can be fetched without a window. Start as Unix epoch
              milliseconds; the effective value is in result_info.from.

          to: Optional. Narrows the search; end as Unix epoch milliseconds. Defaults to now.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not trace_id:
            raise ValueError(f"Expected a non-empty value for `trace_id` but received {trace_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/agents/traces/{trace_id}",
                account_id=account_id,
                trace_id=trace_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    trace_get_params.TraceGetParams,
                ),
                post_parser=ResultWrapper[TraceGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[TraceGetResponse], ResultWrapper[TraceGetResponse]),
        )


class TracesResourceWithRawResponse:
    def __init__(self, traces: TracesResource) -> None:
        self._traces = traces

        self.list = to_raw_response_wrapper(
            traces.list,
        )
        self.events = to_raw_response_wrapper(
            traces.events,
        )
        self.get = to_raw_response_wrapper(
            traces.get,
        )


class AsyncTracesResourceWithRawResponse:
    def __init__(self, traces: AsyncTracesResource) -> None:
        self._traces = traces

        self.list = async_to_raw_response_wrapper(
            traces.list,
        )
        self.events = async_to_raw_response_wrapper(
            traces.events,
        )
        self.get = async_to_raw_response_wrapper(
            traces.get,
        )


class TracesResourceWithStreamingResponse:
    def __init__(self, traces: TracesResource) -> None:
        self._traces = traces

        self.list = to_streamed_response_wrapper(
            traces.list,
        )
        self.events = to_streamed_response_wrapper(
            traces.events,
        )
        self.get = to_streamed_response_wrapper(
            traces.get,
        )


class AsyncTracesResourceWithStreamingResponse:
    def __init__(self, traces: AsyncTracesResource) -> None:
        self._traces = traces

        self.list = async_to_streamed_response_wrapper(
            traces.list,
        )
        self.events = async_to_streamed_response_wrapper(
            traces.events,
        )
        self.get = async_to_streamed_response_wrapper(
            traces.get,
        )
