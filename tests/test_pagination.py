from typing import Any, Dict, Optional

import pytest

from cloudflare.pagination import (
    SyncCursorPagination,
    AsyncCursorPagination,
    CursorPaginationResultInfo,
)


@pytest.mark.parametrize(
    "result_info,expected",
    [
        ({"cursor": "second"}, "second"),
        ({"next_cursor": "second"}, "second"),
        ({"cursor": "second", "next_cursor": "ignored"}, "second"),
        ({"cursor": None, "next_cursor": "second"}, "second"),
        ({"cursor": None, "next_cursor": None}, None),
        ({}, None),
    ],
)
def test_sync_cursor_pagination_next_page_info(result_info: Dict[str, Any], expected: Optional[str]) -> None:
    page = SyncCursorPagination[str](result=[], result_info=CursorPaginationResultInfo(**result_info))

    next_page = page.next_page_info()

    if expected is None:
        assert next_page is None
    else:
        assert next_page is not None
        assert next_page.params == {"cursor": expected}


@pytest.mark.parametrize(
    "result_info,expected",
    [
        ({"cursor": "second"}, "second"),
        ({"next_cursor": "second"}, "second"),
        ({"cursor": "second", "next_cursor": "ignored"}, "second"),
        ({"cursor": None, "next_cursor": "second"}, "second"),
        ({"cursor": None, "next_cursor": None}, None),
        ({}, None),
    ],
)
def test_async_cursor_pagination_next_page_info(result_info: Dict[str, Any], expected: Optional[str]) -> None:
    page = AsyncCursorPagination[str](result=[], result_info=CursorPaginationResultInfo(**result_info))

    next_page = page.next_page_info()

    if expected is None:
        assert next_page is None
    else:
        assert next_page is not None
        assert next_page.params == {"cursor": expected}


def test_cursor_pagination_without_result_info() -> None:
    assert SyncCursorPagination[str](result=[]).next_page_info() is None
    assert AsyncCursorPagination[str](result=[]).next_page_info() is None
