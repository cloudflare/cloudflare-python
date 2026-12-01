# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.firewall import PayloadLoggingKey

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPayloadLogging:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Cloudflare) -> None:
        response = client.firewall.payload_logging.with_raw_response.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Cloudflare) -> None:
        with client.firewall.payload_logging.with_streaming_response.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.update(
                public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.update(
                public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
                account_id="account_id",
            )

    @parametrize
    def test_method_delete(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.delete(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_method_delete_with_all_params(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.delete(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Cloudflare) -> None:
        response = client.firewall.payload_logging.with_raw_response.delete(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Cloudflare) -> None:
        with client.firewall.payload_logging.with_streaming_response.delete(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.delete(
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.delete(
                account_id="account_id",
            )

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.get(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_method_get_with_all_params(self, client: Cloudflare) -> None:
        payload_logging = client.firewall.payload_logging.get(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.firewall.payload_logging.with_raw_response.get(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.firewall.payload_logging.with_streaming_response.get(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.get(
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            client.firewall.payload_logging.with_raw_response.get(
                account_id="account_id",
            )


class TestAsyncPayloadLogging:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.firewall.payload_logging.with_raw_response.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = await response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCloudflare) -> None:
        async with async_client.firewall.payload_logging.with_streaming_response.update(
            public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = await response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.update(
                public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.update(
                public_key="Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=",
                account_id="account_id",
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.delete(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.delete(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.firewall.payload_logging.with_raw_response.delete(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = await response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncCloudflare) -> None:
        async with async_client.firewall.payload_logging.with_streaming_response.delete(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = await response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.delete(
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.delete(
                account_id="account_id",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.get(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncCloudflare) -> None:
        payload_logging = await async_client.firewall.payload_logging.get(
            account_id="account_id",
        )
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.firewall.payload_logging.with_raw_response.get(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payload_logging = await response.parse()
        assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.firewall.payload_logging.with_streaming_response.get(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payload_logging = await response.parse()
            assert_matches_type(PayloadLoggingKey, payload_logging, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.get(
                account_id="",
            )

        with pytest.raises(ValueError, match=r"You must provide either account_id or zone_id"):
            await async_client.firewall.payload_logging.with_raw_response.get(
                account_id="account_id",
            )
