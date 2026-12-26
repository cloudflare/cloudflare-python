from __future__ import annotations

import httpx
import pytest

from cloudflare import Cloudflare, AsyncCloudflare


def _page(cursor_key: str, cursor: str | None) -> dict[str, object]:
    index = 2 if cursor == "second" else 1
    return {
        "success": True,
        "errors": [],
        "messages": [],
        "result": [
            {
                "id": f"00000000-0000-0000-0000-{index:012}",
                "email": f"recipient{index}@example.com",
                "created_at": "2020-01-01T00:00:00Z",
                "expires_at": None,
                "note": None,
                "reason": "manual",
                "read_only": False,
                "scope": {"type": "account"},
            }
        ],
        "result_info": {
            "count": 1,
            "per_page": 1,
            cursor_key: "second" if index == 1 else None,
        },
    }


def test_suppressions_list_follows_next_cursor() -> None:
    seen: list[str | None] = []

    def respond(request: httpx.Request) -> httpx.Response:
        cursor = request.url.params.get("cursor")
        seen.append(cursor)
        return httpx.Response(200, json=_page("next_cursor", cursor))

    with Cloudflare(
        api_token="fake-local-token",
        base_url="http://mock.invalid",
        http_client=httpx.Client(transport=httpx.MockTransport(respond)),
    ) as client:
        rows = list(client.email_sending.suppressions.list(account_id="fixture", per_page=1))

    assert seen == [None, "second"]
    assert [row.email for row in rows] == ["recipient1@example.com", "recipient2@example.com"]


@pytest.mark.asyncio
async def test_async_suppressions_list_follows_next_cursor() -> None:
    seen: list[str | None] = []

    async def respond(request: httpx.Request) -> httpx.Response:
        cursor = request.url.params.get("cursor")
        seen.append(cursor)
        return httpx.Response(200, json=_page("next_cursor", cursor))

    async with AsyncCloudflare(
        api_token="fake-local-token",
        base_url="http://mock.invalid",
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(respond)),
    ) as client:
        rows = [row async for row in client.email_sending.suppressions.list(account_id="fixture", per_page=1)]

    assert seen == [None, "second"]
    assert [row.email for row in rows] == ["recipient1@example.com", "recipient2@example.com"]
