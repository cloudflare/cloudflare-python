# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["SnapshotCreateResponse", "AccessibilityTree", "Scrape", "ScrapeResult", "ScrapeResultAttribute"]


class AccessibilityTree(BaseModel):
    """Accessibility tree node"""

    role: str

    autocomplete: Optional[str] = None

    checked: Union[bool, Literal["mixed"], None] = None

    children: Optional[List[object]] = None

    description: Optional[str] = None

    disabled: Optional[bool] = None

    expanded: Optional[bool] = None

    focused: Optional[bool] = None

    haspopup: Optional[str] = None

    invalid: Optional[str] = None

    keyshortcuts: Optional[str] = None

    level: Optional[float] = None

    modal: Optional[bool] = None

    multiline: Optional[bool] = None

    multiselectable: Optional[bool] = None

    name: Optional[str] = None

    orientation: Optional[str] = None

    pressed: Union[bool, Literal["mixed"], None] = None

    readonly: Optional[bool] = None

    required: Optional[bool] = None

    roledescription: Optional[str] = None

    selected: Optional[bool] = None

    value: Union[str, float, None] = None

    valuemax: Optional[float] = None

    valuemin: Optional[float] = None

    valuetext: Optional[str] = None


class ScrapeResultAttribute(BaseModel):
    name: str

    value: str


class ScrapeResult(BaseModel):
    attributes: List[ScrapeResultAttribute]

    html: str

    left: float

    top: float

    height: Optional[float] = None

    text: Optional[str] = None

    width: Optional[float] = None


class Scrape(BaseModel):
    results: List[ScrapeResult]

    selector: str


class SnapshotCreateResponse(BaseModel):
    accessibility_tree: Optional[AccessibilityTree] = FieldInfo(alias="accessibilityTree", default=None)
    """Accessibility tree node"""

    content: Optional[str] = None
    """HTML content."""

    json_: Union[Optional[Dict[str, object]], Optional[List[Optional[object]]], None] = FieldInfo(
        alias="json", default=None
    )
    """Data extracted from the page HTML by the requested prompt."""

    links: Optional[List[str]] = None
    """Links found on the page."""

    markdown: Optional[str] = None
    """Markdown content.

    Prefixed with YAML frontmatter (e.g. `title`) when the page provides that
    metadata.
    """

    pdf: Optional[str] = None
    """Base64 encoded PDF."""

    scrape: Optional[List[Scrape]] = None
    """Elements matched by the requested selectors."""

    screenshot: Optional[str] = None
    """Base64 encoded image."""
