# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast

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
from ...types.custom_pages import preview_token_create_params
from ...types.custom_pages.preview_token_create_response import PreviewTokenCreateResponse

__all__ = ["PreviewTokensResource", "AsyncPreviewTokensResource"]


class PreviewTokensResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PreviewTokensResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return PreviewTokensResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PreviewTokensResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return PreviewTokensResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        act: str,
        target: str,
        url: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[PreviewTokenCreateResponse]:
        """
        Creates a signed JWT for previewing an account or zone-level custom page before
        it is published.

        Args:
          act: The preview action type. Required for request parsing but not used in token
              generation. Typically set to "preview".

          target: The target custom page type to preview (e.g. "block:waf"). Encoded as the
              "endpoint" claim in the resulting JWT.

          url: The URL of the custom page content to preview. Encoded as the "zone" claim in
              the resulting JWT.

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
        return self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/custom_pages/preview_tokens",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=maybe_transform(
                {
                    "act": act,
                    "target": target,
                    "url": url,
                },
                preview_token_create_params.PreviewTokenCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[PreviewTokenCreateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[PreviewTokenCreateResponse]], ResultWrapper[PreviewTokenCreateResponse]),
        )


class AsyncPreviewTokensResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPreviewTokensResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPreviewTokensResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPreviewTokensResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncPreviewTokensResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        act: str,
        target: str,
        url: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[PreviewTokenCreateResponse]:
        """
        Creates a signed JWT for previewing an account or zone-level custom page before
        it is published.

        Args:
          act: The preview action type. Required for request parsing but not used in token
              generation. Typically set to "preview".

          target: The target custom page type to preview (e.g. "block:waf"). Encoded as the
              "endpoint" claim in the resulting JWT.

          url: The URL of the custom page content to preview. Encoded as the "zone" claim in
              the resulting JWT.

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
        return await self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/custom_pages/preview_tokens",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=await async_maybe_transform(
                {
                    "act": act,
                    "target": target,
                    "url": url,
                },
                preview_token_create_params.PreviewTokenCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[PreviewTokenCreateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[PreviewTokenCreateResponse]], ResultWrapper[PreviewTokenCreateResponse]),
        )


class PreviewTokensResourceWithRawResponse:
    def __init__(self, preview_tokens: PreviewTokensResource) -> None:
        self._preview_tokens = preview_tokens

        self.create = to_raw_response_wrapper(
            preview_tokens.create,
        )


class AsyncPreviewTokensResourceWithRawResponse:
    def __init__(self, preview_tokens: AsyncPreviewTokensResource) -> None:
        self._preview_tokens = preview_tokens

        self.create = async_to_raw_response_wrapper(
            preview_tokens.create,
        )


class PreviewTokensResourceWithStreamingResponse:
    def __init__(self, preview_tokens: PreviewTokensResource) -> None:
        self._preview_tokens = preview_tokens

        self.create = to_streamed_response_wrapper(
            preview_tokens.create,
        )


class AsyncPreviewTokensResourceWithStreamingResponse:
    def __init__(self, preview_tokens: AsyncPreviewTokensResource) -> None:
        self._preview_tokens = preview_tokens

        self.create = async_to_streamed_response_wrapper(
            preview_tokens.create,
        )
