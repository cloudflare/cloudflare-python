# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.cloudforce_one.threat_signals import SearchSearchResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSearch:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Cloudflare) -> None:
        search = client.cloudforce_one.threat_signals.search.search(
            account_id="account_id",
            query="x",
        )
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Cloudflare) -> None:
        search = client.cloudforce_one.threat_signals.search.search(
            account_id="account_id",
            query="x",
            feed_id=["550e8400-e29b-41d4-a716-446655440000"],
            max_results="",
        )
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Cloudflare) -> None:
        response = client.cloudforce_one.threat_signals.search.with_raw_response.search(
            account_id="account_id",
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        search = response.parse()
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Cloudflare) -> None:
        with client.cloudforce_one.threat_signals.search.with_streaming_response.search(
            account_id="account_id",
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            search = response.parse()
            assert_matches_type(SearchSearchResponse, search, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_search(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.cloudforce_one.threat_signals.search.with_raw_response.search(
                account_id="",
                query="x",
            )


class TestAsyncSearch:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncCloudflare) -> None:
        search = await async_client.cloudforce_one.threat_signals.search.search(
            account_id="account_id",
            query="x",
        )
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncCloudflare) -> None:
        search = await async_client.cloudforce_one.threat_signals.search.search(
            account_id="account_id",
            query="x",
            feed_id=["550e8400-e29b-41d4-a716-446655440000"],
            max_results="",
        )
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.cloudforce_one.threat_signals.search.with_raw_response.search(
            account_id="account_id",
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        search = await response.parse()
        assert_matches_type(SearchSearchResponse, search, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncCloudflare) -> None:
        async with async_client.cloudforce_one.threat_signals.search.with_streaming_response.search(
            account_id="account_id",
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            search = await response.parse()
            assert_matches_type(SearchSearchResponse, search, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_search(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.cloudforce_one.threat_signals.search.with_raw_response.search(
                account_id="",
                query="x",
            )
