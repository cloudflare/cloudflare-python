# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Generic, TypeVar, Optional, cast
from typing_extensions import override

from ._models import BaseModel, GenericModel
from ._base_client import BasePage, PageInfo, BaseSyncPage, BaseAsyncPage

__all__ = [
    "V4PagePaginationResult",
    "V4PagePaginationResultInfo",
    "SyncV4PagePagination",
    "AsyncV4PagePagination",
    "V4PagePaginationArrayResultInfo",
    "SyncV4PagePaginationArray",
    "AsyncV4PagePaginationArray",
    "CursorPaginationResultInfo",
    "SyncCursorPagination",
    "AsyncCursorPagination",
    "CursorPaginationAfterResultInfo",
    "CursorPaginationAfterCursors",
    "SyncCursorPaginationAfter",
    "AsyncCursorPaginationAfter",
    "CursorLimitPaginationResultInfo",
    "SyncCursorLimitPagination",
    "AsyncCursorLimitPagination",
    "ContainersInstancesV1PaginationResult",
    "ContainersInstancesV1PaginationResultInfo",
    "SyncContainersInstancesV1Pagination",
    "AsyncContainersInstancesV1Pagination",
    "PageTokenPaginationResultInfo",
    "SyncPageTokenPagination",
    "AsyncPageTokenPagination",
    "SyncSinglePage",
    "AsyncSinglePage",
]

_T = TypeVar("_T")


class V4PagePaginationResult(GenericModel, Generic[_T]):
    items: Optional[List[_T]] = None


class V4PagePaginationResultInfo(BaseModel):
    page: Optional[int] = None

    per_page: Optional[int] = None


class SyncV4PagePagination(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: Optional[V4PagePaginationResult[_T]] = None
    result_info: Optional[V4PagePaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        items = None
        if self.result is not None:
            if self.result.items is not None:
                items = self.result.items
        if not items:
            return []
        return items

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class AsyncV4PagePagination(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: Optional[V4PagePaginationResult[_T]] = None
    result_info: Optional[V4PagePaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        items = None
        if self.result is not None:
            if self.result.items is not None:
                items = self.result.items
        if not items:
            return []
        return items

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class V4PagePaginationArrayResultInfo(BaseModel):
    page: Optional[int] = None

    per_page: Optional[int] = None


class SyncV4PagePaginationArray(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[V4PagePaginationArrayResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class AsyncV4PagePaginationArray(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[V4PagePaginationArrayResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class CursorPaginationResultInfo(BaseModel):
    count: Optional[int] = None

    cursor: Optional[str] = None

    next_cursor: Optional[str] = None

    per_page: Optional[int] = None


class SyncCursorPagination(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        cursor = None
        if self.result_info is not None:
            if self.result_info.cursor is not None:
                cursor = self.result_info.cursor
            elif self.result_info.next_cursor is not None:
                cursor = self.result_info.next_cursor
        if not cursor:
            return None

        return PageInfo(params={"cursor": cursor})


class AsyncCursorPagination(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        cursor = None
        if self.result_info is not None:
            if self.result_info.cursor is not None:
                cursor = self.result_info.cursor
            elif self.result_info.next_cursor is not None:
                cursor = self.result_info.next_cursor
        if not cursor:
            return None

        return PageInfo(params={"cursor": cursor})


class CursorPaginationAfterCursors(BaseModel):
    after: Optional[str] = None


class CursorPaginationAfterResultInfo(BaseModel):
    cursors: Optional[CursorPaginationAfterCursors] = None


class SyncCursorPaginationAfter(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorPaginationAfterResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        after = None
        if self.result_info is not None:
            if self.result_info.cursors is not None:
                if self.result_info.cursors.after is not None:
                    after = self.result_info.cursors.after
        if not after:
            return None

        return PageInfo(params={"cursor": after})


class AsyncCursorPaginationAfter(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorPaginationAfterResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        after = None
        if self.result_info is not None:
            if self.result_info.cursors is not None:
                if self.result_info.cursors.after is not None:
                    after = self.result_info.cursors.after
        if not after:
            return None

        return PageInfo(params={"cursor": after})


class CursorLimitPaginationResultInfo(BaseModel):
    count: Optional[int] = None

    cursor: Optional[str] = None

    per_page: Optional[int] = None


class SyncCursorLimitPagination(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorLimitPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        cursor = None
        if self.result_info is not None:
            if self.result_info.cursor is not None:
                cursor = self.result_info.cursor
            elif self.result_info.next_cursor is not None:
                cursor = self.result_info.next_cursor
        if not cursor:
            return None

        return PageInfo(params={"cursor": cursor})


class AsyncCursorLimitPagination(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[CursorLimitPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        cursor = None
        if self.result_info is not None:
            if self.result_info.cursor is not None:
                cursor = self.result_info.cursor
            elif self.result_info.next_cursor is not None:
                cursor = self.result_info.next_cursor
        if not cursor:
            return None

        return PageInfo(params={"cursor": cursor})


class ContainersInstancesV1PaginationResult(GenericModel, Generic[_T]):
    instances: Optional[List[_T]] = None


class ContainersInstancesV1PaginationResultInfo(BaseModel):
    next_page_token: Optional[str] = None

    page_token: Optional[str] = None

    per_page: Optional[int] = None


class SyncContainersInstancesV1Pagination(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: Optional[ContainersInstancesV1PaginationResult[_T]] = None
    result_info: Optional[ContainersInstancesV1PaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        instances = None
        if self.result is not None:
            if self.result.instances is not None:
                instances = self.result.instances
        if not instances:
            return []
        return instances

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_page_token = None
        if self.result_info is not None:
            if self.result_info.next_page_token is not None:
                next_page_token = self.result_info.next_page_token
        if not next_page_token:
            return None

        return PageInfo(params={"page_token": next_page_token})


class AsyncContainersInstancesV1Pagination(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: Optional[ContainersInstancesV1PaginationResult[_T]] = None
    result_info: Optional[ContainersInstancesV1PaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        instances = None
        if self.result is not None:
            if self.result.instances is not None:
                instances = self.result.instances
        if not instances:
            return []
        return instances

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_page_token = None
        if self.result_info is not None:
            if self.result_info.next_page_token is not None:
                next_page_token = self.result_info.next_page_token
        if not next_page_token:
            return None

        return PageInfo(params={"page_token": next_page_token})


class PageTokenPaginationResultInfo(BaseModel):
    next_page_token: Optional[str] = None

    page_token: Optional[str] = None

    per_page: Optional[int] = None


class SyncPageTokenPagination(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[PageTokenPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_page_token = None
        if self.result_info is not None:
            if self.result_info.next_page_token is not None:
                next_page_token = self.result_info.next_page_token
        if not next_page_token:
            return None

        return PageInfo(params={"page_token": next_page_token})


class AsyncPageTokenPagination(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]
    result_info: Optional[PageTokenPaginationResultInfo] = None

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_page_token = None
        if self.result_info is not None:
            if self.result_info.next_page_token is not None:
                next_page_token = self.result_info.next_page_token
        if not next_page_token:
            return None

        return PageInfo(params={"page_token": next_page_token})


class SyncSinglePage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> None:
        """
        This page represents a response that isn't actually paginated at the API level
        so there will never be a next page.
        """
        return None


class AsyncSinglePage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    result: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        result = self.result
        if not result:
            return []
        return result

    @override
    def next_page_info(self) -> None:
        """
        This page represents a response that isn't actually paginated at the API level
        so there will never be a next page.
        """
        return None
