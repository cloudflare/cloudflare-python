# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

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
from ..._base_client import make_request_options
from ...types.security_center import state_update_params
from ...types.security_center.state_get_response import StateGetResponse
from ...types.security_center.state_update_response import StateUpdateResponse

__all__ = ["StateResource", "AsyncStateResource"]


class StateResource(SyncAPIResource):
    """
    Account-level Security Insights configuration for enabling or disabling
    scheduled security scans.
    """

    @cached_property
    def with_raw_response(self) -> StateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return StateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return StateResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        account_id: str,
        scans_enabled: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[StateUpdateResponse]:
        """Updates account-level Security Center state.

        Currently supports enabling or
        disabling scans for the account. Returns the account's state after the update.

        Args:
          account_id: Identifier.

          scans_enabled: Enable or disable scans for the account.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._put(
            path_template("/accounts/{account_id}/security-center/state", account_id=account_id),
            body=maybe_transform({"scans_enabled": scans_enabled}, state_update_params.StateUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[StateUpdateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[StateUpdateResponse]], ResultWrapper[StateUpdateResponse]),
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
    ) -> Optional[StateGetResponse]:
        """
        Returns account-level Security Center state: whether scans are enabled for the
        account and whether the account was recently reactivated from a dormant state.

        Args:
          account_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/security-center/state", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[StateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[StateGetResponse]], ResultWrapper[StateGetResponse]),
        )


class AsyncStateResource(AsyncAPIResource):
    """
    Account-level Security Insights configuration for enabling or disabling
    scheduled security scans.
    """

    @cached_property
    def with_raw_response(self) -> AsyncStateResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStateResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStateResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncStateResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        account_id: str,
        scans_enabled: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[StateUpdateResponse]:
        """Updates account-level Security Center state.

        Currently supports enabling or
        disabling scans for the account. Returns the account's state after the update.

        Args:
          account_id: Identifier.

          scans_enabled: Enable or disable scans for the account.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._put(
            path_template("/accounts/{account_id}/security-center/state", account_id=account_id),
            body=await async_maybe_transform({"scans_enabled": scans_enabled}, state_update_params.StateUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[StateUpdateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[StateUpdateResponse]], ResultWrapper[StateUpdateResponse]),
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
    ) -> Optional[StateGetResponse]:
        """
        Returns account-level Security Center state: whether scans are enabled for the
        account and whether the account was recently reactivated from a dormant state.

        Args:
          account_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/security-center/state", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[StateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[StateGetResponse]], ResultWrapper[StateGetResponse]),
        )


class StateResourceWithRawResponse:
    def __init__(self, state: StateResource) -> None:
        self._state = state

        self.update = to_raw_response_wrapper(
            state.update,
        )
        self.get = to_raw_response_wrapper(
            state.get,
        )


class AsyncStateResourceWithRawResponse:
    def __init__(self, state: AsyncStateResource) -> None:
        self._state = state

        self.update = async_to_raw_response_wrapper(
            state.update,
        )
        self.get = async_to_raw_response_wrapper(
            state.get,
        )


class StateResourceWithStreamingResponse:
    def __init__(self, state: StateResource) -> None:
        self._state = state

        self.update = to_streamed_response_wrapper(
            state.update,
        )
        self.get = to_streamed_response_wrapper(
            state.get,
        )


class AsyncStateResourceWithStreamingResponse:
    def __init__(self, state: AsyncStateResource) -> None:
        self._state = state

        self.update = async_to_streamed_response_wrapper(
            state.update,
        )
        self.get = async_to_streamed_response_wrapper(
            state.get,
        )
