# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ....._types import Body, Query, Headers, NotGiven, SequenceNotStr, not_given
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
from .....types.cloudforce_one.threat_signals.feeds import skill_update_params
from .....types.cloudforce_one.threat_signals.feeds.skill_get_response import SkillGetResponse
from .....types.cloudforce_one.threat_signals.feeds.skill_update_response import SkillUpdateResponse

__all__ = ["SkillsResource", "AsyncSkillsResource"]


class SkillsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SkillsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return SkillsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SkillsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return SkillsResourceWithStreamingResponse(self)

    def update(
        self,
        feed_id: str,
        *,
        account_id: str,
        skill_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillUpdateResponse:
        """Replaces the ordered custom skills assigned to a Threat Signals feed.

        Requires a
        paid Threat Signals subscription. Adding an active Custom Skill that would put
        the feed above its per-feed limit
        (`cfone.threat.threat_signals_active_skills_per_feed`) returns 403 with
        `errors[0].reason` `threat_signals_feed_skill_limit`, and
        `errors[0].feed_custom_skill_limit` and `errors[0].feed_custom_skill_count` give
        the limit and current count. Removing or reordering skills is always allowed.

        Args:
          feed_id: UUID of the Threat Signals feed

          skill_ids: Ordered array of Custom Skill UUIDs (max 20). Replaces the feed's custom skill
              assignments. Free accounts cannot assign custom skills. Managed default skills
              are unaffected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not feed_id:
            raise ValueError(f"Expected a non-empty value for `feed_id` but received {feed_id!r}")
        return self._put(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/threat-signals/feeds/{feed_id}/skills",
                account_id=account_id,
                feed_id=feed_id,
            ),
            body=maybe_transform({"skill_ids": skill_ids}, skill_update_params.SkillUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[SkillUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[SkillUpdateResponse], ResultWrapper[SkillUpdateResponse]),
        )

    def get(
        self,
        feed_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillGetResponse:
        """
        Retrieves active non-IOC-context Managed Default Skills followed by active
        Custom Skills assigned to the feed, with each entry's source. Free Threat
        Signals accounts receive only those Managed Default Skills.

        Args:
          feed_id: UUID of the Threat Signals feed

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not feed_id:
            raise ValueError(f"Expected a non-empty value for `feed_id` but received {feed_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/threat-signals/feeds/{feed_id}/skills",
                account_id=account_id,
                feed_id=feed_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[SkillGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[SkillGetResponse], ResultWrapper[SkillGetResponse]),
        )


class AsyncSkillsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSkillsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSkillsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSkillsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncSkillsResourceWithStreamingResponse(self)

    async def update(
        self,
        feed_id: str,
        *,
        account_id: str,
        skill_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillUpdateResponse:
        """Replaces the ordered custom skills assigned to a Threat Signals feed.

        Requires a
        paid Threat Signals subscription. Adding an active Custom Skill that would put
        the feed above its per-feed limit
        (`cfone.threat.threat_signals_active_skills_per_feed`) returns 403 with
        `errors[0].reason` `threat_signals_feed_skill_limit`, and
        `errors[0].feed_custom_skill_limit` and `errors[0].feed_custom_skill_count` give
        the limit and current count. Removing or reordering skills is always allowed.

        Args:
          feed_id: UUID of the Threat Signals feed

          skill_ids: Ordered array of Custom Skill UUIDs (max 20). Replaces the feed's custom skill
              assignments. Free accounts cannot assign custom skills. Managed default skills
              are unaffected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not feed_id:
            raise ValueError(f"Expected a non-empty value for `feed_id` but received {feed_id!r}")
        return await self._put(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/threat-signals/feeds/{feed_id}/skills",
                account_id=account_id,
                feed_id=feed_id,
            ),
            body=await async_maybe_transform({"skill_ids": skill_ids}, skill_update_params.SkillUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[SkillUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[SkillUpdateResponse], ResultWrapper[SkillUpdateResponse]),
        )

    async def get(
        self,
        feed_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SkillGetResponse:
        """
        Retrieves active non-IOC-context Managed Default Skills followed by active
        Custom Skills assigned to the feed, with each entry's source. Free Threat
        Signals accounts receive only those Managed Default Skills.

        Args:
          feed_id: UUID of the Threat Signals feed

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not feed_id:
            raise ValueError(f"Expected a non-empty value for `feed_id` but received {feed_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/cloudforce-one/v2/threat-signals/feeds/{feed_id}/skills",
                account_id=account_id,
                feed_id=feed_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[SkillGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[SkillGetResponse], ResultWrapper[SkillGetResponse]),
        )


class SkillsResourceWithRawResponse:
    def __init__(self, skills: SkillsResource) -> None:
        self._skills = skills

        self.update = to_raw_response_wrapper(
            skills.update,
        )
        self.get = to_raw_response_wrapper(
            skills.get,
        )


class AsyncSkillsResourceWithRawResponse:
    def __init__(self, skills: AsyncSkillsResource) -> None:
        self._skills = skills

        self.update = async_to_raw_response_wrapper(
            skills.update,
        )
        self.get = async_to_raw_response_wrapper(
            skills.get,
        )


class SkillsResourceWithStreamingResponse:
    def __init__(self, skills: SkillsResource) -> None:
        self._skills = skills

        self.update = to_streamed_response_wrapper(
            skills.update,
        )
        self.get = to_streamed_response_wrapper(
            skills.get,
        )


class AsyncSkillsResourceWithStreamingResponse:
    def __init__(self, skills: AsyncSkillsResource) -> None:
        self._skills = skills

        self.update = async_to_streamed_response_wrapper(
            skills.update,
        )
        self.get = async_to_streamed_response_wrapper(
            skills.get,
        )
