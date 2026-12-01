# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, Optional, cast

import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from tests.utils import assert_matches_type
from cloudflare.types.browser_rendering import SnapshotCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSnapshot:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: Cloudflare) -> None:
        snapshot = client.browser_rendering.snapshot.create(
            account_id="account_id",
            url="url",
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Cloudflare) -> None:
        snapshot = client.browser_rendering.snapshot.create(
            account_id="account_id",
            url="url",
            browser="kitesurf",
            cache_ttl=0,
            action_timeout=120000,
            add_script_tag=[
                {
                    "id": "id",
                    "content": "content",
                    "type": "type",
                    "url": "https://example.com",
                }
            ],
            add_style_tag=[
                {
                    "content": "content",
                    "url": "https://example.com",
                }
            ],
            allow_request_pattern=["string"],
            allow_resource_types=["document"],
            authenticate={
                "password": "x",
                "username": "x",
            },
            best_attempt=True,
            cookies=[
                {
                    "name": "name",
                    "value": "value",
                    "domain": "domain",
                    "expires": 0,
                    "http_only": True,
                    "partition_key": "partitionKey",
                    "path": "path",
                    "priority": "Low",
                    "same_party": True,
                    "same_site": "Strict",
                    "secure": True,
                    "source_port": 0,
                    "source_scheme": "Unset",
                    "url": "url",
                }
            ],
            custom_ai=[
                {
                    "model": "model",
                    "authorization": "authorization",
                }
            ],
            elements=[{"selector": "selector"}],
            emulate_media_type="emulateMediaType",
            exclude_external_links=True,
            formats=["content"],
            goto_options={
                "referer": "referer",
                "referrer_policy": "referrerPolicy",
                "timeout": 60000,
                "wait_until": "load",
            },
            html="html",
            interesting_only=True,
            pdf_options={
                "display_header_footer": True,
                "footer_template": "footerTemplate",
                "format": "letter",
                "header_template": "headerTemplate",
                "height": "string",
                "landscape": True,
                "margin": {
                    "bottom": "string",
                    "left": "string",
                    "right": "string",
                    "top": "string",
                },
                "omit_background": True,
                "outline": True,
                "page_ranges": "pageRanges",
                "prefer_css_page_size": True,
                "print_background": True,
                "scale": 0.1,
                "tagged": True,
                "timeout": 0,
                "width": "string",
            },
            prompt="prompt",
            reject_request_pattern=["string"],
            reject_resource_types=["document"],
            response_format={
                "type": "type",
                "json_schema": {"foo": "bar"},
            },
            root="root",
            screenshot_options={
                "capture_beyond_viewport": True,
                "clip": {
                    "height": 0,
                    "width": 0,
                    "x": 0,
                    "y": 0,
                    "scale": 0,
                },
                "from_surface": True,
                "full_page": True,
                "omit_background": True,
                "optimize_for_speed": True,
                "quality": 0,
                "type": "png",
            },
            scroll_page=True,
            selector="selector",
            set_extra_http_headers={"foo": "string"},
            set_java_script_enabled=True,
            user_agent="userAgent",
            viewport={
                "height": 0,
                "width": 0,
                "device_scale_factor": 0,
                "has_touch": True,
                "is_landscape": True,
                "is_mobile": True,
            },
            visible_links_only=True,
            wait_for_selector={
                "selector": "selector",
                "hidden": True,
                "timeout": 120000,
                "visible": True,
            },
            wait_for_timeout=120000,
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: Cloudflare) -> None:
        response = client.browser_rendering.snapshot.with_raw_response.create(
            account_id="account_id",
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        snapshot = response.parse()
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: Cloudflare) -> None:
        with client.browser_rendering.snapshot.with_streaming_response.create(
            account_id="account_id",
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            snapshot = response.parse()
            assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_overload_1(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.browser_rendering.snapshot.with_raw_response.create(
                account_id="",
                url="url",
            )

    @parametrize
    def test_method_create_overload_2(self, client: Cloudflare) -> None:
        snapshot = client.browser_rendering.snapshot.create(
            account_id="account_id",
            html="html",
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Cloudflare) -> None:
        snapshot = client.browser_rendering.snapshot.create(
            account_id="account_id",
            html="html",
            browser="kitesurf",
            cache_ttl=0,
            action_timeout=120000,
            add_script_tag=[
                {
                    "id": "id",
                    "content": "content",
                    "type": "type",
                    "url": "https://example.com",
                }
            ],
            add_style_tag=[
                {
                    "content": "content",
                    "url": "https://example.com",
                }
            ],
            allow_request_pattern=["string"],
            allow_resource_types=["document"],
            authenticate={
                "password": "x",
                "username": "x",
            },
            best_attempt=True,
            cookies=[
                {
                    "name": "name",
                    "value": "value",
                    "domain": "domain",
                    "expires": 0,
                    "http_only": True,
                    "partition_key": "partitionKey",
                    "path": "path",
                    "priority": "Low",
                    "same_party": True,
                    "same_site": "Strict",
                    "secure": True,
                    "source_port": 0,
                    "source_scheme": "Unset",
                    "url": "url",
                }
            ],
            custom_ai=[
                {
                    "model": "model",
                    "authorization": "authorization",
                }
            ],
            elements=[{"selector": "selector"}],
            emulate_media_type="emulateMediaType",
            exclude_external_links=True,
            formats=["content"],
            goto_options={
                "referer": "referer",
                "referrer_policy": "referrerPolicy",
                "timeout": 60000,
                "wait_until": "load",
            },
            interesting_only=True,
            pdf_options={
                "display_header_footer": True,
                "footer_template": "footerTemplate",
                "format": "letter",
                "header_template": "headerTemplate",
                "height": "string",
                "landscape": True,
                "margin": {
                    "bottom": "string",
                    "left": "string",
                    "right": "string",
                    "top": "string",
                },
                "omit_background": True,
                "outline": True,
                "page_ranges": "pageRanges",
                "prefer_css_page_size": True,
                "print_background": True,
                "scale": 0.1,
                "tagged": True,
                "timeout": 0,
                "width": "string",
            },
            prompt="prompt",
            reject_request_pattern=["string"],
            reject_resource_types=["document"],
            response_format={
                "type": "type",
                "json_schema": {"foo": "bar"},
            },
            root="root",
            screenshot_options={
                "capture_beyond_viewport": True,
                "clip": {
                    "height": 0,
                    "width": 0,
                    "x": 0,
                    "y": 0,
                    "scale": 0,
                },
                "from_surface": True,
                "full_page": True,
                "omit_background": True,
                "optimize_for_speed": True,
                "quality": 0,
                "type": "png",
            },
            scroll_page=True,
            selector="selector",
            set_extra_http_headers={"foo": "string"},
            set_java_script_enabled=True,
            url="url",
            user_agent="userAgent",
            viewport={
                "height": 0,
                "width": 0,
                "device_scale_factor": 0,
                "has_touch": True,
                "is_landscape": True,
                "is_mobile": True,
            },
            visible_links_only=True,
            wait_for_selector={
                "selector": "selector",
                "hidden": True,
                "timeout": 120000,
                "visible": True,
            },
            wait_for_timeout=120000,
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: Cloudflare) -> None:
        response = client.browser_rendering.snapshot.with_raw_response.create(
            account_id="account_id",
            html="html",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        snapshot = response.parse()
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: Cloudflare) -> None:
        with client.browser_rendering.snapshot.with_streaming_response.create(
            account_id="account_id",
            html="html",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            snapshot = response.parse()
            assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create_overload_2(self, client: Cloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.browser_rendering.snapshot.with_raw_response.create(
                account_id="",
                html="html",
            )


class TestAsyncSnapshot:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        snapshot = await async_client.browser_rendering.snapshot.create(
            account_id="account_id",
            url="url",
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncCloudflare) -> None:
        snapshot = await async_client.browser_rendering.snapshot.create(
            account_id="account_id",
            url="url",
            browser="kitesurf",
            cache_ttl=0,
            action_timeout=120000,
            add_script_tag=[
                {
                    "id": "id",
                    "content": "content",
                    "type": "type",
                    "url": "https://example.com",
                }
            ],
            add_style_tag=[
                {
                    "content": "content",
                    "url": "https://example.com",
                }
            ],
            allow_request_pattern=["string"],
            allow_resource_types=["document"],
            authenticate={
                "password": "x",
                "username": "x",
            },
            best_attempt=True,
            cookies=[
                {
                    "name": "name",
                    "value": "value",
                    "domain": "domain",
                    "expires": 0,
                    "http_only": True,
                    "partition_key": "partitionKey",
                    "path": "path",
                    "priority": "Low",
                    "same_party": True,
                    "same_site": "Strict",
                    "secure": True,
                    "source_port": 0,
                    "source_scheme": "Unset",
                    "url": "url",
                }
            ],
            custom_ai=[
                {
                    "model": "model",
                    "authorization": "authorization",
                }
            ],
            elements=[{"selector": "selector"}],
            emulate_media_type="emulateMediaType",
            exclude_external_links=True,
            formats=["content"],
            goto_options={
                "referer": "referer",
                "referrer_policy": "referrerPolicy",
                "timeout": 60000,
                "wait_until": "load",
            },
            html="html",
            interesting_only=True,
            pdf_options={
                "display_header_footer": True,
                "footer_template": "footerTemplate",
                "format": "letter",
                "header_template": "headerTemplate",
                "height": "string",
                "landscape": True,
                "margin": {
                    "bottom": "string",
                    "left": "string",
                    "right": "string",
                    "top": "string",
                },
                "omit_background": True,
                "outline": True,
                "page_ranges": "pageRanges",
                "prefer_css_page_size": True,
                "print_background": True,
                "scale": 0.1,
                "tagged": True,
                "timeout": 0,
                "width": "string",
            },
            prompt="prompt",
            reject_request_pattern=["string"],
            reject_resource_types=["document"],
            response_format={
                "type": "type",
                "json_schema": {"foo": "bar"},
            },
            root="root",
            screenshot_options={
                "capture_beyond_viewport": True,
                "clip": {
                    "height": 0,
                    "width": 0,
                    "x": 0,
                    "y": 0,
                    "scale": 0,
                },
                "from_surface": True,
                "full_page": True,
                "omit_background": True,
                "optimize_for_speed": True,
                "quality": 0,
                "type": "png",
            },
            scroll_page=True,
            selector="selector",
            set_extra_http_headers={"foo": "string"},
            set_java_script_enabled=True,
            user_agent="userAgent",
            viewport={
                "height": 0,
                "width": 0,
                "device_scale_factor": 0,
                "has_touch": True,
                "is_landscape": True,
                "is_mobile": True,
            },
            visible_links_only=True,
            wait_for_selector={
                "selector": "selector",
                "hidden": True,
                "timeout": 120000,
                "visible": True,
            },
            wait_for_timeout=120000,
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.browser_rendering.snapshot.with_raw_response.create(
            account_id="account_id",
            url="url",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        snapshot = await response.parse()
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        async with async_client.browser_rendering.snapshot.with_streaming_response.create(
            account_id="account_id",
            url="url",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            snapshot = await response.parse()
            assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_overload_1(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.browser_rendering.snapshot.with_raw_response.create(
                account_id="",
                url="url",
            )

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        snapshot = await async_client.browser_rendering.snapshot.create(
            account_id="account_id",
            html="html",
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncCloudflare) -> None:
        snapshot = await async_client.browser_rendering.snapshot.create(
            account_id="account_id",
            html="html",
            browser="kitesurf",
            cache_ttl=0,
            action_timeout=120000,
            add_script_tag=[
                {
                    "id": "id",
                    "content": "content",
                    "type": "type",
                    "url": "https://example.com",
                }
            ],
            add_style_tag=[
                {
                    "content": "content",
                    "url": "https://example.com",
                }
            ],
            allow_request_pattern=["string"],
            allow_resource_types=["document"],
            authenticate={
                "password": "x",
                "username": "x",
            },
            best_attempt=True,
            cookies=[
                {
                    "name": "name",
                    "value": "value",
                    "domain": "domain",
                    "expires": 0,
                    "http_only": True,
                    "partition_key": "partitionKey",
                    "path": "path",
                    "priority": "Low",
                    "same_party": True,
                    "same_site": "Strict",
                    "secure": True,
                    "source_port": 0,
                    "source_scheme": "Unset",
                    "url": "url",
                }
            ],
            custom_ai=[
                {
                    "model": "model",
                    "authorization": "authorization",
                }
            ],
            elements=[{"selector": "selector"}],
            emulate_media_type="emulateMediaType",
            exclude_external_links=True,
            formats=["content"],
            goto_options={
                "referer": "referer",
                "referrer_policy": "referrerPolicy",
                "timeout": 60000,
                "wait_until": "load",
            },
            interesting_only=True,
            pdf_options={
                "display_header_footer": True,
                "footer_template": "footerTemplate",
                "format": "letter",
                "header_template": "headerTemplate",
                "height": "string",
                "landscape": True,
                "margin": {
                    "bottom": "string",
                    "left": "string",
                    "right": "string",
                    "top": "string",
                },
                "omit_background": True,
                "outline": True,
                "page_ranges": "pageRanges",
                "prefer_css_page_size": True,
                "print_background": True,
                "scale": 0.1,
                "tagged": True,
                "timeout": 0,
                "width": "string",
            },
            prompt="prompt",
            reject_request_pattern=["string"],
            reject_resource_types=["document"],
            response_format={
                "type": "type",
                "json_schema": {"foo": "bar"},
            },
            root="root",
            screenshot_options={
                "capture_beyond_viewport": True,
                "clip": {
                    "height": 0,
                    "width": 0,
                    "x": 0,
                    "y": 0,
                    "scale": 0,
                },
                "from_surface": True,
                "full_page": True,
                "omit_background": True,
                "optimize_for_speed": True,
                "quality": 0,
                "type": "png",
            },
            scroll_page=True,
            selector="selector",
            set_extra_http_headers={"foo": "string"},
            set_java_script_enabled=True,
            url="url",
            user_agent="userAgent",
            viewport={
                "height": 0,
                "width": 0,
                "device_scale_factor": 0,
                "has_touch": True,
                "is_landscape": True,
                "is_mobile": True,
            },
            visible_links_only=True,
            wait_for_selector={
                "selector": "selector",
                "hidden": True,
                "timeout": 120000,
                "visible": True,
            },
            wait_for_timeout=120000,
        )
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        response = await async_client.browser_rendering.snapshot.with_raw_response.create(
            account_id="account_id",
            html="html",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        snapshot = await response.parse()
        assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        async with async_client.browser_rendering.snapshot.with_streaming_response.create(
            account_id="account_id",
            html="html",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            snapshot = await response.parse()
            assert_matches_type(Optional[SnapshotCreateResponse], snapshot, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create_overload_2(self, async_client: AsyncCloudflare) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.browser_rendering.snapshot.with_raw_response.create(
                account_id="",
                html="html",
            )
