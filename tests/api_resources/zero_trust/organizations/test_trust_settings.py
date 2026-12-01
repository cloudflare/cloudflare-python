# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.zero_trust.organizations import (
    TrustSettingGetResponse,
    TrustSettingDeleteResponse,
    TrustSettingUpdateResponse,
    TrustSettingReplaceResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTrustSettings:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
            trusting_accounts=["023e105f4ecef8ad9ca31a8372d0c353"],
        )
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Cloudflare) -> None:
        response = client.zero_trust.organizations.trust_settings.with_raw_response.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = response.parse()
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Cloudflare) -> None:
        with client.zero_trust.organizations.trust_settings.with_streaming_response.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = response.parse()
            assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.organizations.trust_settings.with_raw_response.update(
                account_id="",
            )

    @parametrize
    def test_method_delete(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Cloudflare) -> None:
        response = client.zero_trust.organizations.trust_settings.with_raw_response.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = response.parse()
        assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Cloudflare) -> None:
        with client.zero_trust.organizations.trust_settings.with_streaming_response.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = response.parse()
            assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.organizations.trust_settings.with_raw_response.delete(
                account_id="",
            )

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.zero_trust.organizations.trust_settings.with_raw_response.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = response.parse()
        assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.zero_trust.organizations.trust_settings.with_streaming_response.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = response.parse()
            assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.organizations.trust_settings.with_raw_response.get(
                account_id="",
            )

    @parametrize
    def test_method_replace(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        )
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    def test_method_replace_with_all_params(self, client: Cloudflare) -> None:
        trust_setting = client.zero_trust.organizations.trust_settings.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
            trusting_accounts=["023e105f4ecef8ad9ca31a8372d0c353"],
        )
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    def test_raw_response_replace(self, client: Cloudflare) -> None:
        response = client.zero_trust.organizations.trust_settings.with_raw_response.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = response.parse()
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    def test_streaming_response_replace(self, client: Cloudflare) -> None:
        with client.zero_trust.organizations.trust_settings.with_streaming_response.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = response.parse()
            assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_replace(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.zero_trust.organizations.trust_settings.with_raw_response.replace(
                account_id="",
                grant_trust_to_all_accounts_in_org=False,
            )


class TestAsyncTrustSettings:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
            trusting_accounts=["023e105f4ecef8ad9ca31a8372d0c353"],
        )
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.organizations.trust_settings.with_raw_response.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = await response.parse()
        assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.organizations.trust_settings.with_streaming_response.update(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = await response.parse()
            assert_matches_type(Optional[TrustSettingUpdateResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.organizations.trust_settings.with_raw_response.update(
                account_id="",
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.organizations.trust_settings.with_raw_response.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = await response.parse()
        assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.organizations.trust_settings.with_streaming_response.delete(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = await response.parse()
            assert_matches_type(Optional[TrustSettingDeleteResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.organizations.trust_settings.with_raw_response.delete(
                account_id="",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )
        assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.organizations.trust_settings.with_raw_response.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = await response.parse()
        assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.organizations.trust_settings.with_streaming_response.get(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = await response.parse()
            assert_matches_type(Optional[TrustSettingGetResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.organizations.trust_settings.with_raw_response.get(
                account_id="",
            )

    @parametrize
    async def test_method_replace(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        )
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    async def test_method_replace_with_all_params(self, async_client: AsyncCloudflare) -> None:
        trust_setting = await async_client.zero_trust.organizations.trust_settings.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
            trusting_accounts=["023e105f4ecef8ad9ca31a8372d0c353"],
        )
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    async def test_raw_response_replace(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.zero_trust.organizations.trust_settings.with_raw_response.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trust_setting = await response.parse()
        assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

    @parametrize
    async def test_streaming_response_replace(self, async_client: AsyncCloudflare) -> None:
        async with async_client.zero_trust.organizations.trust_settings.with_streaming_response.replace(
            account_id="023e105f4ecef8ad9ca31a8372d0c353",
            grant_trust_to_all_accounts_in_org=False,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trust_setting = await response.parse()
            assert_matches_type(Optional[TrustSettingReplaceResponse], trust_setting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_replace(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.zero_trust.organizations.trust_settings.with_raw_response.replace(
                account_id="",
                grant_trust_to_all_accounts_in_org=False,
            )
