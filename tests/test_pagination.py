from __future__ import annotations

import httpx
import pytest

from cloudflare import Cloudflare, AsyncCloudflare
from cloudflare.pagination import (
    AsyncCursorPagination,
    CursorPaginationResultInfo,
    SyncCursorPagination,
)


def test_cursor_pagination_supports_next_cursor() -> None:
    page = SyncCursorPagination(
        result=[],
        result_info=CursorPaginationResultInfo(count=1, per_page=1, next_cursor="next-tok"),
    )
    next_info = page.next_page_info()
    assert next_info is not None
    assert next_info.params == {"cursor": "next-tok"}


@pytest.mark.asyncio
async def test_async_cursor_pagination_supports_next_cursor() -> None:
    page = AsyncCursorPagination(
        result=[],
        result_info=CursorPaginationResultInfo(count=1, per_page=1, next_cursor="async-tok"),
    )
    next_info = page.next_page_info()
    assert next_info is not None
    assert next_info.params == {"cursor": "async-tok"}


def test_email_sending_suppressions_iterates_next_cursor() -> None:
    seen: list[str | None] = []

    def respond(request: httpx.Request) -> httpx.Response:
        cursor = request.url.params.get("cursor")
        seen.append(cursor)
        index = 2 if cursor == "second" else 1
        return httpx.Response(
            200,
            json={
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
                    "next_cursor": "second" if index == 1 else None,
                },
            },
        )

    with Cloudflare(
        api_token="fake-local-token",
        base_url="http://mock.invalid",
        http_client=httpx.Client(transport=httpx.MockTransport(respond)),
    ) as client:
        rows = list(client.email_sending.suppressions.list(account_id="fixture", per_page=1))

    assert seen == [None, "second"]
    assert [row.email for row in rows] == ["recipient1@example.com", "recipient2@example.com"]
