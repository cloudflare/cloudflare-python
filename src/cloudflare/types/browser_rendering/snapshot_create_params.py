# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = [
    "SnapshotCreateParams",
    "Variant0",
    "Variant0AddScriptTag",
    "Variant0AddStyleTag",
    "Variant0Authenticate",
    "Variant0Cookie",
    "Variant0CustomAI",
    "Variant0Element",
    "Variant0GotoOptions",
    "Variant0PDFOptions",
    "Variant0PDFOptionsMargin",
    "Variant0ResponseFormat",
    "Variant0ScreenshotOptions",
    "Variant0ScreenshotOptionsClip",
    "Variant0Viewport",
    "Variant0WaitForSelector",
    "Variant1",
    "Variant1AddScriptTag",
    "Variant1AddStyleTag",
    "Variant1Authenticate",
    "Variant1Cookie",
    "Variant1CustomAI",
    "Variant1Element",
    "Variant1GotoOptions",
    "Variant1PDFOptions",
    "Variant1PDFOptionsMargin",
    "Variant1ResponseFormat",
    "Variant1ScreenshotOptions",
    "Variant1ScreenshotOptionsClip",
    "Variant1Viewport",
    "Variant1WaitForSelector",
]


class Variant0(TypedDict, total=False):
    account_id: Required[str]
    """Account ID."""

    url: Required[str]

    browser: Literal["kitesurf"]
    """Rendering backend. Set to `kitesurf` to use Kitesurf (beta)."""

    cache_ttl: Annotated[float, PropertyInfo(alias="cacheTTL")]
    """Cache TTL default is 5s. Set to 0 to disable."""

    action_timeout: Annotated[float, PropertyInfo(alias="actionTimeout")]
    """
    The maximum duration allowed for the browser action to complete after the page
    has loaded (such as taking screenshots, extracting content, or generating PDFs).
    If this time limit is exceeded, the action stops and returns a timeout error.
    """

    add_script_tag: Annotated[Iterable[Variant0AddScriptTag], PropertyInfo(alias="addScriptTag")]
    """Adds a script element into the page with the desired URL or content."""

    add_style_tag: Annotated[Iterable[Variant0AddStyleTag], PropertyInfo(alias="addStyleTag")]
    """
    Adds a `<link rel="stylesheet">` tag into the page with the desired URL or a
    `<style type="text/css">` tag with the content.
    """

    allow_request_pattern: Annotated[SequenceNotStr[str], PropertyInfo(alias="allowRequestPattern")]
    """Only allow requests that match the provided regex patterns, eg.

    '/^.\\**\\..(css)'. Reject rules are applied first.
    """

    allow_resource_types: Annotated[
        List[
            Literal[
                "document",
                "stylesheet",
                "image",
                "media",
                "font",
                "script",
                "texttrack",
                "xhr",
                "fetch",
                "prefetch",
                "eventsource",
                "websocket",
                "manifest",
                "signedexchange",
                "ping",
                "cspviolationreport",
                "preflight",
                "other",
            ]
        ],
        PropertyInfo(alias="allowResourceTypes"),
    ]
    """Only allow requests that match the provided resource types, eg.

    'image' or 'script'. Reject rules are applied first.
    """

    authenticate: Variant0Authenticate
    """Provide credentials for HTTP authentication."""

    best_attempt: Annotated[bool, PropertyInfo(alias="bestAttempt")]
    """Attempt to proceed when 'awaited' events fail or timeout."""

    cookies: Iterable[Variant0Cookie]
    """Check [options](https://pptr.dev/api/puppeteer.page.setcookie)."""

    custom_ai: Iterable[Variant0CustomAI]
    """Optional list of custom AI models to use for the request.

    The models will be tried in the order provided, and in case a model returns an
    error, the next one will be used as fallback.
    """

    elements: Iterable[Variant0Element]

    emulate_media_type: Annotated[str, PropertyInfo(alias="emulateMediaType")]

    exclude_external_links: Annotated[bool, PropertyInfo(alias="excludeExternalLinks")]

    formats: List[Literal["content", "screenshot", "markdown", "accessibilityTree", "pdf", "links", "scrape", "json"]]

    goto_options: Annotated[Variant0GotoOptions, PropertyInfo(alias="gotoOptions")]
    """Check [options](https://pptr.dev/api/puppeteer.gotooptions)."""

    html: str

    interesting_only: Annotated[bool, PropertyInfo(alias="interestingOnly")]

    pdf_options: Annotated[Variant0PDFOptions, PropertyInfo(alias="pdfOptions")]
    """Check [options](https://pptr.dev/api/puppeteer.pdfoptions)."""

    prompt: str

    reject_request_pattern: Annotated[SequenceNotStr[str], PropertyInfo(alias="rejectRequestPattern")]
    """Block undesired requests that match the provided regex patterns, eg.

    '/^.\\**\\..(css)'.
    """

    reject_resource_types: Annotated[
        List[
            Literal[
                "document",
                "stylesheet",
                "image",
                "media",
                "font",
                "script",
                "texttrack",
                "xhr",
                "fetch",
                "prefetch",
                "eventsource",
                "websocket",
                "manifest",
                "signedexchange",
                "ping",
                "cspviolationreport",
                "preflight",
                "other",
            ]
        ],
        PropertyInfo(alias="rejectResourceTypes"),
    ]
    """Block undesired requests that match the provided resource types, eg.

    'image' or 'script'.
    """

    response_format: Variant0ResponseFormat

    root: str

    screenshot_options: Annotated[Variant0ScreenshotOptions, PropertyInfo(alias="screenshotOptions")]

    scroll_page: Annotated[bool, PropertyInfo(alias="scrollPage")]

    selector: str

    set_extra_http_headers: Annotated[Dict[str, str], PropertyInfo(alias="setExtraHTTPHeaders")]

    set_java_script_enabled: Annotated[bool, PropertyInfo(alias="setJavaScriptEnabled")]

    user_agent: Annotated[str, PropertyInfo(alias="userAgent")]

    viewport: Variant0Viewport
    """Check [options](https://pptr.dev/api/puppeteer.page.setviewport)."""

    visible_links_only: Annotated[bool, PropertyInfo(alias="visibleLinksOnly")]

    wait_for_selector: Annotated[Variant0WaitForSelector, PropertyInfo(alias="waitForSelector")]
    """Wait for the selector to appear in page.

    Check [options](https://pptr.dev/api/puppeteer.page.waitforselector).
    """

    wait_for_timeout: Annotated[float, PropertyInfo(alias="waitForTimeout")]
    """Waits for a specified timeout before continuing."""


class Variant0AddScriptTag(TypedDict, total=False):
    id: str

    content: str

    type: str

    url: str


class Variant0AddStyleTag(TypedDict, total=False):
    content: str

    url: str


class Variant0Authenticate(TypedDict, total=False):
    """Provide credentials for HTTP authentication."""

    password: Required[str]

    username: Required[str]


class Variant0Cookie(TypedDict, total=False):
    name: Required[str]
    """Cookie name."""

    value: Required[str]

    domain: str

    expires: float

    http_only: Annotated[bool, PropertyInfo(alias="httpOnly")]

    partition_key: Annotated[str, PropertyInfo(alias="partitionKey")]

    path: str

    priority: Literal["Low", "Medium", "High"]

    same_party: Annotated[bool, PropertyInfo(alias="sameParty")]

    same_site: Annotated[Literal["Strict", "Lax", "None"], PropertyInfo(alias="sameSite")]

    secure: bool

    source_port: Annotated[float, PropertyInfo(alias="sourcePort")]

    source_scheme: Annotated[Literal["Unset", "NonSecure", "Secure"], PropertyInfo(alias="sourceScheme")]

    url: str


class Variant0CustomAI(TypedDict, total=False):
    model: Required[str]
    """AI model to use for the request.

    Must be formed as `<provider>/<model_name>`, e.g.
    `workers-ai/@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
    """

    authorization: str
    """Authorization token for the AI model: `Bearer <token>`.

    Not needed for workers-ai models.
    """


class Variant0Element(TypedDict, total=False):
    selector: Required[str]


class Variant0GotoOptions(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.gotooptions)."""

    referer: str

    referrer_policy: Annotated[str, PropertyInfo(alias="referrerPolicy")]

    timeout: float

    wait_until: Annotated[
        Union[
            Literal["load", "domcontentloaded", "networkidle0", "networkidle2"],
            List[Literal["load", "domcontentloaded", "networkidle0", "networkidle2"]],
        ],
        PropertyInfo(alias="waitUntil"),
    ]


class Variant0PDFOptionsMargin(TypedDict, total=False):
    """Set the PDF margins. Useful when setting header and footer."""

    bottom: Union[str, float]

    left: Union[str, float]

    right: Union[str, float]

    top: Union[str, float]


class Variant0PDFOptions(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.pdfoptions)."""

    display_header_footer: Annotated[bool, PropertyInfo(alias="displayHeaderFooter")]
    """Whether to show the header and footer."""

    footer_template: Annotated[str, PropertyInfo(alias="footerTemplate")]
    """HTML template for the print footer."""

    format: Literal["letter", "legal", "tabloid", "ledger", "a0", "a1", "a2", "a3", "a4", "a5", "a6"]
    """Paper format. Takes priority over width and height if set."""

    header_template: Annotated[str, PropertyInfo(alias="headerTemplate")]
    """HTML template for the print header."""

    height: Union[str, float]
    """Sets the height of paper. Can be a number or string with unit."""

    landscape: bool
    """Whether to print in landscape orientation."""

    margin: Variant0PDFOptionsMargin
    """Set the PDF margins. Useful when setting header and footer."""

    omit_background: Annotated[bool, PropertyInfo(alias="omitBackground")]
    """Hides default white background and allows generating pdfs with transparency."""

    outline: bool
    """Generate document outline."""

    page_ranges: Annotated[str, PropertyInfo(alias="pageRanges")]
    """Paper ranges to print, e.g. '1-5, 8, 11-13'."""

    prefer_css_page_size: Annotated[bool, PropertyInfo(alias="preferCSSPageSize")]
    """Give CSS @page size priority over other size declarations."""

    print_background: Annotated[bool, PropertyInfo(alias="printBackground")]
    """Set to true to print background graphics."""

    scale: float
    """Scales the rendering of the web page. Amount must be between 0.1 and 2."""

    tagged: bool
    """Generate tagged (accessible) PDF."""

    timeout: float
    """Timeout in milliseconds."""

    width: Union[str, float]
    """Sets the width of paper. Can be a number or string with unit."""


class Variant0ResponseFormat(TypedDict, total=False):
    type: Required[str]

    json_schema: Optional[Dict[str, object]]
    """Schema for the response format.

    More information here: https://developers.cloudflare.com/workers-ai/json-mode/
    """


class Variant0ScreenshotOptionsClip(TypedDict, total=False):
    height: Required[float]

    width: Required[float]

    x: Required[float]

    y: Required[float]

    scale: float


class Variant0ScreenshotOptions(TypedDict, total=False):
    capture_beyond_viewport: Annotated[bool, PropertyInfo(alias="captureBeyondViewport")]

    clip: Variant0ScreenshotOptionsClip

    from_surface: Annotated[bool, PropertyInfo(alias="fromSurface")]

    full_page: Annotated[bool, PropertyInfo(alias="fullPage")]

    omit_background: Annotated[bool, PropertyInfo(alias="omitBackground")]

    optimize_for_speed: Annotated[bool, PropertyInfo(alias="optimizeForSpeed")]

    quality: float

    type: Literal["png", "jpeg", "webp"]


class Variant0Viewport(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.page.setviewport)."""

    height: Required[float]

    width: Required[float]

    device_scale_factor: Annotated[float, PropertyInfo(alias="deviceScaleFactor")]

    has_touch: Annotated[bool, PropertyInfo(alias="hasTouch")]

    is_landscape: Annotated[bool, PropertyInfo(alias="isLandscape")]

    is_mobile: Annotated[bool, PropertyInfo(alias="isMobile")]


class Variant0WaitForSelector(TypedDict, total=False):
    """Wait for the selector to appear in page.

    Check [options](https://pptr.dev/api/puppeteer.page.waitforselector).
    """

    selector: Required[str]

    hidden: Literal[True]

    timeout: float

    visible: Literal[True]


class Variant1(TypedDict, total=False):
    account_id: Required[str]
    """Account ID."""

    html: Required[str]

    browser: Literal["kitesurf"]
    """Rendering backend. Set to `kitesurf` to use Kitesurf (beta)."""

    cache_ttl: Annotated[float, PropertyInfo(alias="cacheTTL")]
    """Cache TTL default is 5s. Set to 0 to disable."""

    action_timeout: Annotated[float, PropertyInfo(alias="actionTimeout")]
    """
    The maximum duration allowed for the browser action to complete after the page
    has loaded (such as taking screenshots, extracting content, or generating PDFs).
    If this time limit is exceeded, the action stops and returns a timeout error.
    """

    add_script_tag: Annotated[Iterable[Variant1AddScriptTag], PropertyInfo(alias="addScriptTag")]
    """Adds a script element into the page with the desired URL or content."""

    add_style_tag: Annotated[Iterable[Variant1AddStyleTag], PropertyInfo(alias="addStyleTag")]
    """
    Adds a `<link rel="stylesheet">` tag into the page with the desired URL or a
    `<style type="text/css">` tag with the content.
    """

    allow_request_pattern: Annotated[SequenceNotStr[str], PropertyInfo(alias="allowRequestPattern")]
    """Only allow requests that match the provided regex patterns, eg.

    '/^.\\**\\..(css)'. Reject rules are applied first.
    """

    allow_resource_types: Annotated[
        List[
            Literal[
                "document",
                "stylesheet",
                "image",
                "media",
                "font",
                "script",
                "texttrack",
                "xhr",
                "fetch",
                "prefetch",
                "eventsource",
                "websocket",
                "manifest",
                "signedexchange",
                "ping",
                "cspviolationreport",
                "preflight",
                "other",
            ]
        ],
        PropertyInfo(alias="allowResourceTypes"),
    ]
    """Only allow requests that match the provided resource types, eg.

    'image' or 'script'. Reject rules are applied first.
    """

    authenticate: Variant1Authenticate
    """Provide credentials for HTTP authentication."""

    best_attempt: Annotated[bool, PropertyInfo(alias="bestAttempt")]
    """Attempt to proceed when 'awaited' events fail or timeout."""

    cookies: Iterable[Variant1Cookie]
    """Check [options](https://pptr.dev/api/puppeteer.page.setcookie)."""

    custom_ai: Iterable[Variant1CustomAI]
    """Optional list of custom AI models to use for the request.

    The models will be tried in the order provided, and in case a model returns an
    error, the next one will be used as fallback.
    """

    elements: Iterable[Variant1Element]

    emulate_media_type: Annotated[str, PropertyInfo(alias="emulateMediaType")]

    exclude_external_links: Annotated[bool, PropertyInfo(alias="excludeExternalLinks")]

    formats: List[Literal["content", "screenshot", "markdown", "accessibilityTree", "pdf", "links", "scrape", "json"]]

    goto_options: Annotated[Variant1GotoOptions, PropertyInfo(alias="gotoOptions")]
    """Check [options](https://pptr.dev/api/puppeteer.gotooptions)."""

    interesting_only: Annotated[bool, PropertyInfo(alias="interestingOnly")]

    pdf_options: Annotated[Variant1PDFOptions, PropertyInfo(alias="pdfOptions")]
    """Check [options](https://pptr.dev/api/puppeteer.pdfoptions)."""

    prompt: str

    reject_request_pattern: Annotated[SequenceNotStr[str], PropertyInfo(alias="rejectRequestPattern")]
    """Block undesired requests that match the provided regex patterns, eg.

    '/^.\\**\\..(css)'.
    """

    reject_resource_types: Annotated[
        List[
            Literal[
                "document",
                "stylesheet",
                "image",
                "media",
                "font",
                "script",
                "texttrack",
                "xhr",
                "fetch",
                "prefetch",
                "eventsource",
                "websocket",
                "manifest",
                "signedexchange",
                "ping",
                "cspviolationreport",
                "preflight",
                "other",
            ]
        ],
        PropertyInfo(alias="rejectResourceTypes"),
    ]
    """Block undesired requests that match the provided resource types, eg.

    'image' or 'script'.
    """

    response_format: Variant1ResponseFormat

    root: str

    screenshot_options: Annotated[Variant1ScreenshotOptions, PropertyInfo(alias="screenshotOptions")]

    scroll_page: Annotated[bool, PropertyInfo(alias="scrollPage")]

    selector: str

    set_extra_http_headers: Annotated[Dict[str, str], PropertyInfo(alias="setExtraHTTPHeaders")]

    set_java_script_enabled: Annotated[bool, PropertyInfo(alias="setJavaScriptEnabled")]

    url: str

    user_agent: Annotated[str, PropertyInfo(alias="userAgent")]

    viewport: Variant1Viewport
    """Check [options](https://pptr.dev/api/puppeteer.page.setviewport)."""

    visible_links_only: Annotated[bool, PropertyInfo(alias="visibleLinksOnly")]

    wait_for_selector: Annotated[Variant1WaitForSelector, PropertyInfo(alias="waitForSelector")]
    """Wait for the selector to appear in page.

    Check [options](https://pptr.dev/api/puppeteer.page.waitforselector).
    """

    wait_for_timeout: Annotated[float, PropertyInfo(alias="waitForTimeout")]
    """Waits for a specified timeout before continuing."""


class Variant1AddScriptTag(TypedDict, total=False):
    id: str

    content: str

    type: str

    url: str


class Variant1AddStyleTag(TypedDict, total=False):
    content: str

    url: str


class Variant1Authenticate(TypedDict, total=False):
    """Provide credentials for HTTP authentication."""

    password: Required[str]

    username: Required[str]


class Variant1Cookie(TypedDict, total=False):
    name: Required[str]
    """Cookie name."""

    value: Required[str]

    domain: str

    expires: float

    http_only: Annotated[bool, PropertyInfo(alias="httpOnly")]

    partition_key: Annotated[str, PropertyInfo(alias="partitionKey")]

    path: str

    priority: Literal["Low", "Medium", "High"]

    same_party: Annotated[bool, PropertyInfo(alias="sameParty")]

    same_site: Annotated[Literal["Strict", "Lax", "None"], PropertyInfo(alias="sameSite")]

    secure: bool

    source_port: Annotated[float, PropertyInfo(alias="sourcePort")]

    source_scheme: Annotated[Literal["Unset", "NonSecure", "Secure"], PropertyInfo(alias="sourceScheme")]

    url: str


class Variant1CustomAI(TypedDict, total=False):
    model: Required[str]
    """AI model to use for the request.

    Must be formed as `<provider>/<model_name>`, e.g.
    `workers-ai/@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
    """

    authorization: str
    """Authorization token for the AI model: `Bearer <token>`.

    Not needed for workers-ai models.
    """


class Variant1Element(TypedDict, total=False):
    selector: Required[str]


class Variant1GotoOptions(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.gotooptions)."""

    referer: str

    referrer_policy: Annotated[str, PropertyInfo(alias="referrerPolicy")]

    timeout: float

    wait_until: Annotated[
        Union[
            Literal["load", "domcontentloaded", "networkidle0", "networkidle2"],
            List[Literal["load", "domcontentloaded", "networkidle0", "networkidle2"]],
        ],
        PropertyInfo(alias="waitUntil"),
    ]


class Variant1PDFOptionsMargin(TypedDict, total=False):
    """Set the PDF margins. Useful when setting header and footer."""

    bottom: Union[str, float]

    left: Union[str, float]

    right: Union[str, float]

    top: Union[str, float]


class Variant1PDFOptions(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.pdfoptions)."""

    display_header_footer: Annotated[bool, PropertyInfo(alias="displayHeaderFooter")]
    """Whether to show the header and footer."""

    footer_template: Annotated[str, PropertyInfo(alias="footerTemplate")]
    """HTML template for the print footer."""

    format: Literal["letter", "legal", "tabloid", "ledger", "a0", "a1", "a2", "a3", "a4", "a5", "a6"]
    """Paper format. Takes priority over width and height if set."""

    header_template: Annotated[str, PropertyInfo(alias="headerTemplate")]
    """HTML template for the print header."""

    height: Union[str, float]
    """Sets the height of paper. Can be a number or string with unit."""

    landscape: bool
    """Whether to print in landscape orientation."""

    margin: Variant1PDFOptionsMargin
    """Set the PDF margins. Useful when setting header and footer."""

    omit_background: Annotated[bool, PropertyInfo(alias="omitBackground")]
    """Hides default white background and allows generating pdfs with transparency."""

    outline: bool
    """Generate document outline."""

    page_ranges: Annotated[str, PropertyInfo(alias="pageRanges")]
    """Paper ranges to print, e.g. '1-5, 8, 11-13'."""

    prefer_css_page_size: Annotated[bool, PropertyInfo(alias="preferCSSPageSize")]
    """Give CSS @page size priority over other size declarations."""

    print_background: Annotated[bool, PropertyInfo(alias="printBackground")]
    """Set to true to print background graphics."""

    scale: float
    """Scales the rendering of the web page. Amount must be between 0.1 and 2."""

    tagged: bool
    """Generate tagged (accessible) PDF."""

    timeout: float
    """Timeout in milliseconds."""

    width: Union[str, float]
    """Sets the width of paper. Can be a number or string with unit."""


class Variant1ResponseFormat(TypedDict, total=False):
    type: Required[str]

    json_schema: Optional[Dict[str, object]]
    """Schema for the response format.

    More information here: https://developers.cloudflare.com/workers-ai/json-mode/
    """


class Variant1ScreenshotOptionsClip(TypedDict, total=False):
    height: Required[float]

    width: Required[float]

    x: Required[float]

    y: Required[float]

    scale: float


class Variant1ScreenshotOptions(TypedDict, total=False):
    capture_beyond_viewport: Annotated[bool, PropertyInfo(alias="captureBeyondViewport")]

    clip: Variant1ScreenshotOptionsClip

    from_surface: Annotated[bool, PropertyInfo(alias="fromSurface")]

    full_page: Annotated[bool, PropertyInfo(alias="fullPage")]

    omit_background: Annotated[bool, PropertyInfo(alias="omitBackground")]

    optimize_for_speed: Annotated[bool, PropertyInfo(alias="optimizeForSpeed")]

    quality: float

    type: Literal["png", "jpeg", "webp"]


class Variant1Viewport(TypedDict, total=False):
    """Check [options](https://pptr.dev/api/puppeteer.page.setviewport)."""

    height: Required[float]

    width: Required[float]

    device_scale_factor: Annotated[float, PropertyInfo(alias="deviceScaleFactor")]

    has_touch: Annotated[bool, PropertyInfo(alias="hasTouch")]

    is_landscape: Annotated[bool, PropertyInfo(alias="isLandscape")]

    is_mobile: Annotated[bool, PropertyInfo(alias="isMobile")]


class Variant1WaitForSelector(TypedDict, total=False):
    """Wait for the selector to appear in page.

    Check [options](https://pptr.dev/api/puppeteer.page.waitforselector).
    """

    selector: Required[str]

    hidden: Literal[True]

    timeout: float

    visible: Literal[True]


SnapshotCreateParams: TypeAlias = Union[Variant0, Variant1]
