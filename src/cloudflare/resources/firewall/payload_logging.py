# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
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
from ..._base_client import make_request_options
from ...types.firewall import payload_logging_update_params
from ...types.firewall.payload_logging_key import PayloadLoggingKey

__all__ = ["PayloadLoggingResource", "AsyncPayloadLoggingResource"]


class PayloadLoggingResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PayloadLoggingResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return PayloadLoggingResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PayloadLoggingResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return PayloadLoggingResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        public_key: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Creates or replaces the public key that payload logging uses to encrypt matched
        payloads for the account or zone. It applies to every zone in the account or
        zone that has no zone key. Requires a plan that includes payload logging
        (Enterprise); otherwise it returns 403.

        Args:
          public_key: Defines the X25519 public key, as standard base64 of exactly 32 bytes, that
              encrypts matched payloads. Cloudflare stores only the public key; keep the
              private key to decrypt logged payloads.

          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._put(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=maybe_transform({"public_key": public_key}, payload_logging_update_params.PayloadLoggingUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )

    def delete(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Deletes the payload logging public key of the account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._delete(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )

    def get(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Fetches the public key that payload logging uses to encrypt matched payloads for
        the account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._get(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )


class AsyncPayloadLoggingResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPayloadLoggingResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPayloadLoggingResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPayloadLoggingResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncPayloadLoggingResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        public_key: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Creates or replaces the public key that payload logging uses to encrypt matched
        payloads for the account or zone. It applies to every zone in the account or
        zone that has no zone key. Requires a plan that includes payload logging
        (Enterprise); otherwise it returns 403.

        Args:
          public_key: Defines the X25519 public key, as standard base64 of exactly 32 bytes, that
              encrypts matched payloads. Cloudflare stores only the public key; keep the
              private key to decrypt logged payloads.

          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._put(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=await async_maybe_transform(
                {"public_key": public_key}, payload_logging_update_params.PayloadLoggingUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )

    async def delete(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Deletes the payload logging public key of the account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._delete(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )

    async def get(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PayloadLoggingKey:
        """
        Fetches the public key that payload logging uses to encrypt matched payloads for
        the account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._get(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/firewall/payload_logging/key",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[PayloadLoggingKey]._unwrapper,
            ),
            cast_to=cast(Type[PayloadLoggingKey], ResultWrapper[PayloadLoggingKey]),
        )


class PayloadLoggingResourceWithRawResponse:
    def __init__(self, payload_logging: PayloadLoggingResource) -> None:
        self._payload_logging = payload_logging

        self.update = to_raw_response_wrapper(
            payload_logging.update,
        )
        self.delete = to_raw_response_wrapper(
            payload_logging.delete,
        )
        self.get = to_raw_response_wrapper(
            payload_logging.get,
        )


class AsyncPayloadLoggingResourceWithRawResponse:
    def __init__(self, payload_logging: AsyncPayloadLoggingResource) -> None:
        self._payload_logging = payload_logging

        self.update = async_to_raw_response_wrapper(
            payload_logging.update,
        )
        self.delete = async_to_raw_response_wrapper(
            payload_logging.delete,
        )
        self.get = async_to_raw_response_wrapper(
            payload_logging.get,
        )


class PayloadLoggingResourceWithStreamingResponse:
    def __init__(self, payload_logging: PayloadLoggingResource) -> None:
        self._payload_logging = payload_logging

        self.update = to_streamed_response_wrapper(
            payload_logging.update,
        )
        self.delete = to_streamed_response_wrapper(
            payload_logging.delete,
        )
        self.get = to_streamed_response_wrapper(
            payload_logging.get,
        )


class AsyncPayloadLoggingResourceWithStreamingResponse:
    def __init__(self, payload_logging: AsyncPayloadLoggingResource) -> None:
        self._payload_logging = payload_logging

        self.update = async_to_streamed_response_wrapper(
            payload_logging.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            payload_logging.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            payload_logging.get,
        )
