# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.containers import ContainerUsageResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestContainers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_usage(self, client: Cloudflare) -> None:
        container = client.containers.usage(
            account_id="account-123",
        )
        assert_matches_type(ContainerUsageResponse, container, path=["response"])

    @parametrize
    def test_raw_response_usage(self, client: Cloudflare) -> None:
        response = client.containers.with_raw_response.usage(
            account_id="account-123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        container = response.parse()
        assert_matches_type(ContainerUsageResponse, container, path=["response"])

    @parametrize
    def test_streaming_response_usage(self, client: Cloudflare) -> None:
        with client.containers.with_streaming_response.usage(
            account_id="account-123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            container = response.parse()
            assert_matches_type(ContainerUsageResponse, container, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_usage(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.containers.with_raw_response.usage(
                account_id="",
            )


class TestAsyncContainers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_usage(self, async_client: AsyncCloudflare) -> None:
        container = await async_client.containers.usage(
            account_id="account-123",
        )
        assert_matches_type(ContainerUsageResponse, container, path=["response"])

    @parametrize
    async def test_raw_response_usage(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.containers.with_raw_response.usage(
            account_id="account-123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        container = await response.parse()
        assert_matches_type(ContainerUsageResponse, container, path=["response"])

    @parametrize
    async def test_streaming_response_usage(self, async_client: AsyncCloudflare) -> None:
        async with async_client.containers.with_streaming_response.usage(
            account_id="account-123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            container = await response.parse()
            assert_matches_type(ContainerUsageResponse, container, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_usage(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.containers.with_raw_response.usage(
                account_id="",
            )
