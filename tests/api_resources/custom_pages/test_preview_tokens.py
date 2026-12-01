# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.custom_pages import PreviewTokenCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPreviewTokens:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Cloudflare) -> None:
        preview_token = client.custom_pages.preview_tokens.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Cloudflare) -> None:
        preview_token = client.custom_pages.preview_tokens.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Cloudflare) -> None:
        response = client.custom_pages.preview_tokens.with_raw_response.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        preview_token = response.parse()
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Cloudflare) -> None:
        with client.custom_pages.preview_tokens.with_streaming_response.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            preview_token = response.parse()
            assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.custom_pages.preview_tokens.with_raw_response.create(
                act="preview",
                target="block:waf",
                url="https://example.com/error.html",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.custom_pages.preview_tokens.with_raw_response.create(
                act="preview",
                target="block:waf",
                url="https://example.com/error.html",
                account_id="account_id",
            )


class TestAsyncPreviewTokens:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncCloudflare) -> None:
        preview_token = await async_client.custom_pages.preview_tokens.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCloudflare) -> None:
        preview_token = await async_client.custom_pages.preview_tokens.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.custom_pages.preview_tokens.with_raw_response.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        preview_token = await response.parse()
        assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCloudflare) -> None:
        async with async_client.custom_pages.preview_tokens.with_streaming_response.create(
            act="preview",
            target="block:waf",
            url="https://example.com/error.html",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            preview_token = await response.parse()
            assert_matches_type(Optional[PreviewTokenCreateResponse], preview_token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.custom_pages.preview_tokens.with_raw_response.create(
                act="preview",
                target="block:waf",
                url="https://example.com/error.html",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.custom_pages.preview_tokens.with_raw_response.create(
                act="preview",
                target="block:waf",
                url="https://example.com/error.html",
                account_id="account_id",
            )
