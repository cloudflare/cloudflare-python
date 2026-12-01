# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, cast

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import ResultWrapper
from ...._base_client import make_request_options
from ....types.brand_protection.v2 import query_get_params
from ....types.brand_protection.v2.query_get_response import QueryGetResponse

__all__ = ["QueriesResource", "AsyncQueriesResource"]


class QueriesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> QueriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return QueriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> QueriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return QueriesResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        account_id: str,
        id: str | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> QueryGetResponse:
        """Lists the account's saved domain queries, most recently updated first.

        Set `id`
        to return a single query object instead of an array. Set `page` or `per_page` to
        paginate the list; the response then includes `result_info`. Without them, every
        query is returned.

        Args:
          id: ID of a domain query. When set, `result` is that single query object instead of
              an array, and `page` and `per_page` are ignored.

          page: Page number for paginated list requests. Defaults to 1 when only per_page is
              supplied. Omit page and per_page to return every query.

          per_page: Number of queries per page for paginated list requests. Defaults to 100 when
              only page is supplied. Maximum 100. Omit page and per_page to return every
              query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            QueryGetResponse,
            self._get(
                path_template(
                    "/accounts/{account_id}/cloudforce-one/v2/brand-protection/domain/queries", account_id=account_id
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=maybe_transform(
                        {
                            "id": id,
                            "page": page,
                            "per_page": per_page,
                        },
                        query_get_params.QueryGetParams,
                    ),
                    post_parser=ResultWrapper[QueryGetResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[QueryGetResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class AsyncQueriesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncQueriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncQueriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncQueriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncQueriesResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        account_id: str,
        id: str | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> QueryGetResponse:
        """Lists the account's saved domain queries, most recently updated first.

        Set `id`
        to return a single query object instead of an array. Set `page` or `per_page` to
        paginate the list; the response then includes `result_info`. Without them, every
        query is returned.

        Args:
          id: ID of a domain query. When set, `result` is that single query object instead of
              an array, and `page` and `per_page` are ignored.

          page: Page number for paginated list requests. Defaults to 1 when only per_page is
              supplied. Omit page and per_page to return every query.

          per_page: Number of queries per page for paginated list requests. Defaults to 100 when
              only page is supplied. Maximum 100. Omit page and per_page to return every
              query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            QueryGetResponse,
            await self._get(
                path_template(
                    "/accounts/{account_id}/cloudforce-one/v2/brand-protection/domain/queries", account_id=account_id
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=await async_maybe_transform(
                        {
                            "id": id,
                            "page": page,
                            "per_page": per_page,
                        },
                        query_get_params.QueryGetParams,
                    ),
                    post_parser=ResultWrapper[QueryGetResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[QueryGetResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class QueriesResourceWithRawResponse:
    def __init__(self, queries: QueriesResource) -> None:
        self._queries = queries

        self.get = to_raw_response_wrapper(
            queries.get,
        )


class AsyncQueriesResourceWithRawResponse:
    def __init__(self, queries: AsyncQueriesResource) -> None:
        self._queries = queries

        self.get = async_to_raw_response_wrapper(
            queries.get,
        )


class QueriesResourceWithStreamingResponse:
    def __init__(self, queries: QueriesResource) -> None:
        self._queries = queries

        self.get = to_streamed_response_wrapper(
            queries.get,
        )


class AsyncQueriesResourceWithStreamingResponse:
    def __init__(self, queries: AsyncQueriesResource) -> None:
        self._queries = queries

        self.get = async_to_streamed_response_wrapper(
            queries.get,
        )
