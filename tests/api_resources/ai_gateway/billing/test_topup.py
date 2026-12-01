# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.ai_gateway.billing import (
    TopupCreateResponse,
    TopupLimitsResponse,
    TopupStatusResponse,
    TopupEligibilityResponse,
    TopupGetEligibilityResponse,
)

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTopup:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_create(self, client: Cloudflare) -> None:
        topup = client.ai_gateway.billing.topup.create(
            account_id="account_id",
            amount=5000,
        )
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_create_with_all_params(self, client: Cloudflare) -> None:
        topup = client.ai_gateway.billing.topup.create(
            account_id="account_id",
            amount=5000,
            payment_method_id="pm_123",
        )
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_raw_response_create(self, client: Cloudflare) -> None:
        response = client.ai_gateway.billing.topup.with_raw_response.create(
            account_id="account_id",
            amount=5000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = response.parse()
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_streaming_response_create(self, client: Cloudflare) -> None:
        with client.ai_gateway.billing.topup.with_streaming_response.create(
            account_id="account_id",
            amount=5000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = response.parse()
            assert_matches_type(TopupCreateResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_path_params_create(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.ai_gateway.billing.topup.with_raw_response.create(
                account_id="",
                amount=5000,
            )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_eligibility(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = client.ai_gateway.billing.topup.eligibility(
                account_id="account_id",
            )

        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_eligibility_with_all_params(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = client.ai_gateway.billing.topup.eligibility(
                account_id="account_id",
                contract_version=0,
                payment_methods=[
                    {
                        "default": True,
                        "last_four": "4242",
                        "type": "CREDIT_CARD",
                    }
                ],
            )

        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_raw_response_eligibility(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.ai_gateway.billing.topup.with_raw_response.eligibility(
                account_id="account_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = response.parse()
        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_streaming_response_eligibility(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with client.ai_gateway.billing.topup.with_streaming_response.eligibility(
                account_id="account_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                topup = response.parse()
                assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_path_params_eligibility(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
                client.ai_gateway.billing.topup.with_raw_response.eligibility(
                    account_id="",
                )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_get_eligibility(self, client: Cloudflare) -> None:
        topup = client.ai_gateway.billing.topup.get_eligibility(
            account_id="account_id",
        )
        assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_raw_response_get_eligibility(self, client: Cloudflare) -> None:
        response = client.ai_gateway.billing.topup.with_raw_response.get_eligibility(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = response.parse()
        assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_streaming_response_get_eligibility(self, client: Cloudflare) -> None:
        with client.ai_gateway.billing.topup.with_streaming_response.get_eligibility(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = response.parse()
            assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_path_params_get_eligibility(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.ai_gateway.billing.topup.with_raw_response.get_eligibility(
                account_id="",
            )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_limits(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = client.ai_gateway.billing.topup.limits(
                account_id="account_id",
            )

        assert_matches_type(TopupLimitsResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_raw_response_limits(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.ai_gateway.billing.topup.with_raw_response.limits(
                account_id="account_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = response.parse()
        assert_matches_type(TopupLimitsResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_streaming_response_limits(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with client.ai_gateway.billing.topup.with_streaming_response.limits(
                account_id="account_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                topup = response.parse()
                assert_matches_type(TopupLimitsResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_path_params_limits(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
                client.ai_gateway.billing.topup.with_raw_response.limits(
                    account_id="",
                )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_method_status(self, client: Cloudflare) -> None:
        topup = client.ai_gateway.billing.topup.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        )
        assert_matches_type(TopupStatusResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_raw_response_status(self, client: Cloudflare) -> None:
        response = client.ai_gateway.billing.topup.with_raw_response.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = response.parse()
        assert_matches_type(TopupStatusResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_streaming_response_status(self, client: Cloudflare) -> None:
        with client.ai_gateway.billing.topup.with_streaming_response.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = response.parse()
            assert_matches_type(TopupStatusResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    def test_path_params_status(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.ai_gateway.billing.topup.with_raw_response.status(
                account_id="",
                payment_intent_id="in_1abc",
            )


class TestAsyncTopup:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_create(self, async_client: AsyncCloudflare) -> None:
        topup = await async_client.ai_gateway.billing.topup.create(
            account_id="account_id",
            amount=5000,
        )
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCloudflare) -> None:
        topup = await async_client.ai_gateway.billing.topup.create(
            account_id="account_id",
            amount=5000,
            payment_method_id="pm_123",
        )
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.ai_gateway.billing.topup.with_raw_response.create(
            account_id="account_id",
            amount=5000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = await response.parse()
        assert_matches_type(TopupCreateResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCloudflare) -> None:
        async with async_client.ai_gateway.billing.topup.with_streaming_response.create(
            account_id="account_id",
            amount=5000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = await response.parse()
            assert_matches_type(TopupCreateResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.ai_gateway.billing.topup.with_raw_response.create(
                account_id="",
                amount=5000,
            )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_eligibility(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = await async_client.ai_gateway.billing.topup.eligibility(
                account_id="account_id",
            )

        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_eligibility_with_all_params(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = await async_client.ai_gateway.billing.topup.eligibility(
                account_id="account_id",
                contract_version=0,
                payment_methods=[
                    {
                        "default": True,
                        "last_four": "4242",
                        "type": "CREDIT_CARD",
                    }
                ],
            )

        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_raw_response_eligibility(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.ai_gateway.billing.topup.with_raw_response.eligibility(
                account_id="account_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = await response.parse()
        assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_streaming_response_eligibility(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.ai_gateway.billing.topup.with_streaming_response.eligibility(
                account_id="account_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                topup = await response.parse()
                assert_matches_type(TopupEligibilityResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_path_params_eligibility(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
                await async_client.ai_gateway.billing.topup.with_raw_response.eligibility(
                    account_id="",
                )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_get_eligibility(self, async_client: AsyncCloudflare) -> None:
        topup = await async_client.ai_gateway.billing.topup.get_eligibility(
            account_id="account_id",
        )
        assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_raw_response_get_eligibility(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.ai_gateway.billing.topup.with_raw_response.get_eligibility(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = await response.parse()
        assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_streaming_response_get_eligibility(self, async_client: AsyncCloudflare) -> None:
        async with async_client.ai_gateway.billing.topup.with_streaming_response.get_eligibility(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = await response.parse()
            assert_matches_type(TopupGetEligibilityResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_path_params_get_eligibility(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.ai_gateway.billing.topup.with_raw_response.get_eligibility(
                account_id="",
            )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_limits(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            topup = await async_client.ai_gateway.billing.topup.limits(
                account_id="account_id",
            )

        assert_matches_type(TopupLimitsResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_raw_response_limits(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.ai_gateway.billing.topup.with_raw_response.limits(
                account_id="account_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = await response.parse()
        assert_matches_type(TopupLimitsResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_streaming_response_limits(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.ai_gateway.billing.topup.with_streaming_response.limits(
                account_id="account_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                topup = await response.parse()
                assert_matches_type(TopupLimitsResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_path_params_limits(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
                await async_client.ai_gateway.billing.topup.with_raw_response.limits(
                    account_id="",
                )

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_method_status(self, async_client: AsyncCloudflare) -> None:
        topup = await async_client.ai_gateway.billing.topup.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        )
        assert_matches_type(TopupStatusResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_raw_response_status(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.ai_gateway.billing.topup.with_raw_response.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        topup = await response.parse()
        assert_matches_type(TopupStatusResponse, topup, path=["response"])

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_streaming_response_status(self, async_client: AsyncCloudflare) -> None:
        async with async_client.ai_gateway.billing.topup.with_streaming_response.status(
            account_id="account_id",
            payment_intent_id="in_1abc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            topup = await response.parse()
            assert_matches_type(TopupStatusResponse, topup, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="HTTP 404 error from prism")
    @parametrize
    async def test_path_params_status(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.ai_gateway.billing.topup.with_raw_response.status(
                account_id="",
                payment_intent_id="in_1abc",
            )
