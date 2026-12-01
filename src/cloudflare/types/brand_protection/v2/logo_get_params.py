# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["LogoGetParams"]


class LogoGetParams(TypedDict, total=False):
    account_id: Required[str]

    id: str
    """ID of a logo query.

    When set, `result` is that single query object instead of an array.
    """

    download: str
    """
    Set to `true` to include each logo image as base64 data in `image_data`, with
    its MIME type in `content_type`.
    """
