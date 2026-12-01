# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = [
    "InstanceUpdateParams",
    "CustomMetadata",
    "IndexMethod",
    "IndexingOptions",
    "Metadata",
    "MetadataCreatedFromEmdashPlugin",
    "PublicEndpointParams",
    "PublicEndpointParamsChatCompletionsEndpoint",
    "PublicEndpointParamsMcp",
    "PublicEndpointParamsRateLimit",
    "PublicEndpointParamsSearchEndpoint",
    "RetrievalOptions",
    "RetrievalOptionsBoostBy",
    "SourceParams",
    "SourceParamsD1",
    "SourceParamsWebCrawler",
    "SourceParamsWebCrawlerDiscoverOptions",
    "SourceParamsWebCrawlerParseOptions",
    "SourceParamsWebCrawlerParseOptionsContentSelector",
]


class InstanceUpdateParams(TypedDict, total=False):
    account_id: Required[str]

    namespace: Required[str]

    ai_gateway_id: Optional[str]

    aisearch_model: Annotated[Optional[str], PropertyInfo(alias="ai_search_model")]
    """
    A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
    Completions API. An empty string uses the configured or default model.
    """

    cache: bool

    cache_threshold: Literal["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]

    cache_ttl: Literal[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400]
    """Cache entry TTL in seconds.

    Allowed values: 600 (10min), 1800 (30min), 3600 (1h), 7200 (2h), 21600 (6h),
    43200 (12h), 86400 (24h), 172800 (48h), 259200 (72h), 518400 (6d).
    """

    chunk: bool

    chunk_overlap: int

    chunk_size: int

    custom_metadata: Iterable[CustomMetadata]

    embedding_model: Optional[str]

    fusion_method: Literal["max", "rrf"]

    index_method: IndexMethod
    """Controls which storage backends indexing uses.

    Defaults to vector and keyword indexing for new instances. When set, both vector
    and keyword are required.
    """

    indexing_options: Optional[IndexingOptions]

    max_num_results: int

    metadata: Metadata

    paused: bool

    public_endpoint_params: PublicEndpointParams

    reranking: bool

    reranking_model: Optional[str]

    retrieval_options: Optional[RetrievalOptions]

    rewrite_model: Optional[str]
    """
    A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
    Completions API. An empty string uses the configured or default model.
    """

    rewrite_query: bool

    score_threshold: float
    """Minimum similarity score a chunk must reach to be returned. Defaults to 0.4."""

    source: Optional[str]
    """
    The R2 bucket name for r2, the website URL for web-crawler, or the D1 database
    ID (UUID) for d1. A d1 instance also requires token_id, and the token needs D1
    Read permission. The d1 database cannot be changed after creation.
    """

    source_params: Optional[SourceParams]

    summarization: bool
    """
    Deprecated and ignored during indexing and search; changing it still re-indexes
    existing files on the next sync. Use indexing_options.file_summary instead.
    """

    summarization_model: Optional[str]
    """
    Deprecated and ignored during indexing and search; changing it still re-indexes
    existing files on the next sync. Use indexing_options.file_summary instead.
    """

    sync_interval: Literal[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400]
    """Interval between automatic syncs, in seconds.

    Allowed values: 900 (15min), 1800 (30min), 3600 (1h), 7200 (2h), 14400 (4h),
    21600 (6h), 43200 (12h), 86400 (24h). Defaults to 86400 (24h).
    """

    system_prompt_aisearch: Annotated[Optional[str], PropertyInfo(alias="system_prompt_ai_search")]

    system_prompt_index_summarization: Optional[str]
    """Deprecated and has no effect. Use indexing_options.file_summary instead."""

    system_prompt_rewrite_query: Optional[str]

    token_id: str


class CustomMetadata(TypedDict, total=False):
    data_type: Required[Literal["text", "number", "boolean", "datetime"]]

    field_name: Required[str]


class IndexMethod(TypedDict, total=False):
    """Controls which storage backends indexing uses.

    Defaults to vector and keyword indexing for new instances. When set, both vector and keyword are required.
    """

    keyword: Required[bool]
    """Enable keyword (BM25) storage backend."""

    vector: Required[bool]
    """Enable vector (embedding) storage backend."""


class IndexingOptions(TypedDict, total=False):
    file_summary: bool
    """
    Generates a per-file summary, topics, and keywords during indexing for text
    files and media transcripts of at least three chunks. The summary and keywords
    are stored as the item's context metadata (a context you set is kept), and the
    topics are added to chunk context headers where they fit. Best effort: a file
    whose summary fails is indexed without one. The model calls are billed to your
    account through the instance's AI Gateway. Changing this triggers a full
    re-index. Defaults to false.
    """

    keyword_tokenizer: Literal["porter", "trigram"]
    """Tokenizer used for keyword search indexing.

    porter provides word-level tokenization with Porter stemming (good for natural
    language queries). trigram enables character-level substring matching (good for
    partial matches, code, identifiers). Changing this triggers a full re-index.
    Defaults to porter.
    """

    use_ocr: bool
    """Enables OCR ingestion for PDFs and images.

    Changing this triggers a full re-index. Defaults to false.
    """


class MetadataCreatedFromEmdashPlugin(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    type: Required[Literal["native", "rest"]]

    version: Required[str]


class Metadata(TypedDict, total=False):
    created_from_aisearch_wizard: bool

    created_from_emdash_plugin: MetadataCreatedFromEmdashPlugin

    worker_domain: str


class PublicEndpointParamsChatCompletionsEndpoint(TypedDict, total=False):
    disabled: bool
    """Disable chat completions endpoint for this public endpoint."""


class PublicEndpointParamsMcp(TypedDict, total=False):
    description: str

    disabled: bool
    """Disable MCP endpoint for this public endpoint."""


class PublicEndpointParamsRateLimit(TypedDict, total=False):
    period_ms: int

    requests: int

    technique: Literal["fixed", "sliding"]


class PublicEndpointParamsSearchEndpoint(TypedDict, total=False):
    disabled: bool
    """Disable search endpoint for this public endpoint."""


class PublicEndpointParams(TypedDict, total=False):
    authorized_hosts: SequenceNotStr[str]

    chat_completions_endpoint: PublicEndpointParamsChatCompletionsEndpoint

    custom_domains: Optional[SequenceNotStr[str]]
    """Custom domain hostnames that alias this public endpoint.

    GET and create responses return the current set; on update (PUT) this field is
    only echoed back when supplied in the request body, otherwise it is null (omit
    it to leave domains unchanged).
    """

    default_domain_enabled: bool
    """
    When false, the instance is reachable only via a registered custom domain and
    the default <public_endpoint_id>.search.ai.cloudflare.com host returns 404.
    Requires at least one custom domain. Defaults to true. public_endpoint_params is
    replaced wholesale on update, so resend default_domain_enabled on every update
    to keep the default host off — omitting it resets to true.
    """

    enabled: bool

    mcp: PublicEndpointParamsMcp

    rate_limit: PublicEndpointParamsRateLimit

    search_endpoint: PublicEndpointParamsSearchEndpoint


class RetrievalOptionsBoostBy(TypedDict, total=False):
    field: Required[str]
    """Metadata field name to boost by.

    Use 'timestamp' for document freshness, or any custom_metadata field. Numeric
    and datetime fields support all four directions (asc, desc, exists, not_exists);
    text/boolean fields only support exists/not_exists.
    """

    direction: Literal["asc", "desc", "exists", "not_exists"]
    """Boost direction.

    'desc' = higher values rank higher (e.g. newer timestamps). 'asc' = lower values
    rank higher. 'exists' = boost chunks that have the field. 'not_exists' = boost
    chunks that lack the field. Optional — defaults to 'asc' for numeric/datetime
    fields, 'exists' for text/boolean fields.
    """


class RetrievalOptions(TypedDict, total=False):
    boost_by: Iterable[RetrievalOptionsBoostBy]
    """Metadata fields to boost search results by.

    Each entry specifies a metadata field and an optional direction. Direction
    defaults to 'asc' for numeric/datetime fields and 'exists' for text/boolean
    fields. Fields must match 'timestamp' or a defined custom_metadata field.
    """

    keyword_match_mode: Literal["and", "or"]
    """Controls which documents become candidates for BM25 scoring.

    'and' restricts candidates to documents containing all query terms; 'or'
    includes any document containing at least one term and ranks results according
    to BM25 relevance. When omitted on an update, the existing stored value stays
    unchanged; when never set, search falls back to 'and'.
    """


class SourceParamsD1(TypedDict, total=False):
    """D1 source configuration of a d1 instance; ignored for other types.

    An omitted d1, query, or template keeps its stored value. For d1, include_items and exclude_items match each row's item key, `<id>.md`; a submitted source_params replaces both lists (an omitted list is cleared), so omit source_params to keep them.
    """

    query: str
    """Read-only SELECT query run against the D1 database.

    It must return an `id` column that uniquely identifies each row. Columns named
    `title` and `content` set the document title and body, and up to 5 `meta_*`
    columns become filterable custom metadata; any other column is indexed as a
    labelled field. Every sync reads the full result, up to 100,000 rows, with the
    instance's token, and those reads count against your D1 usage. Leading and
    trailing whitespace is trimmed before the query is stored. Omit to keep the
    stored query.
    """

    template: Literal["labelled", "content_only", "key_value", "json"]
    """
    How each row is rendered into the indexed document: labelled renders the title,
    the labelled fields, then the content; content_only renders the title and
    content (labelled fields only when there is no content); key_value renders every
    column as name: value; json renders every column as a JSON object. Omit to keep
    the stored template.
    """


class SourceParamsWebCrawlerDiscoverOptions(TypedDict, total=False):
    """
    Options for parse_type 'discover', where Browser Run discovers URLs through link following and sitemaps. Ignored for 'sitemap'.
    """

    depth: float
    """Maximum link-follow depth from the seed URL."""

    include_external_links: bool
    """Follow links that point outside the source domain.

    Must stay `false` because discover crawls only cover the zone you own.
    """

    include_subdomains: bool
    """Follow links to subdomains of the source host."""

    limit: float
    """Maximum number of pages to crawl (1-100000)."""

    max_age: float
    """Maximum content age in seconds to accept (0–604800)."""

    source: Literal["all", "sitemaps", "links"]
    """
    Where the crawler looks for URLs: 'sitemaps' reads sitemap XML only, 'links'
    follows page links only, 'all' does both.
    """


class SourceParamsWebCrawlerParseOptionsContentSelector(TypedDict, total=False):
    path: Required[str]
    """Glob pattern to match against the page URL path.

    Uses standard glob syntax: \\** matches within a segment, \\**\\** crosses
    directories.
    """

    selector: Required[str]
    """CSS selector to extract content from pages matching the path pattern.

    Disallowed characters: ;, `, $, {, }, \\.. Must target a single element; if
    multiple elements match, the crawler ignores the selector and uses the full
    page.
    """


class SourceParamsWebCrawlerParseOptions(TypedDict, total=False):
    browser_rendering_wait_until: Literal["load", "domcontentloaded", "networkidle0", "networkidle2"]
    """Page load event Browser Rendering waits for before capturing content.

    Defaults to `networkidle2` when omitted. Use `load` or `domcontentloaded` for
    pages that keep network connections open and never reach network idle. Ignored
    when `use_browser_rendering` is false.
    """

    content_selector: Iterable[SourceParamsWebCrawlerParseOptionsContentSelector]
    """
    List of path-to-selector mappings for extracting specific content from crawled
    pages. Each entry pairs a URL glob pattern with a CSS selector. The first
    matching path wins. The crawler stores and indexes only the matched HTML
    fragment. Omit the field to disable content selection; the API rejects empty
    arrays.
    """

    include_headers: Dict[str, str]
    """Up to 5 custom HTTP headers sent with each crawl request.

    Names must use RFC-7230 token characters, excluding spaces, colons, and control
    characters. Values must use HTAB and printable ASCII only, excluding CR and LF.
    """

    include_images: bool

    specific_sitemaps: SequenceNotStr[str]
    """List of specific sitemap URLs to use for crawling.

    Only valid when parse_type is 'sitemap'.
    """

    use_browser_rendering: bool


class SourceParamsWebCrawler(TypedDict, total=False):
    discover_options: SourceParamsWebCrawlerDiscoverOptions
    """
    Options for parse_type 'discover', where Browser Run discovers URLs through link
    following and sitemaps. Ignored for 'sitemap'.
    """

    parse_options: SourceParamsWebCrawlerParseOptions

    parse_type: Literal["sitemap", "discover"]
    """How the crawler finds URLs.

    'sitemap' reads XML sitemaps; 'discover' follows links recursively and requires
    the source to belong to a Verified zone on this account.
    """


class SourceParams(TypedDict, total=False):
    d1: SourceParamsD1
    """D1 source configuration of a d1 instance; ignored for other types.

    An omitted d1, query, or template keeps its stored value. For d1, include_items
    and exclude_items match each row's item key, `<id>.md`; a submitted
    source_params replaces both lists (an omitted list is cleared), so omit
    source_params to keep them.
    """

    exclude_items: SequenceNotStr[str]
    """List of path patterns to exclude.

    Uses micromatch glob syntax: \\** matches within a path segment, ** matches across
    path segments (e.g., /admin/** matches /admin/users and
    /admin/settings/advanced). Most accounts have a limit of 10 rules; contact
    support to raise it.
    """

    include_items: SequenceNotStr[str]
    """List of path patterns to include.

    Uses micromatch glob syntax: \\** matches within a path segment, ** matches across
    path segments (e.g., /blog/** matches /blog/post and /blog/2024/post). Most
    accounts have a limit of 10 rules; contact support to raise it.
    """

    prefix: str

    r2_jurisdiction: str

    web_crawler: SourceParamsWebCrawler
