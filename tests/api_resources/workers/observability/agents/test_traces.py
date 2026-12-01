# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.pagination import SyncCursorPagination, AsyncCursorPagination
from cloudflare.types.workers.observability.agents import (
    TraceGetResponse,
    TraceListResponse,
    TraceEventsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTraces:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.list(
            account_id="account_id",
        )
        assert_matches_type(SyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.list(
            account_id="account_id",
            agent="x",
            cursor="x",
            from_=0,
            per_page=1,
            service="x",
            to=0,
        )
        assert_matches_type(SyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Cloudflare) -> None:
        response = client.workers.observability.agents.traces.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = response.parse()
        assert_matches_type(SyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Cloudflare) -> None:
        with client.workers.observability.agents.traces.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = response.parse()
            assert_matches_type(SyncCursorPagination[TraceListResponse], trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.agents.traces.with_raw_response.list(
                account_id="",
            )

    @parametrize
    def test_method_events(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.events(
            trace_id="traceId",
            account_id="account_id",
        )
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    def test_method_events_with_all_params(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.events(
            trace_id="traceId",
            account_id="account_id",
            cursor="x",
            from_=0,
            per_page=1,
            to=0,
        )
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    def test_raw_response_events(self, client: Cloudflare) -> None:
        response = client.workers.observability.agents.traces.with_raw_response.events(
            trace_id="traceId",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = response.parse()
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    def test_streaming_response_events(self, client: Cloudflare) -> None:
        with client.workers.observability.agents.traces.with_streaming_response.events(
            trace_id="traceId",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = response.parse()
            assert_matches_type(TraceEventsResponse, trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_events(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.agents.traces.with_raw_response.events(
                trace_id="traceId",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `trace_id` but received ''"):
            client.workers.observability.agents.traces.with_raw_response.events(
                trace_id="",
                account_id="account_id",
            )

    @parametrize
    def test_method_get(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.get(
            trace_id="traceId",
            account_id="account_id",
        )
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    def test_method_get_with_all_params(self, client: Cloudflare) -> None:
        trace = client.workers.observability.agents.traces.get(
            trace_id="traceId",
            account_id="account_id",
            from_=0,
            to=0,
        )
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Cloudflare) -> None:
        response = client.workers.observability.agents.traces.with_raw_response.get(
            trace_id="traceId",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = response.parse()
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Cloudflare) -> None:
        with client.workers.observability.agents.traces.with_streaming_response.get(
            trace_id="traceId",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = response.parse()
            assert_matches_type(TraceGetResponse, trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_get(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.workers.observability.agents.traces.with_raw_response.get(
                trace_id="traceId",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `trace_id` but received ''"):
            client.workers.observability.agents.traces.with_raw_response.get(
                trace_id="",
                account_id="account_id",
            )


class TestAsyncTraces:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.list(
            account_id="account_id",
        )
        assert_matches_type(AsyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.list(
            account_id="account_id",
            agent="x",
            cursor="x",
            from_=0,
            per_page=1,
            service="x",
            to=0,
        )
        assert_matches_type(AsyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.agents.traces.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = await response.parse()
        assert_matches_type(AsyncCursorPagination[TraceListResponse], trace, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.agents.traces.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = await response.parse()
            assert_matches_type(AsyncCursorPagination[TraceListResponse], trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.agents.traces.with_raw_response.list(
                account_id="",
            )

    @parametrize
    async def test_method_events(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.events(
            trace_id="traceId",
            account_id="account_id",
        )
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    async def test_method_events_with_all_params(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.events(
            trace_id="traceId",
            account_id="account_id",
            cursor="x",
            from_=0,
            per_page=1,
            to=0,
        )
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    async def test_raw_response_events(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.agents.traces.with_raw_response.events(
            trace_id="traceId",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = await response.parse()
        assert_matches_type(TraceEventsResponse, trace, path=["response"])

    @parametrize
    async def test_streaming_response_events(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.agents.traces.with_streaming_response.events(
            trace_id="traceId",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = await response.parse()
            assert_matches_type(TraceEventsResponse, trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_events(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.agents.traces.with_raw_response.events(
                trace_id="traceId",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `trace_id` but received ''"):
            await async_client.workers.observability.agents.traces.with_raw_response.events(
                trace_id="",
                account_id="account_id",
            )

    @parametrize
    async def test_method_get(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.get(
            trace_id="traceId",
            account_id="account_id",
        )
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    async def test_method_get_with_all_params(self, async_client: AsyncCloudflare) -> None:
        trace = await async_client.workers.observability.agents.traces.get(
            trace_id="traceId",
            account_id="account_id",
            from_=0,
            to=0,
        )
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.workers.observability.agents.traces.with_raw_response.get(
            trace_id="traceId",
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        trace = await response.parse()
        assert_matches_type(TraceGetResponse, trace, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncCloudflare) -> None:
        async with async_client.workers.observability.agents.traces.with_streaming_response.get(
            trace_id="traceId",
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            trace = await response.parse()
            assert_matches_type(TraceGetResponse, trace, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_get(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.workers.observability.agents.traces.with_raw_response.get(
                trace_id="traceId",
                account_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `trace_id` but received ''"):
            await async_client.workers.observability.agents.traces.with_raw_response.get(
                trace_id="",
                account_id="account_id",
            )
