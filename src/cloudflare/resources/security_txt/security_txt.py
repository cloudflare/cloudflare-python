# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Union, Optional, cast
from datetime import datetime

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ...types.security_txt import security_txt_update_params
from ...types.security_txt.security_txt_get_response import SecurityTXTGetResponse
from ...types.security_txt.security_txt_delete_response import SecurityTXTDeleteResponse
from ...types.security_txt.security_txt_update_response import SecurityTXTUpdateResponse

__all__ = ["SecurityTXTResource", "AsyncSecurityTXTResource"]


class SecurityTXTResource(SyncAPIResource):
    """
    Security.txt configuration for a zone, including vulnerability reporting
    contacts, disclosure policies, and other information published at
    `/.well-known/security.txt` when enabled.
    """

    @cached_property
    def with_raw_response(self) -> SecurityTXTResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return SecurityTXTResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SecurityTXTResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return SecurityTXTResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        zone_id: str,
        contact: SequenceNotStr[str],
        expires: Union[str, datetime],
        acknowledgments: SequenceNotStr[str] | Omit = omit,
        canonical: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        encryption: SequenceNotStr[str] | Omit = omit,
        hiring: SequenceNotStr[str] | Omit = omit,
        policy: SequenceNotStr[str] | Omit = omit,
        preferred_languages: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecurityTXTUpdateResponse:
        """
        Updates the security.txt file configuration for a zone, which provides security
        researchers with vulnerability reporting information.

        Args:
          zone_id: Identifier.

          contact: Methods that researchers should use for reporting vulnerabilities. Can be a URI
              for an email address, phone number, or URL.

          expires: RFC3339-formatted date and time string indicating the time that, after which,
              the contents of the security.txt file should be considered stale. It is
              recommended that this value is less than a year into the future.

          acknowledgments: Link(s) to a page where security researchers are recognised for their reports.

          canonical: Canonical URI where the security.txt file is located.

          enabled: Whether or not to serve the security.txt file in this zone. If false,
              security.txt requests will pass through to the origin server.

          encryption: URI(s) pointing to a location where an encryption key that researchers should
              use for encrypted communications can be retrieved. The key itself must not
              appear in this field.

          hiring: Link(s) to any security-related job positions.

          policy: Link(s) to where a vulnerability disclosure policy is located.

          preferred_languages: Comma-separated list of natural languages that are preferred when submitting
              security reports. Language codes should be as defined in RFC5646.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._put(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            body=maybe_transform(
                {
                    "contact": contact,
                    "expires": expires,
                    "acknowledgments": acknowledgments,
                    "canonical": canonical,
                    "enabled": enabled,
                    "encryption": encryption,
                    "hiring": hiring,
                    "policy": policy,
                    "preferred_languages": preferred_languages,
                },
                security_txt_update_params.SecurityTXTUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityTXTUpdateResponse,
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
    ) -> SecurityTXTDeleteResponse:
        """Removes the security.txt file configuration for a zone.

        The
        /.well-known/security.txt endpoint will no longer be served.

        Args:
          zone_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._delete(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityTXTDeleteResponse,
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
    ) -> Optional[SecurityTXTGetResponse]:
        """
        Retrieves the current security.txt file configuration for a zone, used for
        security vulnerability reporting.

        Args:
          zone_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._get(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[SecurityTXTGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[SecurityTXTGetResponse]], ResultWrapper[SecurityTXTGetResponse]),
        )


class AsyncSecurityTXTResource(AsyncAPIResource):
    """
    Security.txt configuration for a zone, including vulnerability reporting
    contacts, disclosure policies, and other information published at
    `/.well-known/security.txt` when enabled.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSecurityTXTResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSecurityTXTResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSecurityTXTResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncSecurityTXTResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        zone_id: str,
        contact: SequenceNotStr[str],
        expires: Union[str, datetime],
        acknowledgments: SequenceNotStr[str] | Omit = omit,
        canonical: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        encryption: SequenceNotStr[str] | Omit = omit,
        hiring: SequenceNotStr[str] | Omit = omit,
        policy: SequenceNotStr[str] | Omit = omit,
        preferred_languages: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SecurityTXTUpdateResponse:
        """
        Updates the security.txt file configuration for a zone, which provides security
        researchers with vulnerability reporting information.

        Args:
          zone_id: Identifier.

          contact: Methods that researchers should use for reporting vulnerabilities. Can be a URI
              for an email address, phone number, or URL.

          expires: RFC3339-formatted date and time string indicating the time that, after which,
              the contents of the security.txt file should be considered stale. It is
              recommended that this value is less than a year into the future.

          acknowledgments: Link(s) to a page where security researchers are recognised for their reports.

          canonical: Canonical URI where the security.txt file is located.

          enabled: Whether or not to serve the security.txt file in this zone. If false,
              security.txt requests will pass through to the origin server.

          encryption: URI(s) pointing to a location where an encryption key that researchers should
              use for encrypted communications can be retrieved. The key itself must not
              appear in this field.

          hiring: Link(s) to any security-related job positions.

          policy: Link(s) to where a vulnerability disclosure policy is located.

          preferred_languages: Comma-separated list of natural languages that are preferred when submitting
              security reports. Language codes should be as defined in RFC5646.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._put(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            body=await async_maybe_transform(
                {
                    "contact": contact,
                    "expires": expires,
                    "acknowledgments": acknowledgments,
                    "canonical": canonical,
                    "enabled": enabled,
                    "encryption": encryption,
                    "hiring": hiring,
                    "policy": policy,
                    "preferred_languages": preferred_languages,
                },
                security_txt_update_params.SecurityTXTUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityTXTUpdateResponse,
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
    ) -> SecurityTXTDeleteResponse:
        """Removes the security.txt file configuration for a zone.

        The
        /.well-known/security.txt endpoint will no longer be served.

        Args:
          zone_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._delete(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SecurityTXTDeleteResponse,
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
    ) -> Optional[SecurityTXTGetResponse]:
        """
        Retrieves the current security.txt file configuration for a zone, used for
        security vulnerability reporting.

        Args:
          zone_id: Identifier.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._get(
            path_template("/zones/{zone_id}/security-center/securitytxt", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[SecurityTXTGetResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[SecurityTXTGetResponse]], ResultWrapper[SecurityTXTGetResponse]),
        )


class SecurityTXTResourceWithRawResponse:
    def __init__(self, security_txt: SecurityTXTResource) -> None:
        self._security_txt = security_txt

        self.update = to_raw_response_wrapper(
            security_txt.update,
        )
        self.delete = to_raw_response_wrapper(
            security_txt.delete,
        )
        self.get = to_raw_response_wrapper(
            security_txt.get,
        )


class AsyncSecurityTXTResourceWithRawResponse:
    def __init__(self, security_txt: AsyncSecurityTXTResource) -> None:
        self._security_txt = security_txt

        self.update = async_to_raw_response_wrapper(
            security_txt.update,
        )
        self.delete = async_to_raw_response_wrapper(
            security_txt.delete,
        )
        self.get = async_to_raw_response_wrapper(
            security_txt.get,
        )


class SecurityTXTResourceWithStreamingResponse:
    def __init__(self, security_txt: SecurityTXTResource) -> None:
        self._security_txt = security_txt

        self.update = to_streamed_response_wrapper(
            security_txt.update,
        )
        self.delete = to_streamed_response_wrapper(
            security_txt.delete,
        )
        self.get = to_streamed_response_wrapper(
            security_txt.get,
        )


class AsyncSecurityTXTResourceWithStreamingResponse:
    def __init__(self, security_txt: AsyncSecurityTXTResource) -> None:
        self._security_txt = security_txt

        self.update = async_to_streamed_response_wrapper(
            security_txt.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            security_txt.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            security_txt.get,
        )
