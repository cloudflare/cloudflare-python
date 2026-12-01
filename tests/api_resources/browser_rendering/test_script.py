# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.browser_rendering import (
    ScriptCreateResponse,
    ScriptExecuteResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestScript:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Cloudflare) -> None:
        script = client.browser_rendering.script.create(
            account_id="account_id",
            code="code",
        )
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Cloudflare) -> None:
        script = client.browser_rendering.script.create(
            account_id="account_id",
            code="code",
            browser="kitesurf",
            keep_alive=10000,
            lab=True,
            recording=True,
            library="playwright",
            api_timeout=1,
        )
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Cloudflare) -> None:
        response = client.browser_rendering.script.with_raw_response.create(
            account_id="account_id",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        script = response.parse()
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Cloudflare) -> None:
        with client.browser_rendering.script.with_streaming_response.create(
            account_id="account_id",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            script = response.parse()
            assert_matches_type(ScriptCreateResponse, script, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.browser_rendering.script.with_raw_response.create(
                account_id="",
                code="code",
            )

    @parametrize
    def test_method_execute(self, client: Cloudflare) -> None:
        script = client.browser_rendering.script.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        )
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    def test_method_execute_with_all_params(self, client: Cloudflare) -> None:
        script = client.browser_rendering.script.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
            library="playwright",
            target_id="targetId",
            api_timeout=1,
        )
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    def test_raw_response_execute(self, client: Cloudflare) -> None:
        response = client.browser_rendering.script.with_raw_response.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        script = response.parse()
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    def test_streaming_response_execute(self, client: Cloudflare) -> None:
        with client.browser_rendering.script.with_streaming_response.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            script = response.parse()
            assert_matches_type(ScriptExecuteResponse, script, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_execute(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.browser_rendering.script.with_raw_response.execute(
                session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                account_id="",
                code="code",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            client.browser_rendering.script.with_raw_response.execute(
                session_id="",
                account_id="account_id",
                code="code",
            )


class TestAsyncScript:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncCloudflare) -> None:
        script = await async_client.browser_rendering.script.create(
            account_id="account_id",
            code="code",
        )
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCloudflare) -> None:
        script = await async_client.browser_rendering.script.create(
            account_id="account_id",
            code="code",
            browser="kitesurf",
            keep_alive=10000,
            lab=True,
            recording=True,
            library="playwright",
            api_timeout=1,
        )
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.browser_rendering.script.with_raw_response.create(
            account_id="account_id",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        script = await response.parse()
        assert_matches_type(ScriptCreateResponse, script, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCloudflare) -> None:
        async with async_client.browser_rendering.script.with_streaming_response.create(
            account_id="account_id",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            script = await response.parse()
            assert_matches_type(ScriptCreateResponse, script, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.browser_rendering.script.with_raw_response.create(
                account_id="",
                code="code",
            )

    @parametrize
    async def test_method_execute(self, async_client: AsyncCloudflare) -> None:
        script = await async_client.browser_rendering.script.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        )
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    async def test_method_execute_with_all_params(self, async_client: AsyncCloudflare) -> None:
        script = await async_client.browser_rendering.script.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
            library="playwright",
            target_id="targetId",
            api_timeout=1,
        )
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    async def test_raw_response_execute(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.browser_rendering.script.with_raw_response.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        script = await response.parse()
        assert_matches_type(ScriptExecuteResponse, script, path=["response"])

    @parametrize
    async def test_streaming_response_execute(self, async_client: AsyncCloudflare) -> None:
        async with async_client.browser_rendering.script.with_streaming_response.execute(
            session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            account_id="account_id",
            code="code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            script = await response.parse()
            assert_matches_type(ScriptExecuteResponse, script, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_execute(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.browser_rendering.script.with_raw_response.execute(
                session_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                account_id="",
                code="code",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `session_id` but received ''"):
            await async_client.browser_rendering.script.with_raw_response.execute(
                session_id="",
                account_id="account_id",
                code="code",
            )
