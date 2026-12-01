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
from ...types.origin_tls_client_auth import hostname_certificate_list_params, hostname_certificate_create_params
from ...types.origin_tls_client_auth.hostname_certificate_get_response import HostnameCertificateGetResponse
from ...types.origin_tls_client_auth.hostname_certificate_list_response import HostnameCertificateListResponse
from ...types.origin_tls_client_auth.hostname_certificate_create_response import HostnameCertificateCreateResponse
from ...types.origin_tls_client_auth.hostname_certificate_delete_response import HostnameCertificateDeleteResponse

__all__ = ["HostnameCertificatesResource", "AsyncHostnameCertificatesResource"]


class HostnameCertificatesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> HostnameCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return HostnameCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> HostnameCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return HostnameCertificatesResourceWithStreamingResponse(self)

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
    ) -> Optional[HostnameCertificateCreateResponse]:
        """Upload a certificate to be used for client authentication on a hostname.

        10
        hostname certificates per zone are allowed.

        Args:
          zone_id: Identifier.

          certificate: The hostname certificate.

          private_key: The hostname certificate's private key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._post(
            path_template("/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates", zone_id=zone_id),
            body=maybe_transform(
                {
                    "certificate": certificate,
                    "private_key": private_key,
                },
                hostname_certificate_create_params.HostnameCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateCreateResponse]]._unwrapper,
            ),
            cast_to=cast(
                Type[Optional[HostnameCertificateCreateResponse]], ResultWrapper[HostnameCertificateCreateResponse]
            ),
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
    ) -> SyncV4PagePaginationArray[HostnameCertificateListResponse]:
        """
        Lists all client certificates configured for per-hostname authenticated origin
        pulls on the zone.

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
            path_template("/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates", zone_id=zone_id),
            page=SyncV4PagePaginationArray[HostnameCertificateListResponse],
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
                    hostname_certificate_list_params.HostnameCertificateListParams,
                ),
            ),
            model=HostnameCertificateListResponse,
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
    ) -> Optional[HostnameCertificateDeleteResponse]:
        """
        Removes a client certificate used for authenticated origin pulls on a specific
        hostname. Note: Before deleting the certificate, you must first invalidate the
        hostname for client authentication by sending a PUT request with `enabled` set
        to null. After invalidating the association, the certificate can be safely
        deleted.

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
                "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(
                Type[Optional[HostnameCertificateDeleteResponse]], ResultWrapper[HostnameCertificateDeleteResponse]
            ),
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
    ) -> Optional[HostnameCertificateGetResponse]:
        """
        Get the certificate by ID to be used for client authentication on a hostname.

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
                "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[HostnameCertificateGetResponse]], ResultWrapper[HostnameCertificateGetResponse]),
        )


class AsyncHostnameCertificatesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncHostnameCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncHostnameCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncHostnameCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncHostnameCertificatesResourceWithStreamingResponse(self)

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
    ) -> Optional[HostnameCertificateCreateResponse]:
        """Upload a certificate to be used for client authentication on a hostname.

        10
        hostname certificates per zone are allowed.

        Args:
          zone_id: Identifier.

          certificate: The hostname certificate.

          private_key: The hostname certificate's private key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._post(
            path_template("/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates", zone_id=zone_id),
            body=await async_maybe_transform(
                {
                    "certificate": certificate,
                    "private_key": private_key,
                },
                hostname_certificate_create_params.HostnameCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateCreateResponse]]._unwrapper,
            ),
            cast_to=cast(
                Type[Optional[HostnameCertificateCreateResponse]], ResultWrapper[HostnameCertificateCreateResponse]
            ),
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
    ) -> AsyncPaginator[HostnameCertificateListResponse, AsyncV4PagePaginationArray[HostnameCertificateListResponse]]:
        """
        Lists all client certificates configured for per-hostname authenticated origin
        pulls on the zone.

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
            path_template("/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates", zone_id=zone_id),
            page=AsyncV4PagePaginationArray[HostnameCertificateListResponse],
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
                    hostname_certificate_list_params.HostnameCertificateListParams,
                ),
            ),
            model=HostnameCertificateListResponse,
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
    ) -> Optional[HostnameCertificateDeleteResponse]:
        """
        Removes a client certificate used for authenticated origin pulls on a specific
        hostname. Note: Before deleting the certificate, you must first invalidate the
        hostname for client authentication by sending a PUT request with `enabled` set
        to null. After invalidating the association, the certificate can be safely
        deleted.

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
                "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateDeleteResponse]]._unwrapper,
            ),
            cast_to=cast(
                Type[Optional[HostnameCertificateDeleteResponse]], ResultWrapper[HostnameCertificateDeleteResponse]
            ),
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
    ) -> Optional[HostnameCertificateGetResponse]:
        """
        Get the certificate by ID to be used for client authentication on a hostname.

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
                "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{certificate_id}",
                zone_id=zone_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[HostnameCertificateGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[HostnameCertificateGetResponse]], ResultWrapper[HostnameCertificateGetResponse]),
        )


class HostnameCertificatesResourceWithRawResponse:
    def __init__(self, hostname_certificates: HostnameCertificatesResource) -> None:
        self._hostname_certificates = hostname_certificates

        self.create = to_raw_response_wrapper(
            hostname_certificates.create,
        )
        self.list = to_raw_response_wrapper(
            hostname_certificates.list,
        )
        self.delete = to_raw_response_wrapper(
            hostname_certificates.delete,
        )
        self.get = to_raw_response_wrapper(
            hostname_certificates.get,
        )


class AsyncHostnameCertificatesResourceWithRawResponse:
    def __init__(self, hostname_certificates: AsyncHostnameCertificatesResource) -> None:
        self._hostname_certificates = hostname_certificates

        self.create = async_to_raw_response_wrapper(
            hostname_certificates.create,
        )
        self.list = async_to_raw_response_wrapper(
            hostname_certificates.list,
        )
        self.delete = async_to_raw_response_wrapper(
            hostname_certificates.delete,
        )
        self.get = async_to_raw_response_wrapper(
            hostname_certificates.get,
        )


class HostnameCertificatesResourceWithStreamingResponse:
    def __init__(self, hostname_certificates: HostnameCertificatesResource) -> None:
        self._hostname_certificates = hostname_certificates

        self.create = to_streamed_response_wrapper(
            hostname_certificates.create,
        )
        self.list = to_streamed_response_wrapper(
            hostname_certificates.list,
        )
        self.delete = to_streamed_response_wrapper(
            hostname_certificates.delete,
        )
        self.get = to_streamed_response_wrapper(
            hostname_certificates.get,
        )


class AsyncHostnameCertificatesResourceWithStreamingResponse:
    def __init__(self, hostname_certificates: AsyncHostnameCertificatesResource) -> None:
        self._hostname_certificates = hostname_certificates

        self.create = async_to_streamed_response_wrapper(
            hostname_certificates.create,
        )
        self.list = async_to_streamed_response_wrapper(
            hostname_certificates.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            hostname_certificates.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            hostname_certificates.get,
        )
