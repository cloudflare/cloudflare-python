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
from ....._base_client import make_request_options
from .....types.workers.observability.issues import (
    automation_list_params,
    automation_create_params,
    automation_update_params,
)
from .....types.workers.observability.issues.automation_get_response import AutomationGetResponse
from .....types.workers.observability.issues.automation_list_response import AutomationListResponse
from .....types.workers.observability.issues.automation_create_response import AutomationCreateResponse
from .....types.workers.observability.issues.automation_delete_response import AutomationDeleteResponse
from .....types.workers.observability.issues.automation_update_response import AutomationUpdateResponse

__all__ = ["AutomationsResource", "AsyncAutomationsResource"]


class AutomationsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AutomationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AutomationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AutomationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AutomationsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        account_id: str,
        policy_id: str,
        after_inactivity_seconds: int | Omit = omit,
        after_occurrences: int | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationCreateResponse:
        """
        Create an account or service issue automation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/workers/observability/issues/automations", account_id=account_id),
            body=maybe_transform(
                {
                    "policy_id": policy_id,
                    "after_inactivity_seconds": after_inactivity_seconds,
                    "after_occurrences": after_occurrences,
                    "enabled": enabled,
                    "name": name,
                    "service": service,
                },
                automation_create_params.AutomationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationCreateResponse], ResultWrapper[AutomationCreateResponse]),
        )

    def update(
        self,
        automation_id: str,
        *,
        account_id: str,
        policy_id: str,
        after_inactivity_seconds: int | Omit = omit,
        after_occurrences: int | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationUpdateResponse:
        """
        Replace an issue automation configuration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._put(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            body=maybe_transform(
                {
                    "policy_id": policy_id,
                    "after_inactivity_seconds": after_inactivity_seconds,
                    "after_occurrences": after_occurrences,
                    "enabled": enabled,
                    "name": name,
                    "service": service,
                },
                automation_update_params.AutomationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationUpdateResponse], ResultWrapper[AutomationUpdateResponse]),
        )

    def list(
        self,
        *,
        account_id: str,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationListResponse:
        """
        List account and service issue automations.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/workers/observability/issues/automations", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"service": service}, automation_list_params.AutomationListParams),
                post_parser=ResultWrapper[AutomationListResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationListResponse], ResultWrapper[AutomationListResponse]),
        )

    def delete(
        self,
        automation_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationDeleteResponse:
        """
        Delete an issue automation while preserving its historical runs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationDeleteResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationDeleteResponse], ResultWrapper[AutomationDeleteResponse]),
        )

    def get(
        self,
        automation_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationGetResponse:
        """
        Retrieve an issue automation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationGetResponse], ResultWrapper[AutomationGetResponse]),
        )


class AsyncAutomationsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAutomationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAutomationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAutomationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncAutomationsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        account_id: str,
        policy_id: str,
        after_inactivity_seconds: int | Omit = omit,
        after_occurrences: int | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationCreateResponse:
        """
        Create an account or service issue automation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/workers/observability/issues/automations", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "policy_id": policy_id,
                    "after_inactivity_seconds": after_inactivity_seconds,
                    "after_occurrences": after_occurrences,
                    "enabled": enabled,
                    "name": name,
                    "service": service,
                },
                automation_create_params.AutomationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationCreateResponse], ResultWrapper[AutomationCreateResponse]),
        )

    async def update(
        self,
        automation_id: str,
        *,
        account_id: str,
        policy_id: str,
        after_inactivity_seconds: int | Omit = omit,
        after_occurrences: int | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationUpdateResponse:
        """
        Replace an issue automation configuration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._put(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            body=await async_maybe_transform(
                {
                    "policy_id": policy_id,
                    "after_inactivity_seconds": after_inactivity_seconds,
                    "after_occurrences": after_occurrences,
                    "enabled": enabled,
                    "name": name,
                    "service": service,
                },
                automation_update_params.AutomationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationUpdateResponse], ResultWrapper[AutomationUpdateResponse]),
        )

    async def list(
        self,
        *,
        account_id: str,
        service: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationListResponse:
        """
        List account and service issue automations.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/workers/observability/issues/automations", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"service": service}, automation_list_params.AutomationListParams),
                post_parser=ResultWrapper[AutomationListResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationListResponse], ResultWrapper[AutomationListResponse]),
        )

    async def delete(
        self,
        automation_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationDeleteResponse:
        """
        Delete an issue automation while preserving its historical runs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationDeleteResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationDeleteResponse], ResultWrapper[AutomationDeleteResponse]),
        )

    async def get(
        self,
        automation_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AutomationGetResponse:
        """
        Retrieve an issue automation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not automation_id:
            raise ValueError(f"Expected a non-empty value for `automation_id` but received {automation_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/automations/{automation_id}",
                account_id=account_id,
                automation_id=automation_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[AutomationGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[AutomationGetResponse], ResultWrapper[AutomationGetResponse]),
        )


class AutomationsResourceWithRawResponse:
    def __init__(self, automations: AutomationsResource) -> None:
        self._automations = automations

        self.create = to_raw_response_wrapper(
            automations.create,
        )
        self.update = to_raw_response_wrapper(
            automations.update,
        )
        self.list = to_raw_response_wrapper(
            automations.list,
        )
        self.delete = to_raw_response_wrapper(
            automations.delete,
        )
        self.get = to_raw_response_wrapper(
            automations.get,
        )


class AsyncAutomationsResourceWithRawResponse:
    def __init__(self, automations: AsyncAutomationsResource) -> None:
        self._automations = automations

        self.create = async_to_raw_response_wrapper(
            automations.create,
        )
        self.update = async_to_raw_response_wrapper(
            automations.update,
        )
        self.list = async_to_raw_response_wrapper(
            automations.list,
        )
        self.delete = async_to_raw_response_wrapper(
            automations.delete,
        )
        self.get = async_to_raw_response_wrapper(
            automations.get,
        )


class AutomationsResourceWithStreamingResponse:
    def __init__(self, automations: AutomationsResource) -> None:
        self._automations = automations

        self.create = to_streamed_response_wrapper(
            automations.create,
        )
        self.update = to_streamed_response_wrapper(
            automations.update,
        )
        self.list = to_streamed_response_wrapper(
            automations.list,
        )
        self.delete = to_streamed_response_wrapper(
            automations.delete,
        )
        self.get = to_streamed_response_wrapper(
            automations.get,
        )


class AsyncAutomationsResourceWithStreamingResponse:
    def __init__(self, automations: AsyncAutomationsResource) -> None:
        self._automations = automations

        self.create = async_to_streamed_response_wrapper(
            automations.create,
        )
        self.update = async_to_streamed_response_wrapper(
            automations.update,
        )
        self.list = async_to_streamed_response_wrapper(
            automations.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            automations.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            automations.get,
        )
