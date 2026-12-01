# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.alerting.policies import (
    EmailDetailsResponse,
    EmailUnsubscribeResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEmail:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_details(self, client: Cloudflare) -> None:
        email = client.alerting.policies.email.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )
        assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

    @parametrize
    def test_raw_response_details(self, client: Cloudflare) -> None:
        response = client.alerting.policies.email.with_raw_response.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email = response.parse()
        assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

    @parametrize
    def test_streaming_response_details(self, client: Cloudflare) -> None:
        with client.alerting.policies.email.with_streaming_response.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email = response.parse()
            assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_details(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.alerting.policies.email.with_raw_response.details(
                policy_id="0da2b59ef118439d8097bdfb215203c9",
                account_id="",
                token="token",
                email="dev@stainless.com",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `policy_id` but received ''"):
            client.alerting.policies.email.with_raw_response.details(
                policy_id="",
                account_id="023e105f4ecef8ad9ca31a8372d0c353",
                token="token",
                email="dev@stainless.com",
            )

    @parametrize
    def test_method_unsubscribe(self, client: Cloudflare) -> None:
        email = client.alerting.policies.email.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )
        assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

    @parametrize
    def test_raw_response_unsubscribe(self, client: Cloudflare) -> None:
        response = client.alerting.policies.email.with_raw_response.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email = response.parse()
        assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

    @parametrize
    def test_streaming_response_unsubscribe(self, client: Cloudflare) -> None:
        with client.alerting.policies.email.with_streaming_response.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email = response.parse()
            assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_unsubscribe(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.alerting.policies.email.with_raw_response.unsubscribe(
                policy_id="0da2b59ef118439d8097bdfb215203c9",
                account_id="",
                token="token",
                email="dev@stainless.com",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `policy_id` but received ''"):
            client.alerting.policies.email.with_raw_response.unsubscribe(
                policy_id="",
                account_id="023e105f4ecef8ad9ca31a8372d0c353",
                token="token",
                email="dev@stainless.com",
            )


class TestAsyncEmail:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_details(self, async_client: AsyncCloudflare) -> None:
        email = await async_client.alerting.policies.email.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )
        assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

    @parametrize
    async def test_raw_response_details(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.alerting.policies.email.with_raw_response.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email = await response.parse()
        assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

    @parametrize
    async def test_streaming_response_details(self, async_client: AsyncCloudflare) -> None:
        async with async_client.alerting.policies.email.with_streaming_response.details(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email = await response.parse()
            assert_matches_type(Optional[EmailDetailsResponse], email, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_details(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.alerting.policies.email.with_raw_response.details(
                policy_id="0da2b59ef118439d8097bdfb215203c9",
                account_id="",
                token="token",
                email="dev@stainless.com",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `policy_id` but received ''"):
            await async_client.alerting.policies.email.with_raw_response.details(
                policy_id="",
                account_id="023e105f4ecef8ad9ca31a8372d0c353",
                token="token",
                email="dev@stainless.com",
            )

    @parametrize
    async def test_method_unsubscribe(self, async_client: AsyncCloudflare) -> None:
        email = await async_client.alerting.policies.email.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )
        assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

    @parametrize
    async def test_raw_response_unsubscribe(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.alerting.policies.email.with_raw_response.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email = await response.parse()
        assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

    @parametrize
    async def test_streaming_response_unsubscribe(self, async_client: AsyncCloudflare) -> None:
        async with async_client.alerting.policies.email.with_streaming_response.unsubscribe(
            policy_id="0da2b59ef118439d8097bdfb215203c9",
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            token="token",
            email="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email = await response.parse()
            assert_matches_type(Optional[EmailUnsubscribeResponse], email, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_unsubscribe(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.alerting.policies.email.with_raw_response.unsubscribe(
                policy_id="0da2b59ef118439d8097bdfb215203c9",
                account_id="",
                token="token",
                email="dev@stainless.com",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `policy_id` but received ''"):
            await async_client.alerting.policies.email.with_raw_response.unsubscribe(
                policy_id="",
                account_id="023e105f4ecef8ad9ca31a8372d0c353",
                token="token",
                email="dev@stainless.com",
            )
