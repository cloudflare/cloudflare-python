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
from ...pagination import SyncV4PagePaginationArray, AsyncV4PagePaginationArray
from ..._base_client import AsyncPaginator, make_request_options
from ...types.origin_tls_client_auth import zone_certificate_list_params, zone_certificate_create_params
from ...types.origin_tls_client_auth.zone_certificate_get_response import ZoneCertificateGetResponse
from ...types.origin_tls_client_auth.zone_certificate_list_response import ZoneCertificateListResponse
from ...types.origin_tls_client_auth.zone_certificate_create_response import ZoneCertificateCreateResponse
from ...types.origin_tls_client_auth.zone_certificate_delete_response import ZoneCertificateDeleteResponse

__all__ = ["ZoneCertificatesResource", "AsyncZoneCertificatesResource"]


class ZoneCertificatesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ZoneCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return ZoneCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ZoneCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return ZoneCertificatesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        zone_id: str,
        certificate: str,
        private_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateCreateResponse]:
        """
        Upload your own certificate you want Cloudflare to use for edge-to-origin
        communication to override the shared certificate. Please note that it is
        important to keep only one certificate active. Also, make sure to enable
        zone-level authenticated origin pulls by making a PUT call to settings endpoint
        to see the uploaded certificate in use.

        Args:
          zone_id: Identifier.

          certificate: The zone's leaf certificate.

          private_key: The zone's private key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._post(
            path_template("/zones/{zone_id}/origin_tls_client_auth", zone_id=zone_id),
            body=maybe_transform(
                {
                    "certificate": certificate,
                    "private_key": private_key,
                },
                zone_certificate_create_params.ZoneCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateCreateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateCreateResponse]], ResultWrapper[ZoneCertificateCreateResponse]),
        )

    def list(
        self,
        *,
        zone_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncV4PagePaginationArray[ZoneCertificateListResponse]:
        """
        Lists all client certificates configured for zone-level authenticated origin
        pulls.

        Args:
          zone_id: Identifier.

          limit: Alias for per_page. Defaults to 50 when neither per_page nor limit is provided.
              Takes precedence over per_page. Values above 1000 are capped at 1000.

          offset: Number of results to skip. Defaults to 0. Takes precedence over page, including
              when offset is 0.

          page: Page number, starting at 1. Defaults to 1. Ignored when offset is provided.

          per_page: Number of results per page. Defaults to 50 when neither per_page nor limit is
              provided. Ignored when limit is provided. Values above 1000 are capped at 1000.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._get_api_list(
            path_template("/zones/{zone_id}/origin_tls_client_auth", zone_id=zone_id),
            page=SyncV4PagePaginationArray[ZoneCertificateListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                        "page": page,
                        "per_page": per_page,
                    },
                    zone_certificate_list_params.ZoneCertificateListParams,
                ),
            ),
            model=ZoneCertificateListResponse,
        )

    def delete(
        self,
        certificate_id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateDeleteResponse]:
        """
        Removes a client certificate used for zone-level authenticated origin pulls.

        Args:
          zone_id: Identifier.

          certificate_id: Certificate identifier tag.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return self._delete(
            path_template(
                "/zones/{zone_id}/origin_tls_client_auth/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateDeleteResponse]], ResultWrapper[ZoneCertificateDeleteResponse]),
        )

    def get(
        self,
        certificate_id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateGetResponse]:
        """
        Retrieves details for a specific client certificate used in zone-level
        authenticated origin pulls.

        Args:
          zone_id: Identifier.

          certificate_id: Certificate identifier tag.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return self._get(
            path_template(
                "/zones/{zone_id}/origin_tls_client_auth/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateGetResponse]], ResultWrapper[ZoneCertificateGetResponse]),
        )


class AsyncZoneCertificatesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncZoneCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncZoneCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncZoneCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncZoneCertificatesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        zone_id: str,
        certificate: str,
        private_key: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateCreateResponse]:
        """
        Upload your own certificate you want Cloudflare to use for edge-to-origin
        communication to override the shared certificate. Please note that it is
        important to keep only one certificate active. Also, make sure to enable
        zone-level authenticated origin pulls by making a PUT call to settings endpoint
        to see the uploaded certificate in use.

        Args:
          zone_id: Identifier.

          certificate: The zone's leaf certificate.

          private_key: The zone's private key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._post(
            path_template("/zones/{zone_id}/origin_tls_client_auth", zone_id=zone_id),
            body=await async_maybe_transform(
                {
                    "certificate": certificate,
                    "private_key": private_key,
                },
                zone_certificate_create_params.ZoneCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateCreateResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateCreateResponse]], ResultWrapper[ZoneCertificateCreateResponse]),
        )

    def list(
        self,
        *,
        zone_id: str,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ZoneCertificateListResponse, AsyncV4PagePaginationArray[ZoneCertificateListResponse]]:
        """
        Lists all client certificates configured for zone-level authenticated origin
        pulls.

        Args:
          zone_id: Identifier.

          limit: Alias for per_page. Defaults to 50 when neither per_page nor limit is provided.
              Takes precedence over per_page. Values above 1000 are capped at 1000.

          offset: Number of results to skip. Defaults to 0. Takes precedence over page, including
              when offset is 0.

          page: Page number, starting at 1. Defaults to 1. Ignored when offset is provided.

          per_page: Number of results per page. Defaults to 50 when neither per_page nor limit is
              provided. Ignored when limit is provided. Values above 1000 are capped at 1000.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._get_api_list(
            path_template("/zones/{zone_id}/origin_tls_client_auth", zone_id=zone_id),
            page=AsyncV4PagePaginationArray[ZoneCertificateListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                        "page": page,
                        "per_page": per_page,
                    },
                    zone_certificate_list_params.ZoneCertificateListParams,
                ),
            ),
            model=ZoneCertificateListResponse,
        )

    async def delete(
        self,
        certificate_id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateDeleteResponse]:
        """
        Removes a client certificate used for zone-level authenticated origin pulls.

        Args:
          zone_id: Identifier.

          certificate_id: Certificate identifier tag.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return await self._delete(
            path_template(
                "/zones/{zone_id}/origin_tls_client_auth/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateDeleteResponse]], ResultWrapper[ZoneCertificateDeleteResponse]),
        )

    async def get(
        self,
        certificate_id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[ZoneCertificateGetResponse]:
        """
        Retrieves details for a specific client certificate used in zone-level
        authenticated origin pulls.

        Args:
          zone_id: Identifier.

          certificate_id: Certificate identifier tag.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return await self._get(
            path_template(
                "/zones/{zone_id}/origin_tls_client_auth/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[ZoneCertificateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[ZoneCertificateGetResponse]], ResultWrapper[ZoneCertificateGetResponse]),
        )


class ZoneCertificatesResourceWithRawResponse:
    def __init__(self, zone_certificates: ZoneCertificatesResource) -> None:
        self._zone_certificates = zone_certificates

        self.create = to_raw_response_wrapper(
            zone_certificates.create,
        )
        self.list = to_raw_response_wrapper(
            zone_certificates.list,
        )
        self.delete = to_raw_response_wrapper(
            zone_certificates.delete,
        )
        self.get = to_raw_response_wrapper(
            zone_certificates.get,
        )


class AsyncZoneCertificatesResourceWithRawResponse:
    def __init__(self, zone_certificates: AsyncZoneCertificatesResource) -> None:
        self._zone_certificates = zone_certificates

        self.create = async_to_raw_response_wrapper(
            zone_certificates.create,
        )
        self.list = async_to_raw_response_wrapper(
            zone_certificates.list,
        )
        self.delete = async_to_raw_response_wrapper(
            zone_certificates.delete,
        )
        self.get = async_to_raw_response_wrapper(
            zone_certificates.get,
        )


class ZoneCertificatesResourceWithStreamingResponse:
    def __init__(self, zone_certificates: ZoneCertificatesResource) -> None:
        self._zone_certificates = zone_certificates

        self.create = to_streamed_response_wrapper(
            zone_certificates.create,
        )
        self.list = to_streamed_response_wrapper(
            zone_certificates.list,
        )
        self.delete = to_streamed_response_wrapper(
            zone_certificates.delete,
        )
        self.get = to_streamed_response_wrapper(
            zone_certificates.get,
        )


class AsyncZoneCertificatesResourceWithStreamingResponse:
    def __init__(self, zone_certificates: AsyncZoneCertificatesResource) -> None:
        self._zone_certificates = zone_certificates

        self.create = async_to_streamed_response_wrapper(
            zone_certificates.create,
        )
        self.list = async_to_streamed_response_wrapper(
            zone_certificates.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            zone_certificates.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            zone_certificates.get,
        )
