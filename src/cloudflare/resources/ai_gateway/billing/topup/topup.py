# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Type, Iterable, cast

import httpx

from .config import (
    ConfigResource,
    AsyncConfigResource,
    ConfigResourceWithRawResponse,
    AsyncConfigResourceWithRawResponse,
    ConfigResourceWithStreamingResponse,
    AsyncConfigResourceWithStreamingResponse,
)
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
from ....._base_client import make_request_options
from .....types.ai_gateway.billing import topup_create_params, topup_status_params, topup_eligibility_params
from .....types.ai_gateway.billing.topup_create_response import TopupCreateResponse
from .....types.ai_gateway.billing.topup_limits_response import TopupLimitsResponse
from .....types.ai_gateway.billing.topup_status_response import TopupStatusResponse
from .....types.ai_gateway.billing.topup_eligibility_response import TopupEligibilityResponse
from .....types.ai_gateway.billing.topup_get_eligibility_response import TopupGetEligibilityResponse

__all__ = ["TopupResource", "AsyncTopupResource"]


class TopupResource(SyncAPIResource):
    @cached_property
    def config(self) -> ConfigResource:
        return ConfigResource(self._client)

    @cached_property
    def with_raw_response(self) -> TopupResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return TopupResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TopupResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return TopupResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        account_id: str,
        amount: int,
        payment_method_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupCreateResponse:
        """
        Create a credit top-up for the given account, charged to the account's default
        payment method. Requires a dashboard session; API token, OAuth, and service
        credentials receive 403.

        Args:
          amount: Top-up amount in cents (min 1000).

          payment_method_id: Payment method to charge instead of the customer's default payment method.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup", account_id=account_id),
            body=maybe_transform(
                {
                    "amount": amount,
                    "payment_method_id": payment_method_id,
                },
                topup_create_params.TopupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupCreateResponse], ResultWrapper[TopupCreateResponse]),
        )

    @typing_extensions.deprecated("deprecated")
    def eligibility(
        self,
        *,
        account_id: str,
        contract_version: int | Omit = omit,
        payment_methods: Iterable[topup_eligibility_params.PaymentMethod] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupEligibilityResponse:
        """
        Deprecated: use GET /topup/eligibility, which reads the account's payment
        methods itself. This endpoint keeps working while that one answers 409 for the
        account. Reports whether the account can make a manual top-up, given the payment
        methods in the request body. Advisory only: every top-up checks again.

        Args:
          contract_version: Not accepted: any value answers 400. Read the current eligibility with GET
              /topup/eligibility.

          payment_methods: The account's payment methods. Omit it, or send an empty list, when there are
              none.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/eligibility", account_id=account_id),
            body=maybe_transform(
                {
                    "contract_version": contract_version,
                    "payment_methods": payment_methods,
                },
                topup_eligibility_params.TopupEligibilityParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupEligibilityResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupEligibilityResponse], ResultWrapper[TopupEligibilityResponse]),
        )

    def get_eligibility(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupGetEligibilityResponse:
        """
        Reports whether the account can top up: its payment methods and whether each can
        pay for a top-up, whether a manual top-up is available and its limits, and the
        auto top-up state. Advisory only: every top-up checks again. Answers 409 while
        this endpoint isn't available for the account yet.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/eligibility", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupGetEligibilityResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupGetEligibilityResponse], ResultWrapper[TopupGetEligibilityResponse]),
        )

    @typing_extensions.deprecated("deprecated")
    def limits(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupLimitsResponse:
        """Deprecated: use `manual_topup.limits` from GET /topup/eligibility.

        Retrieve the
        minimum and maximum allowed top-up amounts (in cents) for this account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/limits", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupLimitsResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupLimitsResponse], ResultWrapper[TopupLimitsResponse]),
        )

    def status(
        self,
        *,
        account_id: str,
        payment_intent_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupStatusResponse:
        """
        Get the payment processing status of a top-up by its top-up identifier.

        Args:
          payment_intent_id: Top-up identifier to check status for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/status", account_id=account_id),
            body=maybe_transform({"payment_intent_id": payment_intent_id}, topup_status_params.TopupStatusParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupStatusResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupStatusResponse], ResultWrapper[TopupStatusResponse]),
        )


class AsyncTopupResource(AsyncAPIResource):
    @cached_property
    def config(self) -> AsyncConfigResource:
        return AsyncConfigResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncTopupResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTopupResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTopupResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncTopupResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        account_id: str,
        amount: int,
        payment_method_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupCreateResponse:
        """
        Create a credit top-up for the given account, charged to the account's default
        payment method. Requires a dashboard session; API token, OAuth, and service
        credentials receive 403.

        Args:
          amount: Top-up amount in cents (min 1000).

          payment_method_id: Payment method to charge instead of the customer's default payment method.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "amount": amount,
                    "payment_method_id": payment_method_id,
                },
                topup_create_params.TopupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupCreateResponse], ResultWrapper[TopupCreateResponse]),
        )

    @typing_extensions.deprecated("deprecated")
    async def eligibility(
        self,
        *,
        account_id: str,
        contract_version: int | Omit = omit,
        payment_methods: Iterable[topup_eligibility_params.PaymentMethod] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupEligibilityResponse:
        """
        Deprecated: use GET /topup/eligibility, which reads the account's payment
        methods itself. This endpoint keeps working while that one answers 409 for the
        account. Reports whether the account can make a manual top-up, given the payment
        methods in the request body. Advisory only: every top-up checks again.

        Args:
          contract_version: Not accepted: any value answers 400. Read the current eligibility with GET
              /topup/eligibility.

          payment_methods: The account's payment methods. Omit it, or send an empty list, when there are
              none.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/eligibility", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "contract_version": contract_version,
                    "payment_methods": payment_methods,
                },
                topup_eligibility_params.TopupEligibilityParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupEligibilityResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupEligibilityResponse], ResultWrapper[TopupEligibilityResponse]),
        )

    async def get_eligibility(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupGetEligibilityResponse:
        """
        Reports whether the account can top up: its payment methods and whether each can
        pay for a top-up, whether a manual top-up is available and its limits, and the
        auto top-up state. Advisory only: every top-up checks again. Answers 409 while
        this endpoint isn't available for the account yet.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/eligibility", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupGetEligibilityResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupGetEligibilityResponse], ResultWrapper[TopupGetEligibilityResponse]),
        )

    @typing_extensions.deprecated("deprecated")
    async def limits(
        self,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupLimitsResponse:
        """Deprecated: use `manual_topup.limits` from GET /topup/eligibility.

        Retrieve the
        minimum and maximum allowed top-up amounts (in cents) for this account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/limits", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupLimitsResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupLimitsResponse], ResultWrapper[TopupLimitsResponse]),
        )

    async def status(
        self,
        *,
        account_id: str,
        payment_intent_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TopupStatusResponse:
        """
        Get the payment processing status of a top-up by its top-up identifier.

        Args:
          payment_intent_id: Top-up identifier to check status for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/ai-gateway/billing/topup/status", account_id=account_id),
            body=await async_maybe_transform(
                {"payment_intent_id": payment_intent_id}, topup_status_params.TopupStatusParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[TopupStatusResponse]._unwrapper,
            ),
            cast_to=cast(Type[TopupStatusResponse], ResultWrapper[TopupStatusResponse]),
        )


class TopupResourceWithRawResponse:
    def __init__(self, topup: TopupResource) -> None:
        self._topup = topup

        self.create = to_raw_response_wrapper(
            topup.create,
        )
        self.eligibility = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                topup.eligibility,  # pyright: ignore[reportDeprecated],
            )
        )
        self.get_eligibility = to_raw_response_wrapper(
            topup.get_eligibility,
        )
        self.limits = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                topup.limits,  # pyright: ignore[reportDeprecated],
            )
        )
        self.status = to_raw_response_wrapper(
            topup.status,
        )

    @cached_property
    def config(self) -> ConfigResourceWithRawResponse:
        return ConfigResourceWithRawResponse(self._topup.config)


class AsyncTopupResourceWithRawResponse:
    def __init__(self, topup: AsyncTopupResource) -> None:
        self._topup = topup

        self.create = async_to_raw_response_wrapper(
            topup.create,
        )
        self.eligibility = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                topup.eligibility,  # pyright: ignore[reportDeprecated],
            )
        )
        self.get_eligibility = async_to_raw_response_wrapper(
            topup.get_eligibility,
        )
        self.limits = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                topup.limits,  # pyright: ignore[reportDeprecated],
            )
        )
        self.status = async_to_raw_response_wrapper(
            topup.status,
        )

    @cached_property
    def config(self) -> AsyncConfigResourceWithRawResponse:
        return AsyncConfigResourceWithRawResponse(self._topup.config)


class TopupResourceWithStreamingResponse:
    def __init__(self, topup: TopupResource) -> None:
        self._topup = topup

        self.create = to_streamed_response_wrapper(
            topup.create,
        )
        self.eligibility = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                topup.eligibility,  # pyright: ignore[reportDeprecated],
            )
        )
        self.get_eligibility = to_streamed_response_wrapper(
            topup.get_eligibility,
        )
        self.limits = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                topup.limits,  # pyright: ignore[reportDeprecated],
            )
        )
        self.status = to_streamed_response_wrapper(
            topup.status,
        )

    @cached_property
    def config(self) -> ConfigResourceWithStreamingResponse:
        return ConfigResourceWithStreamingResponse(self._topup.config)


class AsyncTopupResourceWithStreamingResponse:
    def __init__(self, topup: AsyncTopupResource) -> None:
        self._topup = topup

        self.create = async_to_streamed_response_wrapper(
            topup.create,
        )
        self.eligibility = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                topup.eligibility,  # pyright: ignore[reportDeprecated],
            )
        )
        self.get_eligibility = async_to_streamed_response_wrapper(
            topup.get_eligibility,
        )
        self.limits = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                topup.limits,  # pyright: ignore[reportDeprecated],
            )
        )
        self.status = async_to_streamed_response_wrapper(
            topup.status,
        )

    @cached_property
    def config(self) -> AsyncConfigResourceWithStreamingResponse:
        return AsyncConfigResourceWithStreamingResponse(self._topup.config)
