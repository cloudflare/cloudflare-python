# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Optional, cast
from typing_extensions import Literal, overload

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, required_args, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.network_interconnects import interconnect_loa_params, interconnect_list_params, interconnect_create_params
from ...types.network_interconnects.interconnect_get_response import InterconnectGetResponse
from ...types.network_interconnects.interconnect_list_response import InterconnectListResponse
from ...types.network_interconnects.interconnect_create_response import InterconnectCreateResponse
from ...types.network_interconnects.interconnect_status_response import InterconnectStatusResponse
from ...types.network_interconnects.interconnect_loa_default_name_response import InterconnectLOADefaultNameResponse

__all__ = ["InterconnectsResource", "AsyncInterconnectsResource"]


class InterconnectsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> InterconnectsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return InterconnectsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> InterconnectsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return InterconnectsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        account_id: str,
        account: str,
        slot_id: str,
        type: str,
        speed: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        """
        Creates a new network interconnect for connecting Cloudflare's network to
        external networks. Interconnects provide dedicated bandwidth and reduced latency
        for traffic exchange.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        account_id: str,
        account: str,
        bandwidth: Literal["50M", "100M", "200M", "300M", "400M", "500M", "1G", "2G", "5G", "10G", "20G", "50G"],
        pairing_key: str,
        type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        """
        Creates a new network interconnect for connecting Cloudflare's network to
        external networks. Interconnects provide dedicated bandwidth and reduced latency
        for traffic exchange.

        Args:
          account_id: Customer account tag

          bandwidth: Bandwidth structure as visible through the customer-facing API.

          pairing_key: Pairing key provided by GCP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["account_id", "account", "slot_id", "type"], ["account_id", "account", "bandwidth", "pairing_key", "type"]
    )
    def create(
        self,
        *,
        account_id: str,
        account: str,
        slot_id: str | Omit = omit,
        type: str,
        speed: Optional[str] | Omit = omit,
        bandwidth: Literal["50M", "100M", "200M", "300M", "400M", "500M", "1G", "2G", "5G", "10G", "20G", "50G"]
        | Omit = omit,
        pairing_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            InterconnectCreateResponse,
            self._post(
                path_template("/accounts/{account_id}/cni/interconnects", account_id=account_id),
                body=maybe_transform(
                    {
                        "account": account,
                        "slot_id": slot_id,
                        "type": type,
                        "speed": speed,
                        "bandwidth": bandwidth,
                        "pairing_key": pairing_key,
                    },
                    interconnect_create_params.InterconnectCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectCreateResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def list(
        self,
        *,
        account_id: str,
        cursor: Optional[int] | Omit = omit,
        limit: Optional[int] | Omit = omit,
        site: Optional[str] | Omit = omit,
        type: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectListResponse:
        """Lists network interconnects of a single type configured for the account.

        The
        `type` query parameter selects the type to list; when omitted, only `direct`
        interconnects are returned.

        Args:
          account_id: Customer account tag

          site: If specified, only show interconnects located at the given site

          type: Type of interconnect to list, such as `direct` or `gcp_partner`. Defaults to
              `direct`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/cni/interconnects", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "site": site,
                        "type": type,
                    },
                    interconnect_list_params.InterconnectListParams,
                ),
            ),
            cast_to=InterconnectListResponse,
        )

    def delete(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Permanently removes a network interconnect configuration.

        The physical or
        virtual connection will be terminated.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/accounts/{account_id}/cni/interconnects/{icon}", account_id=account_id, icon=icon),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectGetResponse:
        """
        Retrieves configuration and status details for a specific network interconnect.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return cast(
            InterconnectGetResponse,
            self._get(
                path_template("/accounts/{account_id}/cni/interconnects/{icon}", account_id=account_id, icon=icon),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectGetResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def loa(
        self,
        icon: str,
        *,
        account_id: str,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Downloads the Letter of Authorization (LOA) for a network interconnect, required
        for physical cross-connect provisioning.

        Args:
          account_id: Customer account tag

          name: Custom name to use in the LOA instead of the account name (200 Character limit)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template("/accounts/{account_id}/cni/interconnects/{icon}/loa", account_id=account_id, icon=icon),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"name": name}, interconnect_loa_params.InterconnectLOAParams),
            ),
            cast_to=NoneType,
        )

    def loa_default_name(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectLOADefaultNameResponse:
        """
        Retrieves the default customer name that will be used in the LOA if no name is
        provided to the `/accounts/{account_id}/cni/interconnects/{icon}/loa` endpoint.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/cni/interconnects/{icon}/loa/default", account_id=account_id, icon=icon
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InterconnectLOADefaultNameResponse,
        )

    def status(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectStatusResponse:
        """
        Gets the current operational status of a network interconnect, including link
        state and traffic metrics.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return cast(
            InterconnectStatusResponse,
            self._get(
                path_template(
                    "/accounts/{account_id}/cni/interconnects/{icon}/status", account_id=account_id, icon=icon
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectStatusResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class AsyncInterconnectsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncInterconnectsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncInterconnectsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncInterconnectsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncInterconnectsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        account_id: str,
        account: str,
        slot_id: str,
        type: str,
        speed: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        """
        Creates a new network interconnect for connecting Cloudflare's network to
        external networks. Interconnects provide dedicated bandwidth and reduced latency
        for traffic exchange.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        account_id: str,
        account: str,
        bandwidth: Literal["50M", "100M", "200M", "300M", "400M", "500M", "1G", "2G", "5G", "10G", "20G", "50G"],
        pairing_key: str,
        type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        """
        Creates a new network interconnect for connecting Cloudflare's network to
        external networks. Interconnects provide dedicated bandwidth and reduced latency
        for traffic exchange.

        Args:
          account_id: Customer account tag

          bandwidth: Bandwidth structure as visible through the customer-facing API.

          pairing_key: Pairing key provided by GCP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["account_id", "account", "slot_id", "type"], ["account_id", "account", "bandwidth", "pairing_key", "type"]
    )
    async def create(
        self,
        *,
        account_id: str,
        account: str,
        slot_id: str | Omit = omit,
        type: str,
        speed: Optional[str] | Omit = omit,
        bandwidth: Literal["50M", "100M", "200M", "300M", "400M", "500M", "1G", "2G", "5G", "10G", "20G", "50G"]
        | Omit = omit,
        pairing_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectCreateResponse:
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            InterconnectCreateResponse,
            await self._post(
                path_template("/accounts/{account_id}/cni/interconnects", account_id=account_id),
                body=await async_maybe_transform(
                    {
                        "account": account,
                        "slot_id": slot_id,
                        "type": type,
                        "speed": speed,
                        "bandwidth": bandwidth,
                        "pairing_key": pairing_key,
                    },
                    interconnect_create_params.InterconnectCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectCreateResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def list(
        self,
        *,
        account_id: str,
        cursor: Optional[int] | Omit = omit,
        limit: Optional[int] | Omit = omit,
        site: Optional[str] | Omit = omit,
        type: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectListResponse:
        """Lists network interconnects of a single type configured for the account.

        The
        `type` query parameter selects the type to list; when omitted, only `direct`
        interconnects are returned.

        Args:
          account_id: Customer account tag

          site: If specified, only show interconnects located at the given site

          type: Type of interconnect to list, such as `direct` or `gcp_partner`. Defaults to
              `direct`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/cni/interconnects", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                        "site": site,
                        "type": type,
                    },
                    interconnect_list_params.InterconnectListParams,
                ),
            ),
            cast_to=InterconnectListResponse,
        )

    async def delete(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Permanently removes a network interconnect configuration.

        The physical or
        virtual connection will be terminated.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/accounts/{account_id}/cni/interconnects/{icon}", account_id=account_id, icon=icon),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectGetResponse:
        """
        Retrieves configuration and status details for a specific network interconnect.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return cast(
            InterconnectGetResponse,
            await self._get(
                path_template("/accounts/{account_id}/cni/interconnects/{icon}", account_id=account_id, icon=icon),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectGetResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def loa(
        self,
        icon: str,
        *,
        account_id: str,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Downloads the Letter of Authorization (LOA) for a network interconnect, required
        for physical cross-connect provisioning.

        Args:
          account_id: Customer account tag

          name: Custom name to use in the LOA instead of the account name (200 Character limit)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template("/accounts/{account_id}/cni/interconnects/{icon}/loa", account_id=account_id, icon=icon),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"name": name}, interconnect_loa_params.InterconnectLOAParams),
            ),
            cast_to=NoneType,
        )

    async def loa_default_name(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectLOADefaultNameResponse:
        """
        Retrieves the default customer name that will be used in the LOA if no name is
        provided to the `/accounts/{account_id}/cni/interconnects/{icon}/loa` endpoint.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/cni/interconnects/{icon}/loa/default", account_id=account_id, icon=icon
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InterconnectLOADefaultNameResponse,
        )

    async def status(
        self,
        icon: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InterconnectStatusResponse:
        """
        Gets the current operational status of a network interconnect, including link
        state and traffic metrics.

        Args:
          account_id: Customer account tag

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not icon:
            raise ValueError(f"Expected a non-empty value for `icon` but received {icon!r}")
        return cast(
            InterconnectStatusResponse,
            await self._get(
                path_template(
                    "/accounts/{account_id}/cni/interconnects/{icon}/status", account_id=account_id, icon=icon
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, InterconnectStatusResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class InterconnectsResourceWithRawResponse:
    def __init__(self, interconnects: InterconnectsResource) -> None:
        self._interconnects = interconnects

        self.create = to_raw_response_wrapper(
            interconnects.create,
        )
        self.list = to_raw_response_wrapper(
            interconnects.list,
        )
        self.delete = to_raw_response_wrapper(
            interconnects.delete,
        )
        self.get = to_raw_response_wrapper(
            interconnects.get,
        )
        self.loa = to_raw_response_wrapper(
            interconnects.loa,
        )
        self.loa_default_name = to_raw_response_wrapper(
            interconnects.loa_default_name,
        )
        self.status = to_raw_response_wrapper(
            interconnects.status,
        )


class AsyncInterconnectsResourceWithRawResponse:
    def __init__(self, interconnects: AsyncInterconnectsResource) -> None:
        self._interconnects = interconnects

        self.create = async_to_raw_response_wrapper(
            interconnects.create,
        )
        self.list = async_to_raw_response_wrapper(
            interconnects.list,
        )
        self.delete = async_to_raw_response_wrapper(
            interconnects.delete,
        )
        self.get = async_to_raw_response_wrapper(
            interconnects.get,
        )
        self.loa = async_to_raw_response_wrapper(
            interconnects.loa,
        )
        self.loa_default_name = async_to_raw_response_wrapper(
            interconnects.loa_default_name,
        )
        self.status = async_to_raw_response_wrapper(
            interconnects.status,
        )


class InterconnectsResourceWithStreamingResponse:
    def __init__(self, interconnects: InterconnectsResource) -> None:
        self._interconnects = interconnects

        self.create = to_streamed_response_wrapper(
            interconnects.create,
        )
        self.list = to_streamed_response_wrapper(
            interconnects.list,
        )
        self.delete = to_streamed_response_wrapper(
            interconnects.delete,
        )
        self.get = to_streamed_response_wrapper(
            interconnects.get,
        )
        self.loa = to_streamed_response_wrapper(
            interconnects.loa,
        )
        self.loa_default_name = to_streamed_response_wrapper(
            interconnects.loa_default_name,
        )
        self.status = to_streamed_response_wrapper(
            interconnects.status,
        )


class AsyncInterconnectsResourceWithStreamingResponse:
    def __init__(self, interconnects: AsyncInterconnectsResource) -> None:
        self._interconnects = interconnects

        self.create = async_to_streamed_response_wrapper(
            interconnects.create,
        )
        self.list = async_to_streamed_response_wrapper(
            interconnects.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            interconnects.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            interconnects.get,
        )
        self.loa = async_to_streamed_response_wrapper(
            interconnects.loa,
        )
        self.loa_default_name = async_to_streamed_response_wrapper(
            interconnects.loa_default_name,
        )
        self.status = async_to_streamed_response_wrapper(
            interconnects.status,
        )
