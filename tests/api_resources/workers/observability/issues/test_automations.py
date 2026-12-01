# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.workers.observability.issues import (
    AutomationGetResponse,
    AutomationListResponse,
    AutomationCreateResponse,
    AutomationDeleteResponse,
    AutomationUpdateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAutomations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.create(
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.create(
            account_id="account_id",
            policy_id="x",
            after_inactivity_seconds=3600,
            after_occurrences=1,
            enabled=True,
            name="x",
            service="x",
        )
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.automations.with_raw_response.create(
            account_id="account_id",
            policy_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.automations.with_streaming_response.create(
            account_id="account_id",
            policy_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationCreateResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.create(
                account_id="",
                policy_id="x",
            )

    @parametrize
    def test_method_update(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
            after_inactivity_seconds=3600,
            after_occurrences=1,
            enabled=True,
            name="x",
            service="x",
        )
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.automations.with_raw_response.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.automations.with_streaming_response.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.update(
                automation_id="x",
                account_id="",
                policy_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.update(
                automation_id="",
                account_id="account_id",
                policy_id="x",
            )

    @parametrize
    def test_method_list(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.list(
            account_id="account_id",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.list(
            account_id="account_id",
            service="x",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.automations.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.automations.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationListResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.list(
                account_id="",
            )

    @parametrize
    def test_method_delete(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.delete(
            automation_id="x",
            account_id="account_id",
        )
        assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.automations.with_raw_response.delete(
            automation_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.automations.with_streaming_response.delete(
            automation_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.delete(
                automation_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.delete(
                automation_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        automation = client.workers.observability.issues.automations.get(
            automation_id="x",
            account_id="account_id",
        )
        assert_matches_type(AutomationGetResponse, automation, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.workers.observability.issues.automations.with_raw_response.get(
            automation_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = response.parse()
        assert_matches_type(AutomationGetResponse, automation, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.workers.observability.issues.automations.with_streaming_response.get(
            automation_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = response.parse()
            assert_matches_type(AutomationGetResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.get(
                automation_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            client.workers.observability.issues.automations.with_raw_response.get(
                automation_id="",
                account_id="account_id",
            )


class TestAsyncAutomations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.create(
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.create(
            account_id="account_id",
            policy_id="x",
            after_inactivity_seconds=3600,
            after_occurrences=1,
            enabled=True,
            name="x",
            service="x",
        )
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.automations.with_raw_response.create(
            account_id="account_id",
            policy_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationCreateResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.automations.with_streaming_response.create(
            account_id="account_id",
            policy_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationCreateResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.create(
                account_id="",
                policy_id="x",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        )
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
            after_inactivity_seconds=3600,
            after_occurrences=1,
            enabled=True,
            name="x",
            service="x",
        )
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.automations.with_raw_response.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.automations.with_streaming_response.update(
            automation_id="x",
            account_id="account_id",
            policy_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationUpdateResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.update(
                automation_id="x",
                account_id="",
                policy_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.update(
                automation_id="",
                account_id="account_id",
                policy_id="x",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.list(
            account_id="account_id",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.list(
            account_id="account_id",
            service="x",
        )
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.automations.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationListResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.automations.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationListResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.list(
                account_id="",
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.delete(
            automation_id="x",
            account_id="account_id",
        )
        assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.automations.with_raw_response.delete(
            automation_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.automations.with_streaming_response.delete(
            automation_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationDeleteResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.delete(
                automation_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.delete(
                automation_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        automation = await async_client.workers.observability.issues.automations.get(
            automation_id="x",
            account_id="account_id",
        )
        assert_matches_type(AutomationGetResponse, automation, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.issues.automations.with_raw_response.get(
            automation_id="x",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        automation = await response.parse()
        assert_matches_type(AutomationGetResponse, automation, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.issues.automations.with_streaming_response.get(
            automation_id="x",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            automation = await response.parse()
            assert_matches_type(AutomationGetResponse, automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.get(
                automation_id="x",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `automation_id` but received ''"):
            await async_client.workers.observability.issues.automations.with_raw_response.get(
                automation_id="",
                account_id="account_id",
            )
