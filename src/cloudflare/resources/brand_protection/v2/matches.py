# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.brand_protection.v2 import match_get_params
from ....types.brand_protection.v2.match_get_response import MatchGetResponse

__all__ = ["MatchesResource", "AsyncMatchesResource"]


class MatchesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MatchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return MatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MatchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return MatchesResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        account_id: str,
        query_id: SequenceNotStr[str],
        domain_search: str | Omit = omit,
        include_dismissed: str | Omit = omit,
        include_domain_id: str | Omit = omit,
        limit: str | Omit = omit,
        offset: str | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal["domain", "first_seen", "registrar"] | Omit = omit,
        quality: Literal["high", "low"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MatchGetResponse:
        """
        Lists domains that matched one or more saved domain queries, most recently
        matched first by default. When you pass several comma-separated `query_id`
        values, matches are deduplicated by domain and each match includes a
        `match_details` array with per-query dismissed state. Set
        `include_domain_id=true` to get the `domain_id` needed to dismiss or undismiss a
        match.

        Args:
          query_id: ID of a domain query, or a comma-separated list of domain query IDs. When you
              pass several IDs, matches are deduplicated by domain and each match includes a
              `match_details` array with per-query metadata and dismissed state.

          domain_search: Return only matches whose domain contains this text (case-insensitive).

          include_dismissed: Set to `false` to exclude dismissed matches. Dismissed matches are included when
              this is omitted or `true`.

          include_domain_id: Set to `true` to include `domain_id` on each match. Required to dismiss or
              undismiss a match. Defaults to `false`.

          limit: Maximum number of matches to return. Defaults to 50.

          offset: Number of matches to skip, for pagination. Defaults to 0.

          order: Sort direction: `asc` or `desc`. Defaults to `desc`. For single-query requests,
              `asc` applies only when `orderBy` is set.

          order_by: Field to sort by: `domain`, `first_seen`, or `registrar`. Defaults to
              `first_seen`.

          quality: Filter matches by quality. Options: 'high' or 'low'

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/brand-protection/domain/matches", account_id=account_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "query_id": query_id,
                        "domain_search": domain_search,
                        "include_dismissed": include_dismissed,
                        "include_domain_id": include_domain_id,
                        "limit": limit,
                        "offset": offset,
                        "order": order,
                        "order_by": order_by,
                        "quality": quality,
                    },
                    match_get_params.MatchGetParams,
                ),
            ),
            cast_to=MatchGetResponse,
        )


class AsyncMatchesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncMatchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMatchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncMatchesResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        account_id: str,
        query_id: SequenceNotStr[str],
        domain_search: str | Omit = omit,
        include_dismissed: str | Omit = omit,
        include_domain_id: str | Omit = omit,
        limit: str | Omit = omit,
        offset: str | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal["domain", "first_seen", "registrar"] | Omit = omit,
        quality: Literal["high", "low"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MatchGetResponse:
        """
        Lists domains that matched one or more saved domain queries, most recently
        matched first by default. When you pass several comma-separated `query_id`
        values, matches are deduplicated by domain and each match includes a
        `match_details` array with per-query dismissed state. Set
        `include_domain_id=true` to get the `domain_id` needed to dismiss or undismiss a
        match.

        Args:
          query_id: ID of a domain query, or a comma-separated list of domain query IDs. When you
              pass several IDs, matches are deduplicated by domain and each match includes a
              `match_details` array with per-query metadata and dismissed state.

          domain_search: Return only matches whose domain contains this text (case-insensitive).

          include_dismissed: Set to `false` to exclude dismissed matches. Dismissed matches are included when
              this is omitted or `true`.

          include_domain_id: Set to `true` to include `domain_id` on each match. Required to dismiss or
              undismiss a match. Defaults to `false`.

          limit: Maximum number of matches to return. Defaults to 50.

          offset: Number of matches to skip, for pagination. Defaults to 0.

          order: Sort direction: `asc` or `desc`. Defaults to `desc`. For single-query requests,
              `asc` applies only when `orderBy` is set.

          order_by: Field to sort by: `domain`, `first_seen`, or `registrar`. Defaults to
              `first_seen`.

          quality: Filter matches by quality. Options: 'high' or 'low'

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/brand-protection/domain/matches", account_id=account_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "query_id": query_id,
                        "domain_search": domain_search,
                        "include_dismissed": include_dismissed,
                        "include_domain_id": include_domain_id,
                        "limit": limit,
                        "offset": offset,
                        "order": order,
                        "order_by": order_by,
                        "quality": quality,
                    },
                    match_get_params.MatchGetParams,
                ),
            ),
            cast_to=MatchGetResponse,
        )


class MatchesResourceWithRawResponse:
    def __init__(self, matches: MatchesResource) -> None:
        self._matches = matches

        self.get = to_raw_response_wrapper(
            matches.get,
        )


class AsyncMatchesResourceWithRawResponse:
    def __init__(self, matches: AsyncMatchesResource) -> None:
        self._matches = matches

        self.get = async_to_raw_response_wrapper(
            matches.get,
        )


class MatchesResourceWithStreamingResponse:
    def __init__(self, matches: MatchesResource) -> None:
        self._matches = matches

        self.get = to_streamed_response_wrapper(
            matches.get,
        )


class AsyncMatchesResourceWithStreamingResponse:
    def __init__(self, matches: AsyncMatchesResource) -> None:
        self._matches = matches

        self.get = async_to_streamed_response_wrapper(
            matches.get,
        )
