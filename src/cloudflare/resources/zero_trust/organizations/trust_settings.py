# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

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
from ...._wrappers import ResultWrapper
from ...._base_client import make_request_options
from ....types.zero_trust.organizations import trust_setting_update_params, trust_setting_replace_params
from ....types.zero_trust.organizations.trust_setting_get_response import TrustSettingGetResponse
from ....types.zero_trust.organizations.trust_setting_delete_response import TrustSettingDeleteResponse
from ....types.zero_trust.organizations.trust_setting_update_response import TrustSettingUpdateResponse
from ....types.zero_trust.organizations.trust_setting_replace_response import TrustSettingReplaceResponse

__all__ = ["TrustSettingsResource", "AsyncTrustSettingsResource"]


class TrustSettingsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TrustSettingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return TrustSettingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TrustSettingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return TrustSettingsResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        account_id: str,
        grant_trust_to_all_accounts_in_org: bool | Omit = omit,
        trusting_accounts: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[TrustSettingUpdateResponse]:
        """
        Updates the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          grant_trust_to_all_accounts_in_org: Whether all accounts in the organization are trusted to use this account's
              cross-account Access resources.

          trusting_accounts: Explicit account IDs trusted to use this account's cross-account Access
              resources. At most 100 unique valid account IDs are accepted. Omitted from
              responses when empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._patch(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            body=maybe_transform(
                {
                    "grant_trust_to_all_accounts_in_org": grant_trust_to_all_accounts_in_org,
                    "trusting_accounts": trusting_accounts,
                },
                trust_setting_update_params.TrustSettingUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingUpdateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingUpdateResponse]], ResultWrapper[TrustSettingUpdateResponse]),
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
    ) -> Optional[TrustSettingDeleteResponse]:
        """
        Resets the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._delete(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingDeleteResponse]], ResultWrapper[TrustSettingDeleteResponse]),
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
    ) -> Optional[TrustSettingGetResponse]:
        """
        Returns the trust settings for your Zero Trust organization.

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
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingGetResponse]], ResultWrapper[TrustSettingGetResponse]),
        )

    def replace(
        self,
        *,
        account_id: str,
        grant_trust_to_all_accounts_in_org: bool,
        trusting_accounts: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[TrustSettingReplaceResponse]:
        """
        Replaces the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          grant_trust_to_all_accounts_in_org: Whether all accounts in the organization are trusted to use this account's
              cross-account Access resources.

          trusting_accounts: Explicit account IDs trusted to use this account's cross-account Access
              resources. At most 100 unique valid account IDs are accepted. Omitted from
              responses when empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._put(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            body=maybe_transform(
                {
                    "grant_trust_to_all_accounts_in_org": grant_trust_to_all_accounts_in_org,
                    "trusting_accounts": trusting_accounts,
                },
                trust_setting_replace_params.TrustSettingReplaceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingReplaceResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingReplaceResponse]], ResultWrapper[TrustSettingReplaceResponse]),
        )


class AsyncTrustSettingsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTrustSettingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTrustSettingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTrustSettingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncTrustSettingsResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        account_id: str,
        grant_trust_to_all_accounts_in_org: bool | Omit = omit,
        trusting_accounts: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[TrustSettingUpdateResponse]:
        """
        Updates the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          grant_trust_to_all_accounts_in_org: Whether all accounts in the organization are trusted to use this account's
              cross-account Access resources.

          trusting_accounts: Explicit account IDs trusted to use this account's cross-account Access
              resources. At most 100 unique valid account IDs are accepted. Omitted from
              responses when empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._patch(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "grant_trust_to_all_accounts_in_org": grant_trust_to_all_accounts_in_org,
                    "trusting_accounts": trusting_accounts,
                },
                trust_setting_update_params.TrustSettingUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingUpdateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingUpdateResponse]], ResultWrapper[TrustSettingUpdateResponse]),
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
    ) -> Optional[TrustSettingDeleteResponse]:
        """
        Resets the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._delete(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingDeleteResponse]], ResultWrapper[TrustSettingDeleteResponse]),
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
    ) -> Optional[TrustSettingGetResponse]:
        """
        Returns the trust settings for your Zero Trust organization.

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
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingGetResponse]], ResultWrapper[TrustSettingGetResponse]),
        )

    async def replace(
        self,
        *,
        account_id: str,
        grant_trust_to_all_accounts_in_org: bool,
        trusting_accounts: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[TrustSettingReplaceResponse]:
        """
        Replaces the trust settings for your Zero Trust organization.

        Args:
          account_id: Identifier.

          grant_trust_to_all_accounts_in_org: Whether all accounts in the organization are trusted to use this account's
              cross-account Access resources.

          trusting_accounts: Explicit account IDs trusted to use this account's cross-account Access
              resources. At most 100 unique valid account IDs are accepted. Omitted from
              responses when empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._put(
            path_template("/accounts/{account_id}/access/organizations/trust_settings", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "grant_trust_to_all_accounts_in_org": grant_trust_to_all_accounts_in_org,
                    "trusting_accounts": trusting_accounts,
                },
                trust_setting_replace_params.TrustSettingReplaceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[TrustSettingReplaceResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[TrustSettingReplaceResponse]], ResultWrapper[TrustSettingReplaceResponse]),
        )


class TrustSettingsResourceWithRawResponse:
    def __init__(self, trust_settings: TrustSettingsResource) -> None:
        self._trust_settings = trust_settings

        self.update = to_raw_response_wrapper(
            trust_settings.update,
        )
        self.delete = to_raw_response_wrapper(
            trust_settings.delete,
        )
        self.get = to_raw_response_wrapper(
            trust_settings.get,
        )
        self.replace = to_raw_response_wrapper(
            trust_settings.replace,
        )


class AsyncTrustSettingsResourceWithRawResponse:
    def __init__(self, trust_settings: AsyncTrustSettingsResource) -> None:
        self._trust_settings = trust_settings

        self.update = async_to_raw_response_wrapper(
            trust_settings.update,
        )
        self.delete = async_to_raw_response_wrapper(
            trust_settings.delete,
        )
        self.get = async_to_raw_response_wrapper(
            trust_settings.get,
        )
        self.replace = async_to_raw_response_wrapper(
            trust_settings.replace,
        )


class TrustSettingsResourceWithStreamingResponse:
    def __init__(self, trust_settings: TrustSettingsResource) -> None:
        self._trust_settings = trust_settings

        self.update = to_streamed_response_wrapper(
            trust_settings.update,
        )
        self.delete = to_streamed_response_wrapper(
            trust_settings.delete,
        )
        self.get = to_streamed_response_wrapper(
            trust_settings.get,
        )
        self.replace = to_streamed_response_wrapper(
            trust_settings.replace,
        )


class AsyncTrustSettingsResourceWithStreamingResponse:
    def __init__(self, trust_settings: AsyncTrustSettingsResource) -> None:
        self._trust_settings = trust_settings

        self.update = async_to_streamed_response_wrapper(
            trust_settings.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            trust_settings.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            trust_settings.get,
        )
        self.replace = async_to_streamed_response_wrapper(
            trust_settings.replace,
        )
