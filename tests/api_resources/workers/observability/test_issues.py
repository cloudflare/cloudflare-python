# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.pagination import SyncSinglePage, AsyncSinglePage
from cloudflare.types.workers.observability import (
    IssueAddResponse,
    IssueGetResponse,
    IssueListResponse,
    IssueGroupResponse,
    IssueNotifyResponse,
    IssueRemoveResponse,
    IssueUpdateResponse,
    IssueSummaryResponse,
    IssueUngroupResponse,
    IssueOccurrencesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIssues:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.update(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.update(
            issue_id="x",
            account_id="account_id",
            status="active",
            title="x",
        )
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.update(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.update(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueUpdateResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.update(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            client.workers.observability.issues.with_raw_response.update(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_list(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.list(
            account_id="account_id",
        )
        assert_matches_type(SyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.list(
            account_id="account_id",
            order="asc",
            order_by="id",
            page=1,
            per_page=1,
            search="search",
            service="service",
            status="active",
            type="x",
        )
        assert_matches_type(SyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(SyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(SyncSinglePage[IssueListResponse], issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.list(
                account_id="",
            )

    @parametrize
    def test_method_add(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        )
        assert_matches_type(IssueAddResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_add(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueAddResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_add(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueAddResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_add(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.add(
                group_id="x",
                account_id="",
                issue_ids=["x"],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            client.workers.observability.issues.with_raw_response.add(
                group_id="",
                account_id="account_id",
                issue_ids=["x"],
            )

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.get(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueGetResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.get(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueGetResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.get(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueGetResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.get(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            client.workers.observability.issues.with_raw_response.get(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_group(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        )
        assert_matches_type(IssueGroupResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_group(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueGroupResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_group(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueGroupResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_group(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.group(
                account_id="",
                issue_ids=["x", "x"],
                title="x",
            )

    @parametrize
    def test_method_notify(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.notify(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    def test_method_notify_with_all_params(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.notify(
            issue_id="x",
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_notify(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.notify(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_notify(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.notify(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueNotifyResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_notify(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.notify(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            client.workers.observability.issues.with_raw_response.notify(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_occurrences(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.occurrences(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    def test_method_occurrences_with_all_params(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.occurrences(
            issue_id="x",
            account_id="account_id",
            cursor="x",
            per_page=1,
        )
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_occurrences(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.occurrences(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_occurrences(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.occurrences(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_occurrences(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.occurrences(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            client.workers.observability.issues.with_raw_response.occurrences(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_remove(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        )
        assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

    @parametrize
    def test_raw_response_remove(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

    @parametrize
    def test_streaming_response_remove(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.remove(
                issue_id="x",
                account_id="",
                group_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            client.workers.observability.issues.with_raw_response.remove(
                issue_id="x",
                account_id="account_id",
                group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            client.workers.observability.issues.with_raw_response.remove(
                issue_id="",
                account_id="account_id",
                group_id="x",
            )

    @parametrize
    def test_method_summary(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.summary(
            account_id="account_id",
        )
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    def test_method_summary_with_all_params(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.summary(
            account_id="account_id",
            service="service",
        )
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_summary(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.summary(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_summary(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.summary(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueSummaryResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_summary(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.summary(
                account_id="",
            )

    @parametrize
    def test_method_ungroup(self, client: Cloudflare) -> None:
        issue = client.workers.observability.issues.ungroup(
            group_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueUngroupResponse, issue, path=["response"])

    @parametrize
    def test_raw_response_ungroup(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.with_raw_response.ungroup(
            group_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = response.parse()
        assert_matches_type(IssueUngroupResponse, issue, path=["response"])

    @parametrize
    def test_streaming_response_ungroup(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.with_streaming_response.ungroup(
            group_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = response.parse()
            assert_matches_type(IssueUngroupResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_ungroup(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.with_raw_response.ungroup(
                group_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            client.workers.observability.issues.with_raw_response.ungroup(
                group_id="",
                account_id="account_id",
            )


class TestAsyncIssues:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.update(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.update(
            issue_id="x",
            account_id="account_id",
            status="active",
            title="x",
        )
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.update(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueUpdateResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.update(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueUpdateResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.update(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.update(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.list(
            account_id="account_id",
        )
        assert_matches_type(AsyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.list(
            account_id="account_id",
            order="asc",
            order_by="id",
            page=1,
            per_page=1,
            search="search",
            service="service",
            status="active",
            type="x",
        )
        assert_matches_type(AsyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(AsyncSinglePage[IssueListResponse], issue, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(AsyncSinglePage[IssueListResponse], issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.list(
                account_id="",
            )

    @parametrize
    async def test_method_add(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        )
        assert_matches_type(IssueAddResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_add(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueAddResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_add(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.add(
            group_id="x",
            account_id="account_id",
            issue_ids=["x"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueAddResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_add(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.add(
                group_id="x",
                account_id="",
                issue_ids=["x"],
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.add(
                group_id="",
                account_id="account_id",
                issue_ids=["x"],
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.get(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueGetResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.get(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueGetResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.get(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueGetResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.get(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.get(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_group(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        )
        assert_matches_type(IssueGroupResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_group(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueGroupResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_group(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.group(
            account_id="account_id",
            issue_ids=["x", "x"],
            title="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueGroupResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_group(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.group(
                account_id="",
                issue_ids=["x", "x"],
                title="x",
            )

    @parametrize
    async def test_method_notify(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.notify(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    async def test_method_notify_with_all_params(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.notify(
            issue_id="x",
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_notify(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.notify(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueNotifyResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_notify(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.notify(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueNotifyResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_notify(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.notify(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.notify(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_occurrences(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.occurrences(
            issue_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    async def test_method_occurrences_with_all_params(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.occurrences(
            issue_id="x",
            account_id="account_id",
            cursor="x",
            per_page=1,
        )
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_occurrences(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.occurrences(
            issue_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_occurrences(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.occurrences(
            issue_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueOccurrencesResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_occurrences(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.occurrences(
                issue_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.occurrences(
                issue_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_remove(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        )
        assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.remove(
            issue_id="x",
            account_id="account_id",
            group_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(Optional[IssueRemoveResponse], issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.remove(
                issue_id="x",
                account_id="",
                group_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.remove(
                issue_id="x",
                account_id="account_id",
                group_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `issue_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.remove(
                issue_id="",
                account_id="account_id",
                group_id="x",
            )

    @parametrize
    async def test_method_summary(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.summary(
            account_id="account_id",
        )
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    async def test_method_summary_with_all_params(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.summary(
            account_id="account_id",
            service="service",
        )
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_summary(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.summary(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueSummaryResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_summary(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.summary(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueSummaryResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_summary(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.summary(
                account_id="",
            )

    @parametrize
    async def test_method_ungroup(self, async_client: AsyncCloudflare) -> None:
        issue = await async_client.workers.observability.issues.ungroup(
            group_id="x",
            account_id="account_id",
        )
        assert_matches_type(IssueUngroupResponse, issue, path=["response"])

    @parametrize
    async def test_raw_response_ungroup(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.with_raw_response.ungroup(
            group_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        issue = await response.parse()
        assert_matches_type(IssueUngroupResponse, issue, path=["response"])

    @parametrize
    async def test_streaming_response_ungroup(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.with_streaming_response.ungroup(
            group_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            issue = await response.parse()
            assert_matches_type(IssueUngroupResponse, issue, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_ungroup(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.ungroup(
                group_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `group_id` but received ''"):
            await async_client.workers.observability.issues.with_raw_response.ungroup(
                group_id="",
                account_id="account_id",
            )
