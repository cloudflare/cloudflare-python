# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Optional, cast
from typing_extensions import Literal

import httpx

from ....._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from .automations import (
    AutomationsResource,
    AsyncAutomationsResource,
    AutomationsResourceWithRawResponse,
    AsyncAutomationsResourceWithRawResponse,
    AutomationsResourceWithStreamingResponse,
    AsyncAutomationsResourceWithStreamingResponse,
)
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._wrappers import ResultWrapper
from .....pagination import SyncSinglePage, AsyncSinglePage
from ....._base_client import AsyncPaginator, make_request_options
from .....types.workers.observability import (
    issue_add_params,
    issue_list_params,
    issue_group_params,
    issue_notify_params,
    issue_update_params,
    issue_summary_params,
    issue_occurrences_params,
)
from .....types.workers.observability.issue_add_response import IssueAddResponse
from .....types.workers.observability.issue_get_response import IssueGetResponse
from .....types.workers.observability.issue_list_response import IssueListResponse
from .....types.workers.observability.issue_group_response import IssueGroupResponse
from .....types.workers.observability.issue_notify_response import IssueNotifyResponse
from .....types.workers.observability.issue_remove_response import IssueRemoveResponse
from .....types.workers.observability.issue_update_response import IssueUpdateResponse
from .....types.workers.observability.issue_summary_response import IssueSummaryResponse
from .....types.workers.observability.issue_ungroup_response import IssueUngroupResponse
from .....types.workers.observability.issue_occurrences_response import IssueOccurrencesResponse

__all__ = ["IssuesResource", "AsyncIssuesResource"]


class IssuesResource(SyncAPIResource):
    @cached_property
    def automations(self) -> AutomationsResource:
        return AutomationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> IssuesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return IssuesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IssuesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return IssuesResourceWithStreamingResponse(self)

    def update(
        self,
        issue_id: str,
        *,
        account_id: str,
        status: Literal["active", "resolved", "ignored"] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueUpdateResponse:
        """
        Modify an issue status or group title.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return self._patch(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}",
                account_id=account_id,
                issue_id=issue_id,
            ),
            body=maybe_transform(
                {
                    "status": status,
                    "title": title,
                },
                issue_update_params.IssueUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueUpdateResponse], ResultWrapper[IssueUpdateResponse]),
        )

    def list(
        self,
        *,
        account_id: str,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal[
            "id",
            "service",
            "title",
            "type",
            "status",
            "statusUpdated",
            "count",
            "firstObserved",
            "lastObserved",
            "created",
            "updated",
        ]
        | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        service: str | Omit = omit,
        status: Literal["active", "resolved", "ignored"] | Omit = omit,
        type: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncSinglePage[IssueListResponse]:
        """
        List detected issues.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/workers/observability/issues", account_id=account_id),
            page=SyncSinglePage[IssueListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "order": order,
                        "order_by": order_by,
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                        "service": service,
                        "status": status,
                        "type": type,
                    },
                    issue_list_params.IssueListParams,
                ),
            ),
            model=IssueListResponse,
        )

    def add(
        self,
        group_id: str,
        *,
        account_id: str,
        issue_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueAddResponse:
        """
        Add one or more ungrouped issues to an existing issue group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}/members",
                account_id=account_id,
                group_id=group_id,
            ),
            body=maybe_transform({"issue_ids": issue_ids}, issue_add_params.IssueAddParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueAddResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueAddResponse], ResultWrapper[IssueAddResponse]),
        )

    def get(
        self,
        issue_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueGetResponse:
        """
        Retrieve an issue.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}",
                account_id=account_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueGetResponse], ResultWrapper[IssueGetResponse]),
        )

    def group(
        self,
        *,
        account_id: str,
        issue_ids: SequenceNotStr[str],
        title: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueGroupResponse:
        """
        Group two or more issues under a new customer-defined identity.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/workers/observability/issues/groups", account_id=account_id),
            body=maybe_transform(
                {
                    "issue_ids": issue_ids,
                    "title": title,
                },
                issue_group_params.IssueGroupParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueGroupResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueGroupResponse], ResultWrapper[IssueGroupResponse]),
        )

    def notify(
        self,
        issue_id: str,
        *,
        account_id: str,
        policy_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueNotifyResponse:
        """
        Send the issue to one ANS policy, or every matching Real-Time Issue policy when
        no policy ID is provided.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}/notification-runs",
                account_id=account_id,
                issue_id=issue_id,
            ),
            body=maybe_transform({"policy_id": policy_id}, issue_notify_params.IssueNotifyParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueNotifyResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueNotifyResponse], ResultWrapper[IssueNotifyResponse]),
        )

    def occurrences(
        self,
        issue_id: str,
        *,
        account_id: str,
        cursor: str | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueOccurrencesResponse:
        """
        List the retained error occurrences grouped into an issue, newest first.

        Args:
          issue_id: Issue ID returned by the issues API.

          cursor: Opaque cursor returned in result_info.cursors.after.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}/occurrences",
                account_id=account_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "per_page": per_page,
                    },
                    issue_occurrences_params.IssueOccurrencesParams,
                ),
                post_parser=ResultWrapper[IssueOccurrencesResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueOccurrencesResponse], ResultWrapper[IssueOccurrencesResponse]),
        )

    def remove(
        self,
        issue_id: str,
        *,
        account_id: str,
        group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[IssueRemoveResponse]:
        """
        Remove an issue from a group, dissolving the group when fewer than two members
        remain.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}/members/{issue_id}",
                account_id=account_id,
                group_id=group_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[IssueRemoveResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[IssueRemoveResponse]], ResultWrapper[IssueRemoveResponse]),
        )

    def summary(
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
    ) -> IssueSummaryResponse:
        """
        Retrieve aggregate issue counts for the account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get(
            path_template("/accounts/{account_id}/workers/observability/issues/summary", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"service": service}, issue_summary_params.IssueSummaryParams),
                post_parser=ResultWrapper[IssueSummaryResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueSummaryResponse], ResultWrapper[IssueSummaryResponse]),
        )

    def ungroup(
        self,
        group_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueUngroupResponse:
        """
        Dissolve an issue group and restore its members as standalone issues.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        return self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}",
                account_id=account_id,
                group_id=group_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueUngroupResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueUngroupResponse], ResultWrapper[IssueUngroupResponse]),
        )


class AsyncIssuesResource(AsyncAPIResource):
    @cached_property
    def automations(self) -> AsyncAutomationsResource:
        return AsyncAutomationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncIssuesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIssuesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIssuesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncIssuesResourceWithStreamingResponse(self)

    async def update(
        self,
        issue_id: str,
        *,
        account_id: str,
        status: Literal["active", "resolved", "ignored"] | Omit = omit,
        title: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueUpdateResponse:
        """
        Modify an issue status or group title.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return await self._patch(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}",
                account_id=account_id,
                issue_id=issue_id,
            ),
            body=await async_maybe_transform(
                {
                    "status": status,
                    "title": title,
                },
                issue_update_params.IssueUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueUpdateResponse], ResultWrapper[IssueUpdateResponse]),
        )

    def list(
        self,
        *,
        account_id: str,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal[
            "id",
            "service",
            "title",
            "type",
            "status",
            "statusUpdated",
            "count",
            "firstObserved",
            "lastObserved",
            "created",
            "updated",
        ]
        | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        service: str | Omit = omit,
        status: Literal["active", "resolved", "ignored"] | Omit = omit,
        type: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IssueListResponse, AsyncSinglePage[IssueListResponse]]:
        """
        List detected issues.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/workers/observability/issues", account_id=account_id),
            page=AsyncSinglePage[IssueListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "order": order,
                        "order_by": order_by,
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                        "service": service,
                        "status": status,
                        "type": type,
                    },
                    issue_list_params.IssueListParams,
                ),
            ),
            model=IssueListResponse,
        )

    async def add(
        self,
        group_id: str,
        *,
        account_id: str,
        issue_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueAddResponse:
        """
        Add one or more ungrouped issues to an existing issue group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}/members",
                account_id=account_id,
                group_id=group_id,
            ),
            body=await async_maybe_transform({"issue_ids": issue_ids}, issue_add_params.IssueAddParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueAddResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueAddResponse], ResultWrapper[IssueAddResponse]),
        )

    async def get(
        self,
        issue_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueGetResponse:
        """
        Retrieve an issue.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}",
                account_id=account_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueGetResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueGetResponse], ResultWrapper[IssueGetResponse]),
        )

    async def group(
        self,
        *,
        account_id: str,
        issue_ids: SequenceNotStr[str],
        title: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueGroupResponse:
        """
        Group two or more issues under a new customer-defined identity.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/workers/observability/issues/groups", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "issue_ids": issue_ids,
                    "title": title,
                },
                issue_group_params.IssueGroupParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueGroupResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueGroupResponse], ResultWrapper[IssueGroupResponse]),
        )

    async def notify(
        self,
        issue_id: str,
        *,
        account_id: str,
        policy_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueNotifyResponse:
        """
        Send the issue to one ANS policy, or every matching Real-Time Issue policy when
        no policy ID is provided.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}/notification-runs",
                account_id=account_id,
                issue_id=issue_id,
            ),
            body=await async_maybe_transform({"policy_id": policy_id}, issue_notify_params.IssueNotifyParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueNotifyResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueNotifyResponse], ResultWrapper[IssueNotifyResponse]),
        )

    async def occurrences(
        self,
        issue_id: str,
        *,
        account_id: str,
        cursor: str | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueOccurrencesResponse:
        """
        List the retained error occurrences grouped into an issue, newest first.

        Args:
          issue_id: Issue ID returned by the issues API.

          cursor: Opaque cursor returned in result_info.cursors.after.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/{issue_id}/occurrences",
                account_id=account_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "per_page": per_page,
                    },
                    issue_occurrences_params.IssueOccurrencesParams,
                ),
                post_parser=ResultWrapper[IssueOccurrencesResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueOccurrencesResponse], ResultWrapper[IssueOccurrencesResponse]),
        )

    async def remove(
        self,
        issue_id: str,
        *,
        account_id: str,
        group_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[IssueRemoveResponse]:
        """
        Remove an issue from a group, dissolving the group when fewer than two members
        remain.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        if not issue_id:
            raise ValueError(f"Expected a non-empty value for `issue_id` but received {issue_id!r}")
        return await self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}/members/{issue_id}",
                account_id=account_id,
                group_id=group_id,
                issue_id=issue_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[IssueRemoveResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[IssueRemoveResponse]], ResultWrapper[IssueRemoveResponse]),
        )

    async def summary(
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
    ) -> IssueSummaryResponse:
        """
        Retrieve aggregate issue counts for the account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._get(
            path_template("/accounts/{account_id}/workers/observability/issues/summary", account_id=account_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"service": service}, issue_summary_params.IssueSummaryParams),
                post_parser=ResultWrapper[IssueSummaryResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueSummaryResponse], ResultWrapper[IssueSummaryResponse]),
        )

    async def ungroup(
        self,
        group_id: str,
        *,
        account_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IssueUngroupResponse:
        """
        Dissolve an issue group and restore its members as standalone issues.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not group_id:
            raise ValueError(f"Expected a non-empty value for `group_id` but received {group_id!r}")
        return await self._delete(
            path_template(
                "/accounts/{account_id}/workers/observability/issues/groups/{group_id}",
                account_id=account_id,
                group_id=group_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[IssueUngroupResponse]._unwrapper,
            ),
            cast_to=cast(Type[IssueUngroupResponse], ResultWrapper[IssueUngroupResponse]),
        )


class IssuesResourceWithRawResponse:
    def __init__(self, issues: IssuesResource) -> None:
        self._issues = issues

        self.update = to_raw_response_wrapper(
            issues.update,
        )
        self.list = to_raw_response_wrapper(
            issues.list,
        )
        self.add = to_raw_response_wrapper(
            issues.add,
        )
        self.get = to_raw_response_wrapper(
            issues.get,
        )
        self.group = to_raw_response_wrapper(
            issues.group,
        )
        self.notify = to_raw_response_wrapper(
            issues.notify,
        )
        self.occurrences = to_raw_response_wrapper(
            issues.occurrences,
        )
        self.remove = to_raw_response_wrapper(
            issues.remove,
        )
        self.summary = to_raw_response_wrapper(
            issues.summary,
        )
        self.ungroup = to_raw_response_wrapper(
            issues.ungroup,
        )

    @cached_property
    def automations(self) -> AutomationsResourceWithRawResponse:
        return AutomationsResourceWithRawResponse(self._issues.automations)


class AsyncIssuesResourceWithRawResponse:
    def __init__(self, issues: AsyncIssuesResource) -> None:
        self._issues = issues

        self.update = async_to_raw_response_wrapper(
            issues.update,
        )
        self.list = async_to_raw_response_wrapper(
            issues.list,
        )
        self.add = async_to_raw_response_wrapper(
            issues.add,
        )
        self.get = async_to_raw_response_wrapper(
            issues.get,
        )
        self.group = async_to_raw_response_wrapper(
            issues.group,
        )
        self.notify = async_to_raw_response_wrapper(
            issues.notify,
        )
        self.occurrences = async_to_raw_response_wrapper(
            issues.occurrences,
        )
        self.remove = async_to_raw_response_wrapper(
            issues.remove,
        )
        self.summary = async_to_raw_response_wrapper(
            issues.summary,
        )
        self.ungroup = async_to_raw_response_wrapper(
            issues.ungroup,
        )

    @cached_property
    def automations(self) -> AsyncAutomationsResourceWithRawResponse:
        return AsyncAutomationsResourceWithRawResponse(self._issues.automations)


class IssuesResourceWithStreamingResponse:
    def __init__(self, issues: IssuesResource) -> None:
        self._issues = issues

        self.update = to_streamed_response_wrapper(
            issues.update,
        )
        self.list = to_streamed_response_wrapper(
            issues.list,
        )
        self.add = to_streamed_response_wrapper(
            issues.add,
        )
        self.get = to_streamed_response_wrapper(
            issues.get,
        )
        self.group = to_streamed_response_wrapper(
            issues.group,
        )
        self.notify = to_streamed_response_wrapper(
            issues.notify,
        )
        self.occurrences = to_streamed_response_wrapper(
            issues.occurrences,
        )
        self.remove = to_streamed_response_wrapper(
            issues.remove,
        )
        self.summary = to_streamed_response_wrapper(
            issues.summary,
        )
        self.ungroup = to_streamed_response_wrapper(
            issues.ungroup,
        )

    @cached_property
    def automations(self) -> AutomationsResourceWithStreamingResponse:
        return AutomationsResourceWithStreamingResponse(self._issues.automations)


class AsyncIssuesResourceWithStreamingResponse:
    def __init__(self, issues: AsyncIssuesResource) -> None:
        self._issues = issues

        self.update = async_to_streamed_response_wrapper(
            issues.update,
        )
        self.list = async_to_streamed_response_wrapper(
            issues.list,
        )
        self.add = async_to_streamed_response_wrapper(
            issues.add,
        )
        self.get = async_to_streamed_response_wrapper(
            issues.get,
        )
        self.group = async_to_streamed_response_wrapper(
            issues.group,
        )
        self.notify = async_to_streamed_response_wrapper(
            issues.notify,
        )
        self.occurrences = async_to_streamed_response_wrapper(
            issues.occurrences,
        )
        self.remove = async_to_streamed_response_wrapper(
            issues.remove,
        )
        self.summary = async_to_streamed_response_wrapper(
            issues.summary,
        )
        self.ungroup = async_to_streamed_response_wrapper(
            issues.ungroup,
        )

    @cached_property
    def automations(self) -> AsyncAutomationsResourceWithStreamingResponse:
        return AsyncAutomationsResourceWithStreamingResponse(self._issues.automations)
