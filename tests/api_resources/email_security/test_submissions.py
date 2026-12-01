# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare._utils import parse_datetime
from cloudflare.pagination import SyncV4PagePaginationArray, AsyncV4PagePaginationArray
from cloudflare.types.email_security import (
    SubmissionListResponse,
    SubmissionCreateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSubmissions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: Cloudflare) -> None:
        submission = client.email_security.submissions.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        )
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: Cloudflare) -> None:
        response = client.email_security.submissions.with_raw_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = response.parse()
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: Cloudflare) -> None:
        with client.email_security.submissions.with_streaming_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = response.parse()
            assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_overload_1(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.email_security.submissions.with_raw_response.create(
                account_id="",
                messages=[
                    {
                        "alert_id": "alert_id",
                        "expected_disposition": "MALICIOUS",
                    }
                ],
                type="reclassification",
            )

    @parametrize
    def test_method_create_overload_2(self, client: Cloudflare) -> None:
        submission = client.email_security.submissions.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        )
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: Cloudflare) -> None:
        response = client.email_security.submissions.with_raw_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = response.parse()
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: Cloudflare) -> None:
        with client.email_security.submissions.with_streaming_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = response.parse()
            assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_overload_2(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.email_security.submissions.with_raw_response.create(
                account_id="",
                messages=[
                    {
                        "expected_disposition": "MALICIOUS",
                        "message_id": "message_id",
                        "postfix_id": "4Njp3P0STMz2c02Q",
                        "recipient_emails": ["string"],
                    }
                ],
                type="missed_detection",
            )

    @parametrize
    def test_method_list(self, client: Cloudflare) -> None:
        submission = client.email_security.submissions.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(SyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Cloudflare) -> None:
        submission = client.email_security.submissions.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            direction="asc",
            end=parse_datetime("2019-12-27T18:11:19.117Z"),
            escalated_from_user=True,
            order="submission_id",
            original_disposition="MALICIOUS",
            outcome_disposition="MALICIOUS",
            page=1,
            per_page=20,
            query="query",
            requested_disposition="MALICIOUS",
            start=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="status",
            submission_id="submission_id",
            type="TEAM",
        )
        assert_matches_type(SyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Cloudflare) -> None:
        response = client.email_security.submissions.with_raw_response.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = response.parse()
        assert_matches_type(SyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Cloudflare) -> None:
        with client.email_security.submissions.with_streaming_response.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = response.parse()
            assert_matches_type(SyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.email_security.submissions.with_raw_response.list(
                account_id="",
            )


class TestAsyncSubmissions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        submission = await async_client.email_security.submissions.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        )
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.email_security.submissions.with_raw_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = await response.parse()
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        async with async_client.email_security.submissions.with_streaming_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "alert_id": "alert_id",
                    "expected_disposition": "MALICIOUS",
                }
            ],
            type="reclassification",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = await response.parse()
            assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.email_security.submissions.with_raw_response.create(
                account_id="",
                messages=[
                    {
                        "alert_id": "alert_id",
                        "expected_disposition": "MALICIOUS",
                    }
                ],
                type="reclassification",
            )

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        submission = await async_client.email_security.submissions.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        )
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.email_security.submissions.with_raw_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = await response.parse()
        assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        async with async_client.email_security.submissions.with_streaming_response.create(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            messages=[
                {
                    "expected_disposition": "MALICIOUS",
                    "message_id": "message_id",
                    "postfix_id": "4Njp3P0STMz2c02Q",
                    "recipient_emails": ["string"],
                }
            ],
            type="missed_detection",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = await response.parse()
            assert_matches_type(SubmissionCreateResponse, submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.email_security.submissions.with_raw_response.create(
                account_id="",
                messages=[
                    {
                        "expected_disposition": "MALICIOUS",
                        "message_id": "message_id",
                        "postfix_id": "4Njp3P0STMz2c02Q",
                        "recipient_emails": ["string"],
                    }
                ],
                type="missed_detection",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncCloudflare) -> None:
        submission = await async_client.email_security.submissions.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(AsyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCloudflare) -> None:
        submission = await async_client.email_security.submissions.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            direction="asc",
            end=parse_datetime("2019-12-27T18:11:19.117Z"),
            escalated_from_user=True,
            order="submission_id",
            original_disposition="MALICIOUS",
            outcome_disposition="MALICIOUS",
            page=1,
            per_page=20,
            query="query",
            requested_disposition="MALICIOUS",
            start=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="status",
            submission_id="submission_id",
            type="TEAM",
        )
        assert_matches_type(AsyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.email_security.submissions.with_raw_response.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        submission = await response.parse()
        assert_matches_type(AsyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCloudflare) -> None:
        async with async_client.email_security.submissions.with_streaming_response.list(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            submission = await response.parse()
            assert_matches_type(AsyncV4PagePaginationArray[SubmissionListResponse], submission, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.email_security.submissions.with_raw_response.list(
                account_id="",
            )
