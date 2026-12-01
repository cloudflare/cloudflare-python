# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare._utils import parse_datetime
from cloudflare.types.radar import (
    NetFlowsSummaryResponse,
    NetFlowsSummaryV2Response,
    NetFlowsTimeseriesResponse,
    NetFlowsTimeseriesGroupsResponse,
)

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestNetFlows:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_summary(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            netflows = client.radar.netflows.summary()

        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    def test_method_summary_with_all_params(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            netflows = client.radar.netflows.summary(
                asn=["string"],
                continent=["string"],
                date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
                date_range=["7d"],
                date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
                format="JSON",
                geo_id=["string"],
                location=["string"],
                name=["main_series"],
            )

        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    def test_raw_response_summary(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.radar.netflows.with_raw_response.summary()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = response.parse()
        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    def test_streaming_response_summary(self, client: Cloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            with client.radar.netflows.with_streaming_response.summary() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                netflows = response.parse()
                assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_summary_v2(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.summary_v2(
            dimension="ADM1",
        )
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    def test_method_summary_v2_with_all_params(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.summary_v2(
            dimension="ADM1",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            limit_per_group=10,
            location=["string"],
            name=["main_series"],
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    def test_raw_response_summary_v2(self, client: Cloudflare) -> None:
        response = client.radar.netflows.with_raw_response.summary_v2(
            dimension="ADM1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = response.parse()
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    def test_streaming_response_summary_v2(self, client: Cloudflare) -> None:
        with client.radar.netflows.with_streaming_response.summary_v2(
            dimension="ADM1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = response.parse()
            assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_timeseries(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.timeseries()
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    def test_method_timeseries_with_all_params(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.timeseries(
            agg_interval="1h",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            location=["string"],
            name=["main_series"],
            normalization="MIN0_MAX",
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    def test_raw_response_timeseries(self, client: Cloudflare) -> None:
        response = client.radar.netflows.with_raw_response.timeseries()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = response.parse()
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    def test_streaming_response_timeseries(self, client: Cloudflare) -> None:
        with client.radar.netflows.with_streaming_response.timeseries() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = response.parse()
            assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_timeseries_groups(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.timeseries_groups(
            dimension="ADM1",
        )
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    def test_method_timeseries_groups_with_all_params(self, client: Cloudflare) -> None:
        netflows = client.radar.netflows.timeseries_groups(
            dimension="ADM1",
            agg_interval="1h",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            limit_per_group=10,
            location=["string"],
            name=["main_series"],
            normalization="PERCENTAGE",
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    def test_raw_response_timeseries_groups(self, client: Cloudflare) -> None:
        response = client.radar.netflows.with_raw_response.timeseries_groups(
            dimension="ADM1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = response.parse()
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    def test_streaming_response_timeseries_groups(self, client: Cloudflare) -> None:
        with client.radar.netflows.with_streaming_response.timeseries_groups(
            dimension="ADM1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = response.parse()
            assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncNetFlows:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_summary(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            netflows = await async_client.radar.netflows.summary()

        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    async def test_method_summary_with_all_params(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            netflows = await async_client.radar.netflows.summary(
                asn=["string"],
                continent=["string"],
                date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
                date_range=["7d"],
                date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
                format="JSON",
                geo_id=["string"],
                location=["string"],
                name=["main_series"],
            )

        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    async def test_raw_response_summary(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.radar.netflows.with_raw_response.summary()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = await response.parse()
        assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

    @parametrize
    async def test_streaming_response_summary(self, async_client: AsyncCloudflare) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.radar.netflows.with_streaming_response.summary() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                netflows = await response.parse()
                assert_matches_type(NetFlowsSummaryResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_summary_v2(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.summary_v2(
            dimension="ADM1",
        )
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    async def test_method_summary_v2_with_all_params(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.summary_v2(
            dimension="ADM1",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            limit_per_group=10,
            location=["string"],
            name=["main_series"],
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    async def test_raw_response_summary_v2(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.radar.netflows.with_raw_response.summary_v2(
            dimension="ADM1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = await response.parse()
        assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

    @parametrize
    async def test_streaming_response_summary_v2(self, async_client: AsyncCloudflare) -> None:
        async with async_client.radar.netflows.with_streaming_response.summary_v2(
            dimension="ADM1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = await response.parse()
            assert_matches_type(NetFlowsSummaryV2Response, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_timeseries(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.timeseries()
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    async def test_method_timeseries_with_all_params(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.timeseries(
            agg_interval="1h",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            location=["string"],
            name=["main_series"],
            normalization="MIN0_MAX",
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    async def test_raw_response_timeseries(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.radar.netflows.with_raw_response.timeseries()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = await response.parse()
        assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

    @parametrize
    async def test_streaming_response_timeseries(self, async_client: AsyncCloudflare) -> None:
        async with async_client.radar.netflows.with_streaming_response.timeseries() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = await response.parse()
            assert_matches_type(NetFlowsTimeseriesResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_timeseries_groups(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.timeseries_groups(
            dimension="ADM1",
        )
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    async def test_method_timeseries_groups_with_all_params(self, async_client: AsyncCloudflare) -> None:
        netflows = await async_client.radar.netflows.timeseries_groups(
            dimension="ADM1",
            agg_interval="1h",
            as_category=["ACCESS_ISP"],
            asn=["string"],
            continent=["string"],
            date_end=[parse_datetime("2019-12-27T18:11:19.117Z")],
            date_range=["7d"],
            date_start=[parse_datetime("2019-12-27T18:11:19.117Z")],
            format="JSON",
            geo_id=["string"],
            limit_per_group=10,
            location=["string"],
            name=["main_series"],
            normalization="PERCENTAGE",
            product=["HTTP"],
        )
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    async def test_raw_response_timeseries_groups(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.radar.netflows.with_raw_response.timeseries_groups(
            dimension="ADM1",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        netflows = await response.parse()
        assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

    @parametrize
    async def test_streaming_response_timeseries_groups(self, async_client: AsyncCloudflare) -> None:
        async with async_client.radar.netflows.with_streaming_response.timeseries_groups(
            dimension="ADM1",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            netflows = await response.parse()
            assert_matches_type(NetFlowsTimeseriesGroupsResponse, netflows, path=["response"])

        assert cast(Any, response.is_closed) is True
