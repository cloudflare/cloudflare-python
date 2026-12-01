# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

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
from ..._wrappers import ResultWrapper
from ...pagination import SyncSinglePage, AsyncSinglePage
from ..._base_client import AsyncPaginator, make_request_options
from ...types.zero_trust import region_update_params
from ...types.zero_trust.account_region import AccountRegion
from ...types.zero_trust.active_account_region import ActiveAccountRegion

__all__ = ["RegionsResource", "AsyncRegionsResource"]


class RegionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> RegionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return RegionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RegionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return RegionsResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        account_id: str,
        region_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Selects the region that the account uses for Cloudflare One.

        The region must be
        one of the account's available regions. Selecting the active region again has no
        effect.

        Args:
          account_id: Cloudflare account ID

          region_key: The key of a Data Localization Suite region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._put(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            body=maybe_transform({"region_key": region_key}, region_update_params.RegionUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )

    def list(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncSinglePage[AccountRegion]:
        """Lists the regions that the account can select for Cloudflare One.

        Returns an
        empty list if no regions are available to the account.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/regions", account_id=account_id),
            page=SyncSinglePage[AccountRegion],
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            model=AccountRegion,
        )

    def delete(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Clears the account's active region.

        This operation is idempotent. Clearing an
        account without an active region returns success with a `null` `region_key`.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._delete(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )

    def get(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Gets the region that the account is using for Cloudflare One.

        `region_key` is
        `null` if the account has not selected a region.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )


class AsyncRegionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncRegionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRegionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRegionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncRegionsResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        account_id: str,
        region_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Selects the region that the account uses for Cloudflare One.

        The region must be
        one of the account's available regions. Selecting the active region again has no
        effect.

        Args:
          account_id: Cloudflare account ID

          region_key: The key of a Data Localization Suite region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._put(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            body=await async_maybe_transform({"region_key": region_key}, region_update_params.RegionUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )

    def list(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AccountRegion, AsyncSinglePage[AccountRegion]]:
        """Lists the regions that the account can select for Cloudflare One.

        Returns an
        empty list if no regions are available to the account.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/regions", account_id=account_id),
            page=AsyncSinglePage[AccountRegion],
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            model=AccountRegion,
        )

    async def delete(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Clears the account's active region.

        This operation is idempotent. Clearing an
        account without an active region returns success with a `null` `region_key`.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._delete(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )

    async def get(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ActiveAccountRegion:
        """Gets the region that the account is using for Cloudflare One.

        `region_key` is
        `null` if the account has not selected a region.

        Args:
          account_id: Cloudflare account ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            ("https://api.cloudflare.com/client/v4" if not self._client._base_url_overridden else "")
            + path_template("/accounts/{account_id}/zerotrust/region", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[ActiveAccountRegion]._unwrapper,
            ),
            cast_to=cast(Type[ActiveAccountRegion], ResultWrapper[ActiveAccountRegion]),
        )


class RegionsResourceWithRawResponse:
    def __init__(self, regions: RegionsResource) -> None:
        self._regions = regions

        self.update = to_raw_response_wrapper(
            regions.update,
        )
        self.list = to_raw_response_wrapper(
            regions.list,
        )
        self.delete = to_raw_response_wrapper(
            regions.delete,
        )
        self.get = to_raw_response_wrapper(
            regions.get,
        )


class AsyncRegionsResourceWithRawResponse:
    def __init__(self, regions: AsyncRegionsResource) -> None:
        self._regions = regions

        self.update = async_to_raw_response_wrapper(
            regions.update,
        )
        self.list = async_to_raw_response_wrapper(
            regions.list,
        )
        self.delete = async_to_raw_response_wrapper(
            regions.delete,
        )
        self.get = async_to_raw_response_wrapper(
            regions.get,
        )


class RegionsResourceWithStreamingResponse:
    def __init__(self, regions: RegionsResource) -> None:
        self._regions = regions

        self.update = to_streamed_response_wrapper(
            regions.update,
        )
        self.list = to_streamed_response_wrapper(
            regions.list,
        )
        self.delete = to_streamed_response_wrapper(
            regions.delete,
        )
        self.get = to_streamed_response_wrapper(
            regions.get,
        )


class AsyncRegionsResourceWithStreamingResponse:
    def __init__(self, regions: AsyncRegionsResource) -> None:
        self._regions = regions

        self.update = async_to_streamed_response_wrapper(
            regions.update,
        )
        self.list = async_to_streamed_response_wrapper(
            regions.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            regions.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            regions.get,
        )
