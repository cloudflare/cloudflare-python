# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.zero_trust import RiskScoringGetResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestRiskScoring:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        risk_scoring = client.zero_trust.risk_scoring.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    def test_method_get_with_all_params(self, client: Cloudflare) -> None:
        risk_scoring = client.zero_trust.risk_scoring.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
            direction="asc",
            order_by="timestamp",
            page=1,
            per_page=1,
            time_zone="America/Chicago",
            timestamp={"between": "1790812800:1790899200"},
        )
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.zero_trust.risk_scoring.with_raw_response.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        risk_scoring = response.parse()
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.zero_trust.risk_scoring.with_streaming_response.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            risk_scoring = response.parse()
            assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.risk_scoring.with_raw_response.get(
                user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            client.zero_trust.risk_scoring.with_raw_response.get(
                user_id="",
                account_id="0ee7ea44703746e777422a5a11d797b9",
            )

    @parametrize
    def test_method_reset(self, client: Cloudflare) -> None:
        risk_scoring = client.zero_trust.risk_scoring.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )
        assert_matches_type(object, risk_scoring, path=["response"])

    @parametrize
    def test_raw_response_reset(self, client: Cloudflare) -> None:
        response = client.zero_trust.risk_scoring.with_raw_response.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        risk_scoring = response.parse()
        assert_matches_type(object, risk_scoring, path=["response"])

    @parametrize
    def test_streaming_response_reset(self, client: Cloudflare) -> None:
        with client.zero_trust.risk_scoring.with_streaming_response.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            risk_scoring = response.parse()
            assert_matches_type(object, risk_scoring, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_reset(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.risk_scoring.with_raw_response.reset(
                user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            client.zero_trust.risk_scoring.with_raw_response.reset(
                user_id="",
                account_id="0ee7ea44703746e777422a5a11d797b9",
            )


class TestAsyncRiskScoring:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        risk_scoring = await async_client.zero_trust.risk_scoring.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncCloudflare) -> None:
        risk_scoring = await async_client.zero_trust.risk_scoring.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
            direction="asc",
            order_by="timestamp",
            page=1,
            per_page=1,
            time_zone="America/Chicago",
            timestamp={"between": "1790812800:1790899200"},
        )
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.risk_scoring.with_raw_response.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        risk_scoring = await response.parse()
        assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.risk_scoring.with_streaming_response.get(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            risk_scoring = await response.parse()
            assert_matches_type(Optional[RiskScoringGetResponse], risk_scoring, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.risk_scoring.with_raw_response.get(
                user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            await async_client.zero_trust.risk_scoring.with_raw_response.get(
                user_id="",
                account_id="0ee7ea44703746e777422a5a11d797b9",
            )

    @parametrize
    async def test_method_reset(self, async_client: AsyncCloudflare) -> None:
        risk_scoring = await async_client.zero_trust.risk_scoring.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )
        assert_matches_type(object, risk_scoring, path=["response"])

    @parametrize
    async def test_raw_response_reset(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.risk_scoring.with_raw_response.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        risk_scoring = await response.parse()
        assert_matches_type(object, risk_scoring, path=["response"])

    @parametrize
    async def test_streaming_response_reset(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.risk_scoring.with_streaming_response.reset(
            user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
            account_id="0ee7ea44703746e777422a5a11d797b9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            risk_scoring = await response.parse()
            assert_matches_type(object, risk_scoring, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_reset(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.risk_scoring.with_raw_response.reset(
                user_id="f174e90a-fafe-4643-bbbc-4a0ed4fc8415",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            await async_client.zero_trust.risk_scoring.with_raw_response.reset(
                user_id="",
                account_id="0ee7ea44703746e777422a5a11d797b9",
            )
