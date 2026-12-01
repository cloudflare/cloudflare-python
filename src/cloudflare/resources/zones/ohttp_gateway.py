# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, cast

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import ResultWrapper
from ..._base_client import make_request_options
from ...types.zones.ohttp_gateway_get_response import OhttpGatewayGetResponse
from ...types.zones.ohttp_gateway_create_response import OhttpGatewayCreateResponse
from ...types.zones.ohttp_gateway_delete_response import OhttpGatewayDeleteResponse

__all__ = ["OhttpGatewayResource", "AsyncOhttpGatewayResource"]


class OhttpGatewayResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> OhttpGatewayResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return OhttpGatewayResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> OhttpGatewayResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return OhttpGatewayResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayCreateResponse:
        """Idempotently enables OHTTP Gateway for the zone.

        Requires product subscription
        to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._put(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayCreateResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayCreateResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )

    def delete(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayDeleteResponse:
        """Idempotently disables Oblivious HTTP Gateway for the zone.

        Requires product
        subscription to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._delete(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayDeleteResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayDeleteResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )

    def get(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayGetResponse:
        """Returns the state of Oblivious HTTP enablement for the zone.

        Requires product
        subscription to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._get(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayGetResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayGetResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )


class AsyncOhttpGatewayResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncOhttpGatewayResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncOhttpGatewayResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncOhttpGatewayResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncOhttpGatewayResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayCreateResponse:
        """Idempotently enables OHTTP Gateway for the zone.

        Requires product subscription
        to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._put(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayCreateResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayCreateResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )

    async def delete(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayDeleteResponse:
        """Idempotently disables Oblivious HTTP Gateway for the zone.

        Requires product
        subscription to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._delete(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayDeleteResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayDeleteResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )

    async def get(
        self,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OhttpGatewayGetResponse:
        """Returns the state of Oblivious HTTP enablement for the zone.

        Requires product
        subscription to call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._get(
            path_template("/zones/{zone_id}/settings/ohttp-gateway", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[OhttpGatewayGetResponse]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OhttpGatewayGetResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )


class OhttpGatewayResourceWithRawResponse:
    def __init__(self, ohttp_gateway: OhttpGatewayResource) -> None:
        self._ohttp_gateway = ohttp_gateway

        self.create = to_raw_response_wrapper(
            ohttp_gateway.create,
        )
        self.delete = to_raw_response_wrapper(
            ohttp_gateway.delete,
        )
        self.get = to_raw_response_wrapper(
            ohttp_gateway.get,
        )


class AsyncOhttpGatewayResourceWithRawResponse:
    def __init__(self, ohttp_gateway: AsyncOhttpGatewayResource) -> None:
        self._ohttp_gateway = ohttp_gateway

        self.create = async_to_raw_response_wrapper(
            ohttp_gateway.create,
        )
        self.delete = async_to_raw_response_wrapper(
            ohttp_gateway.delete,
        )
        self.get = async_to_raw_response_wrapper(
            ohttp_gateway.get,
        )


class OhttpGatewayResourceWithStreamingResponse:
    def __init__(self, ohttp_gateway: OhttpGatewayResource) -> None:
        self._ohttp_gateway = ohttp_gateway

        self.create = to_streamed_response_wrapper(
            ohttp_gateway.create,
        )
        self.delete = to_streamed_response_wrapper(
            ohttp_gateway.delete,
        )
        self.get = to_streamed_response_wrapper(
            ohttp_gateway.get,
        )


class AsyncOhttpGatewayResourceWithStreamingResponse:
    def __init__(self, ohttp_gateway: AsyncOhttpGatewayResource) -> None:
        self._ohttp_gateway = ohttp_gateway

        self.create = async_to_streamed_response_wrapper(
            ohttp_gateway.create,
        )
        self.delete = async_to_streamed_response_wrapper(
            ohttp_gateway.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            ohttp_gateway.get,
        )
