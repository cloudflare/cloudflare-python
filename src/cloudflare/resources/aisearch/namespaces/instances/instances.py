# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, Optional, cast
from typing_extensions import Literal

import httpx

from .jobs import (
    JobsResource,
    AsyncJobsResource,
    JobsResourceWithRawResponse,
    AsyncJobsResourceWithRawResponse,
    JobsResourceWithStreamingResponse,
    AsyncJobsResourceWithStreamingResponse,
)
from .items import (
    ItemsResource,
    AsyncItemsResource,
    ItemsResourceWithRawResponse,
    AsyncItemsResourceWithRawResponse,
    ItemsResourceWithStreamingResponse,
    AsyncItemsResourceWithStreamingResponse,
)
from ....._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._wrappers import ResultWrapper
from .....pagination import SyncV4PagePaginationArray, AsyncV4PagePaginationArray
from ....._base_client import AsyncPaginator, make_request_options
from .....types.aisearch.namespaces import (
    instance_list_params,
    instance_move_params,
    instance_create_params,
    instance_search_params,
    instance_update_params,
    instance_chat_completions_params,
)
from .....types.aisearch.namespaces.instance_list_response import InstanceListResponse
from .....types.aisearch.namespaces.instance_read_response import InstanceReadResponse
from .....types.aisearch.namespaces.instance_stats_response import InstanceStatsResponse
from .....types.aisearch.namespaces.instance_create_response import InstanceCreateResponse
from .....types.aisearch.namespaces.instance_delete_response import InstanceDeleteResponse
from .....types.aisearch.namespaces.instance_search_response import InstanceSearchResponse
from .....types.aisearch.namespaces.instance_update_response import InstanceUpdateResponse
from .....types.aisearch.namespaces.instance_chat_completions_response import InstanceChatCompletionsResponse

__all__ = ["InstancesResource", "AsyncInstancesResource"]


class InstancesResource(SyncAPIResource):
    @cached_property
    def jobs(self) -> JobsResource:
        return JobsResource(self._client)

    @cached_property
    def items(self) -> ItemsResource:
        return ItemsResource(self._client)

    @cached_property
    def with_raw_response(self) -> InstancesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return InstancesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> InstancesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return InstancesResourceWithStreamingResponse(self)

    def create(
        self,
        namespace: str,
        *,
        account_id: str,
        id: str,
        ai_gateway_id: Optional[str] | Omit = omit,
        aisearch_model: Optional[str] | Omit = omit,
        cache: bool | Omit = omit,
        cache_threshold: Literal["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]
        | Omit = omit,
        cache_ttl: Literal[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400] | Omit = omit,
        chunk: bool | Omit = omit,
        chunk_overlap: int | Omit = omit,
        chunk_size: int | Omit = omit,
        custom_metadata: Iterable[instance_create_params.CustomMetadata] | Omit = omit,
        embedding_model: Optional[str] | Omit = omit,
        fusion_method: Literal["max", "rrf"] | Omit = omit,
        hybrid_search_enabled: bool | Omit = omit,
        index_method: instance_create_params.IndexMethod | Omit = omit,
        indexing_options: Optional[instance_create_params.IndexingOptions] | Omit = omit,
        max_num_results: int | Omit = omit,
        metadata: instance_create_params.Metadata | Omit = omit,
        public_endpoint_params: instance_create_params.PublicEndpointParams | Omit = omit,
        reranking: bool | Omit = omit,
        reranking_model: Optional[str] | Omit = omit,
        retrieval_options: Optional[instance_create_params.RetrievalOptions] | Omit = omit,
        rewrite_model: Optional[str] | Omit = omit,
        rewrite_query: bool | Omit = omit,
        score_threshold: float | Omit = omit,
        source: Optional[str] | Omit = omit,
        source_params: Optional[instance_create_params.SourceParams] | Omit = omit,
        sync_interval: Literal[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400] | Omit = omit,
        token_id: str | Omit = omit,
        type: Optional[Literal["r2", "web-crawler", "d1"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceCreateResponse:
        """Create a new AI Search instance with the given configuration.

        If type is omitted
        or null, a non-blank HTTP(S) source infers web-crawler and any other source
        infers r2; r2 sources must name an existing bucket. A missing or blank source
        without a type creates a managed upload-only instance.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          aisearch_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          cache_ttl: Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600
              (1h), 7200 (2h), 21600 (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200
              (72h), 518400 (6d).

          hybrid_search_enabled: Deprecated — use index_method instead. Defaults to true for new instances; set
              false to create a vector-only instance.

          index_method: Controls which storage backends indexing uses. Defaults to vector and keyword
              indexing for new instances. When set, both vector and keyword are required.

          rewrite_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          score_threshold: Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.

          source: The R2 bucket name for r2, the website URL for web-crawler, or the D1 database
              ID (UUID) for d1. A d1 instance also requires token_id, and the token needs D1
              Read permission. The d1 database cannot be changed after creation.

          sync_interval: Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800
              (30min), 3600 (1h), 7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h).
              Defaults to 86400 (24h).

          type: Source type. When omitted or null with a non-blank source, HTTP(S) URLs infer
              web-crawler and existing R2 bucket names infer r2. A missing or blank source
              without a type uses managed upload-only storage. d1 is never inferred; it
              indexes the rows returned by source_params.d1.query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances",
                account_id=account_id,
                namespace=namespace,
            ),
            body=maybe_transform(
                {
                    "id": id,
                    "ai_gateway_id": ai_gateway_id,
                    "aisearch_model": aisearch_model,
                    "cache": cache,
                    "cache_threshold": cache_threshold,
                    "cache_ttl": cache_ttl,
                    "chunk": chunk,
                    "chunk_overlap": chunk_overlap,
                    "chunk_size": chunk_size,
                    "custom_metadata": custom_metadata,
                    "embedding_model": embedding_model,
                    "fusion_method": fusion_method,
                    "hybrid_search_enabled": hybrid_search_enabled,
                    "index_method": index_method,
                    "indexing_options": indexing_options,
                    "max_num_results": max_num_results,
                    "metadata": metadata,
                    "public_endpoint_params": public_endpoint_params,
                    "reranking": reranking,
                    "reranking_model": reranking_model,
                    "retrieval_options": retrieval_options,
                    "rewrite_model": rewrite_model,
                    "rewrite_query": rewrite_query,
                    "score_threshold": score_threshold,
                    "source": source,
                    "source_params": source_params,
                    "sync_interval": sync_interval,
                    "token_id": token_id,
                    "type": type,
                },
                instance_create_params.InstanceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceCreateResponse], ResultWrapper[InstanceCreateResponse]),
        )

    def update(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        ai_gateway_id: Optional[str] | Omit = omit,
        aisearch_model: Optional[str] | Omit = omit,
        cache: bool | Omit = omit,
        cache_threshold: Literal["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]
        | Omit = omit,
        cache_ttl: Literal[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400] | Omit = omit,
        chunk: bool | Omit = omit,
        chunk_overlap: int | Omit = omit,
        chunk_size: int | Omit = omit,
        custom_metadata: Iterable[instance_update_params.CustomMetadata] | Omit = omit,
        embedding_model: Optional[str] | Omit = omit,
        fusion_method: Literal["max", "rrf"] | Omit = omit,
        index_method: instance_update_params.IndexMethod | Omit = omit,
        indexing_options: Optional[instance_update_params.IndexingOptions] | Omit = omit,
        max_num_results: int | Omit = omit,
        metadata: instance_update_params.Metadata | Omit = omit,
        paused: bool | Omit = omit,
        public_endpoint_params: instance_update_params.PublicEndpointParams | Omit = omit,
        reranking: bool | Omit = omit,
        reranking_model: Optional[str] | Omit = omit,
        retrieval_options: Optional[instance_update_params.RetrievalOptions] | Omit = omit,
        rewrite_model: Optional[str] | Omit = omit,
        rewrite_query: bool | Omit = omit,
        score_threshold: float | Omit = omit,
        source: Optional[str] | Omit = omit,
        source_params: Optional[instance_update_params.SourceParams] | Omit = omit,
        summarization: bool | Omit = omit,
        summarization_model: Optional[str] | Omit = omit,
        sync_interval: Literal[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400] | Omit = omit,
        system_prompt_aisearch: Optional[str] | Omit = omit,
        system_prompt_index_summarization: Optional[str] | Omit = omit,
        system_prompt_rewrite_query: Optional[str] | Omit = omit,
        token_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceUpdateResponse:
        """
        Updates the configuration of an AI Search instance.

        Args:
          aisearch_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          cache_ttl: Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600
              (1h), 7200 (2h), 21600 (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200
              (72h), 518400 (6d).

          index_method: Controls which storage backends indexing uses. Defaults to vector and keyword
              indexing for new instances. When set, both vector and keyword are required.

          rewrite_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          score_threshold: Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.

          source: The R2 bucket name for r2, the website URL for web-crawler, or the D1 database
              ID (UUID) for d1. A d1 instance also requires token_id, and the token needs D1
              Read permission. The d1 database cannot be changed after creation.

          summarization: Deprecated and ignored during indexing and search; changing it still re-indexes
              existing files on the next sync. Use indexing_options.file_summary instead.

          summarization_model: Deprecated and ignored during indexing and search; changing it still re-indexes
              existing files on the next sync. Use indexing_options.file_summary instead.

          sync_interval: Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800
              (30min), 3600 (1h), 7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h).
              Defaults to 86400 (24h).

          system_prompt_index_summarization: Deprecated and has no effect. Use indexing_options.file_summary instead.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=maybe_transform(
                {
                    "ai_gateway_id": ai_gateway_id,
                    "aisearch_model": aisearch_model,
                    "cache": cache,
                    "cache_threshold": cache_threshold,
                    "cache_ttl": cache_ttl,
                    "chunk": chunk,
                    "chunk_overlap": chunk_overlap,
                    "chunk_size": chunk_size,
                    "custom_metadata": custom_metadata,
                    "embedding_model": embedding_model,
                    "fusion_method": fusion_method,
                    "index_method": index_method,
                    "indexing_options": indexing_options,
                    "max_num_results": max_num_results,
                    "metadata": metadata,
                    "paused": paused,
                    "public_endpoint_params": public_endpoint_params,
                    "reranking": reranking,
                    "reranking_model": reranking_model,
                    "retrieval_options": retrieval_options,
                    "rewrite_model": rewrite_model,
                    "rewrite_query": rewrite_query,
                    "score_threshold": score_threshold,
                    "source": source,
                    "source_params": source_params,
                    "summarization": summarization,
                    "summarization_model": summarization_model,
                    "sync_interval": sync_interval,
                    "system_prompt_aisearch": system_prompt_aisearch,
                    "system_prompt_index_summarization": system_prompt_index_summarization,
                    "system_prompt_rewrite_query": system_prompt_rewrite_query,
                    "token_id": token_id,
                },
                instance_update_params.InstanceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceUpdateResponse], ResultWrapper[InstanceUpdateResponse]),
        )

    def list(
        self,
        namespace: str,
        *,
        account_id: str,
        hostname: str | Omit = omit,
        order_by: Literal["created_at"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncV4PagePaginationArray[InstanceListResponse]:
        """
        Lists all AI Search instances in the account.

        Args:
          hostname: Return only instances with this exact Search for Agents hostname
              (case-insensitive).

          order_by: Field to order results by.

          order_by_direction: Order direction.

          page: Page number (1-indexed).

          per_page: Number of results per page.

          search: Filter instances whose id contains this string (case-insensitive).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get_api_list(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances",
                account_id=account_id,
                namespace=namespace,
            ),
            page=SyncV4PagePaginationArray[InstanceListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "hostname": hostname,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    instance_list_params.InstanceListParams,
                ),
            ),
            model=InstanceListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceDeleteResponse:
        """
        Deletes an AI Search instance and all its indexed data permanently.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceDeleteResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceDeleteResponse], ResultWrapper[InstanceDeleteResponse]),
        )

    def chat_completions(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        messages: Iterable[instance_chat_completions_params.Message],
        aisearch_options: instance_chat_completions_params.AISearchOptions | Omit = omit,
        model: str | Omit = omit,
        stream: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceChatCompletionsResponse:
        """
        Performs a chat completion request against an AI Search instance, using indexed
        content as context for generating responses.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/chat/completions",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=maybe_transform(
                {
                    "messages": messages,
                    "aisearch_options": aisearch_options,
                    "model": model,
                    "stream": stream,
                },
                instance_chat_completions_params.InstanceChatCompletionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InstanceChatCompletionsResponse,
        )

    def move(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        new_namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Moves an instance from its current namespace to the specified target namespace.
        Use 'default' with --destination-namespace to move the instance back to the
        default namespace. Fails with 400 if the target namespace already has an
        instance with the same id (ids must be unique within a namespace — the same id
        can exist in different namespaces).

        Args:
          namespace: Current namespace of the instance.

          id: Instance id.

          new_namespace: Target namespace to move the instance into.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=maybe_transform({"new_namespace": new_namespace}, instance_move_params.InstanceMoveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[object]._unwrapper,
            ),
            cast_to=cast(Type[object], ResultWrapper[object]),
        )

    def read(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceReadResponse:
        """
        Retrieve the configuration and status of an AI Search instance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceReadResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceReadResponse], ResultWrapper[InstanceReadResponse]),
        )

    def search(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        aisearch_options: instance_search_params.AISearchOptions | Omit = omit,
        messages: Iterable[instance_search_params.Message] | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceSearchResponse:
        """
        Executes a semantic search query against an AI Search instance to find relevant
        indexed content.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          messages: OpenAI-compatible message array. For multimodal queries, set the last user
              message's `content` to an array of typed parts:
              `[{type:'text', text:'…'}, {type:'image_url', image_url:{url:'…'}}]`. Image
              inputs require the RAG's embedding_model to declare 'image' in
              supported_modalities.

          query: A simple text query string. Alternative to 'messages' — provide either this or
              'messages', not both.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/search",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=maybe_transform(
                {
                    "aisearch_options": aisearch_options,
                    "messages": messages,
                    "query": query,
                },
                instance_search_params.InstanceSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceSearchResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceSearchResponse], ResultWrapper[InstanceSearchResponse]),
        )

    def stats(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceStatsResponse:
        """
        Retrieve usage and indexing statistics for an AI Search instance.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/stats",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceStatsResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceStatsResponse], ResultWrapper[InstanceStatsResponse]),
        )


class AsyncInstancesResource(AsyncAPIResource):
    @cached_property
    def jobs(self) -> AsyncJobsResource:
        return AsyncJobsResource(self._client)

    @cached_property
    def items(self) -> AsyncItemsResource:
        return AsyncItemsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncInstancesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncInstancesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncInstancesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncInstancesResourceWithStreamingResponse(self)

    async def create(
        self,
        namespace: str,
        *,
        account_id: str,
        id: str,
        ai_gateway_id: Optional[str] | Omit = omit,
        aisearch_model: Optional[str] | Omit = omit,
        cache: bool | Omit = omit,
        cache_threshold: Literal["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]
        | Omit = omit,
        cache_ttl: Literal[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400] | Omit = omit,
        chunk: bool | Omit = omit,
        chunk_overlap: int | Omit = omit,
        chunk_size: int | Omit = omit,
        custom_metadata: Iterable[instance_create_params.CustomMetadata] | Omit = omit,
        embedding_model: Optional[str] | Omit = omit,
        fusion_method: Literal["max", "rrf"] | Omit = omit,
        hybrid_search_enabled: bool | Omit = omit,
        index_method: instance_create_params.IndexMethod | Omit = omit,
        indexing_options: Optional[instance_create_params.IndexingOptions] | Omit = omit,
        max_num_results: int | Omit = omit,
        metadata: instance_create_params.Metadata | Omit = omit,
        public_endpoint_params: instance_create_params.PublicEndpointParams | Omit = omit,
        reranking: bool | Omit = omit,
        reranking_model: Optional[str] | Omit = omit,
        retrieval_options: Optional[instance_create_params.RetrievalOptions] | Omit = omit,
        rewrite_model: Optional[str] | Omit = omit,
        rewrite_query: bool | Omit = omit,
        score_threshold: float | Omit = omit,
        source: Optional[str] | Omit = omit,
        source_params: Optional[instance_create_params.SourceParams] | Omit = omit,
        sync_interval: Literal[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400] | Omit = omit,
        token_id: str | Omit = omit,
        type: Optional[Literal["r2", "web-crawler", "d1"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceCreateResponse:
        """Create a new AI Search instance with the given configuration.

        If type is omitted
        or null, a non-blank HTTP(S) source infers web-crawler and any other source
        infers r2; r2 sources must name an existing bucket. A missing or blank source
        without a type creates a managed upload-only instance.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          aisearch_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          cache_ttl: Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600
              (1h), 7200 (2h), 21600 (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200
              (72h), 518400 (6d).

          hybrid_search_enabled: Deprecated — use index_method instead. Defaults to true for new instances; set
              false to create a vector-only instance.

          index_method: Controls which storage backends indexing uses. Defaults to vector and keyword
              indexing for new instances. When set, both vector and keyword are required.

          rewrite_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          score_threshold: Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.

          source: The R2 bucket name for r2, the website URL for web-crawler, or the D1 database
              ID (UUID) for d1. A d1 instance also requires token_id, and the token needs D1
              Read permission. The d1 database cannot be changed after creation.

          sync_interval: Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800
              (30min), 3600 (1h), 7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h).
              Defaults to 86400 (24h).

          type: Source type. When omitted or null with a non-blank source, HTTP(S) URLs infer
              web-crawler and existing R2 bucket names infer r2. A missing or blank source
              without a type uses managed upload-only storage. d1 is never inferred; it
              indexes the rows returned by source_params.d1.query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances",
                account_id=account_id,
                namespace=namespace,
            ),
            body=await async_maybe_transform(
                {
                    "id": id,
                    "ai_gateway_id": ai_gateway_id,
                    "aisearch_model": aisearch_model,
                    "cache": cache,
                    "cache_threshold": cache_threshold,
                    "cache_ttl": cache_ttl,
                    "chunk": chunk,
                    "chunk_overlap": chunk_overlap,
                    "chunk_size": chunk_size,
                    "custom_metadata": custom_metadata,
                    "embedding_model": embedding_model,
                    "fusion_method": fusion_method,
                    "hybrid_search_enabled": hybrid_search_enabled,
                    "index_method": index_method,
                    "indexing_options": indexing_options,
                    "max_num_results": max_num_results,
                    "metadata": metadata,
                    "public_endpoint_params": public_endpoint_params,
                    "reranking": reranking,
                    "reranking_model": reranking_model,
                    "retrieval_options": retrieval_options,
                    "rewrite_model": rewrite_model,
                    "rewrite_query": rewrite_query,
                    "score_threshold": score_threshold,
                    "source": source,
                    "source_params": source_params,
                    "sync_interval": sync_interval,
                    "token_id": token_id,
                    "type": type,
                },
                instance_create_params.InstanceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceCreateResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceCreateResponse], ResultWrapper[InstanceCreateResponse]),
        )

    async def update(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        ai_gateway_id: Optional[str] | Omit = omit,
        aisearch_model: Optional[str] | Omit = omit,
        cache: bool | Omit = omit,
        cache_threshold: Literal["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]
        | Omit = omit,
        cache_ttl: Literal[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400] | Omit = omit,
        chunk: bool | Omit = omit,
        chunk_overlap: int | Omit = omit,
        chunk_size: int | Omit = omit,
        custom_metadata: Iterable[instance_update_params.CustomMetadata] | Omit = omit,
        embedding_model: Optional[str] | Omit = omit,
        fusion_method: Literal["max", "rrf"] | Omit = omit,
        index_method: instance_update_params.IndexMethod | Omit = omit,
        indexing_options: Optional[instance_update_params.IndexingOptions] | Omit = omit,
        max_num_results: int | Omit = omit,
        metadata: instance_update_params.Metadata | Omit = omit,
        paused: bool | Omit = omit,
        public_endpoint_params: instance_update_params.PublicEndpointParams | Omit = omit,
        reranking: bool | Omit = omit,
        reranking_model: Optional[str] | Omit = omit,
        retrieval_options: Optional[instance_update_params.RetrievalOptions] | Omit = omit,
        rewrite_model: Optional[str] | Omit = omit,
        rewrite_query: bool | Omit = omit,
        score_threshold: float | Omit = omit,
        source: Optional[str] | Omit = omit,
        source_params: Optional[instance_update_params.SourceParams] | Omit = omit,
        summarization: bool | Omit = omit,
        summarization_model: Optional[str] | Omit = omit,
        sync_interval: Literal[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400] | Omit = omit,
        system_prompt_aisearch: Optional[str] | Omit = omit,
        system_prompt_index_summarization: Optional[str] | Omit = omit,
        system_prompt_rewrite_query: Optional[str] | Omit = omit,
        token_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceUpdateResponse:
        """
        Updates the configuration of an AI Search instance.

        Args:
          aisearch_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          cache_ttl: Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600
              (1h), 7200 (2h), 21600 (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200
              (72h), 518400 (6d).

          index_method: Controls which storage backends indexing uses. Defaults to vector and keyword
              indexing for new instances. When set, both vector and keyword are required.

          rewrite_model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          score_threshold: Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.

          source: The R2 bucket name for r2, the website URL for web-crawler, or the D1 database
              ID (UUID) for d1. A d1 instance also requires token_id, and the token needs D1
              Read permission. The d1 database cannot be changed after creation.

          summarization: Deprecated and ignored during indexing and search; changing it still re-indexes
              existing files on the next sync. Use indexing_options.file_summary instead.

          summarization_model: Deprecated and ignored during indexing and search; changing it still re-indexes
              existing files on the next sync. Use indexing_options.file_summary instead.

          sync_interval: Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800
              (30min), 3600 (1h), 7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h).
              Defaults to 86400 (24h).

          system_prompt_index_summarization: Deprecated and has no effect. Use indexing_options.file_summary instead.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=await async_maybe_transform(
                {
                    "ai_gateway_id": ai_gateway_id,
                    "aisearch_model": aisearch_model,
                    "cache": cache,
                    "cache_threshold": cache_threshold,
                    "cache_ttl": cache_ttl,
                    "chunk": chunk,
                    "chunk_overlap": chunk_overlap,
                    "chunk_size": chunk_size,
                    "custom_metadata": custom_metadata,
                    "embedding_model": embedding_model,
                    "fusion_method": fusion_method,
                    "index_method": index_method,
                    "indexing_options": indexing_options,
                    "max_num_results": max_num_results,
                    "metadata": metadata,
                    "paused": paused,
                    "public_endpoint_params": public_endpoint_params,
                    "reranking": reranking,
                    "reranking_model": reranking_model,
                    "retrieval_options": retrieval_options,
                    "rewrite_model": rewrite_model,
                    "rewrite_query": rewrite_query,
                    "score_threshold": score_threshold,
                    "source": source,
                    "source_params": source_params,
                    "summarization": summarization,
                    "summarization_model": summarization_model,
                    "sync_interval": sync_interval,
                    "system_prompt_aisearch": system_prompt_aisearch,
                    "system_prompt_index_summarization": system_prompt_index_summarization,
                    "system_prompt_rewrite_query": system_prompt_rewrite_query,
                    "token_id": token_id,
                },
                instance_update_params.InstanceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceUpdateResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceUpdateResponse], ResultWrapper[InstanceUpdateResponse]),
        )

    def list(
        self,
        namespace: str,
        *,
        account_id: str,
        hostname: str | Omit = omit,
        order_by: Literal["created_at"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[InstanceListResponse, AsyncV4PagePaginationArray[InstanceListResponse]]:
        """
        Lists all AI Search instances in the account.

        Args:
          hostname: Return only instances with this exact Search for Agents hostname
              (case-insensitive).

          order_by: Field to order results by.

          order_by_direction: Order direction.

          page: Page number (1-indexed).

          per_page: Number of results per page.

          search: Filter instances whose id contains this string (case-insensitive).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get_api_list(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances",
                account_id=account_id,
                namespace=namespace,
            ),
            page=AsyncV4PagePaginationArray[InstanceListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "hostname": hostname,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    instance_list_params.InstanceListParams,
                ),
            ),
            model=InstanceListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceDeleteResponse:
        """
        Deletes an AI Search instance and all its indexed data permanently.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceDeleteResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceDeleteResponse], ResultWrapper[InstanceDeleteResponse]),
        )

    async def chat_completions(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        messages: Iterable[instance_chat_completions_params.Message],
        aisearch_options: instance_chat_completions_params.AISearchOptions | Omit = omit,
        model: str | Omit = omit,
        stream: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceChatCompletionsResponse:
        """
        Performs a chat completion request against an AI Search instance, using indexed
        content as context for generating responses.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          model: A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat
              Completions API. An empty string uses the configured or default model.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/chat/completions",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=await async_maybe_transform(
                {
                    "messages": messages,
                    "aisearch_options": aisearch_options,
                    "model": model,
                    "stream": stream,
                },
                instance_chat_completions_params.InstanceChatCompletionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InstanceChatCompletionsResponse,
        )

    async def move(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        new_namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """
        Moves an instance from its current namespace to the specified target namespace.
        Use 'default' with --destination-namespace to move the instance back to the
        default namespace. Fails with 400 if the target namespace already has an
        instance with the same id (ids must be unique within a namespace — the same id
        can exist in different namespaces).

        Args:
          namespace: Current namespace of the instance.

          id: Instance id.

          new_namespace: Target namespace to move the instance into.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=await async_maybe_transform({"new_namespace": new_namespace}, instance_move_params.InstanceMoveParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[object]._unwrapper,
            ),
            cast_to=cast(Type[object], ResultWrapper[object]),
        )

    async def read(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceReadResponse:
        """
        Retrieve the configuration and status of an AI Search instance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceReadResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceReadResponse], ResultWrapper[InstanceReadResponse]),
        )

    async def search(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        aisearch_options: instance_search_params.AISearchOptions | Omit = omit,
        messages: Iterable[instance_search_params.Message] | Omit = omit,
        query: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceSearchResponse:
        """
        Executes a semantic search query against an AI Search instance to find relevant
        indexed content.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          messages: OpenAI-compatible message array. For multimodal queries, set the last user
              message's `content` to an array of typed parts:
              `[{type:'text', text:'…'}, {type:'image_url', image_url:{url:'…'}}]`. Image
              inputs require the RAG's embedding_model to declare 'image' in
              supported_modalities.

          query: A simple text query string. Alternative to 'messages' — provide either this or
              'messages', not both.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/search",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            body=await async_maybe_transform(
                {
                    "aisearch_options": aisearch_options,
                    "messages": messages,
                    "query": query,
                },
                instance_search_params.InstanceSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceSearchResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceSearchResponse], ResultWrapper[InstanceSearchResponse]),
        )

    async def stats(
        self,
        id: str,
        *,
        account_id: str,
        namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InstanceStatsResponse:
        """
        Retrieve usage and indexing statistics for an AI Search instance.

        Args:
          id: AI Search instance ID. Lowercase alphanumeric, hyphens, and underscores.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}/stats",
                account_id=account_id,
                namespace=namespace,
                id=id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[InstanceStatsResponse]._unwrapper,
            ),
            cast_to=cast(Type[InstanceStatsResponse], ResultWrapper[InstanceStatsResponse]),
        )


class InstancesResourceWithRawResponse:
    def __init__(self, instances: InstancesResource) -> None:
        self._instances = instances

        self.create = to_raw_response_wrapper(
            instances.create,
        )
        self.update = to_raw_response_wrapper(
            instances.update,
        )
        self.list = to_raw_response_wrapper(
            instances.list,
        )
        self.delete = to_raw_response_wrapper(
            instances.delete,
        )
        self.chat_completions = to_raw_response_wrapper(
            instances.chat_completions,
        )
        self.move = to_raw_response_wrapper(
            instances.move,
        )
        self.read = to_raw_response_wrapper(
            instances.read,
        )
        self.search = to_raw_response_wrapper(
            instances.search,
        )
        self.stats = to_raw_response_wrapper(
            instances.stats,
        )

    @cached_property
    def jobs(self) -> JobsResourceWithRawResponse:
        return JobsResourceWithRawResponse(self._instances.jobs)

    @cached_property
    def items(self) -> ItemsResourceWithRawResponse:
        return ItemsResourceWithRawResponse(self._instances.items)


class AsyncInstancesResourceWithRawResponse:
    def __init__(self, instances: AsyncInstancesResource) -> None:
        self._instances = instances

        self.create = async_to_raw_response_wrapper(
            instances.create,
        )
        self.update = async_to_raw_response_wrapper(
            instances.update,
        )
        self.list = async_to_raw_response_wrapper(
            instances.list,
        )
        self.delete = async_to_raw_response_wrapper(
            instances.delete,
        )
        self.chat_completions = async_to_raw_response_wrapper(
            instances.chat_completions,
        )
        self.move = async_to_raw_response_wrapper(
            instances.move,
        )
        self.read = async_to_raw_response_wrapper(
            instances.read,
        )
        self.search = async_to_raw_response_wrapper(
            instances.search,
        )
        self.stats = async_to_raw_response_wrapper(
            instances.stats,
        )

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithRawResponse:
        return AsyncJobsResourceWithRawResponse(self._instances.jobs)

    @cached_property
    def items(self) -> AsyncItemsResourceWithRawResponse:
        return AsyncItemsResourceWithRawResponse(self._instances.items)


class InstancesResourceWithStreamingResponse:
    def __init__(self, instances: InstancesResource) -> None:
        self._instances = instances

        self.create = to_streamed_response_wrapper(
            instances.create,
        )
        self.update = to_streamed_response_wrapper(
            instances.update,
        )
        self.list = to_streamed_response_wrapper(
            instances.list,
        )
        self.delete = to_streamed_response_wrapper(
            instances.delete,
        )
        self.chat_completions = to_streamed_response_wrapper(
            instances.chat_completions,
        )
        self.move = to_streamed_response_wrapper(
            instances.move,
        )
        self.read = to_streamed_response_wrapper(
            instances.read,
        )
        self.search = to_streamed_response_wrapper(
            instances.search,
        )
        self.stats = to_streamed_response_wrapper(
            instances.stats,
        )

    @cached_property
    def jobs(self) -> JobsResourceWithStreamingResponse:
        return JobsResourceWithStreamingResponse(self._instances.jobs)

    @cached_property
    def items(self) -> ItemsResourceWithStreamingResponse:
        return ItemsResourceWithStreamingResponse(self._instances.items)


class AsyncInstancesResourceWithStreamingResponse:
    def __init__(self, instances: AsyncInstancesResource) -> None:
        self._instances = instances

        self.create = async_to_streamed_response_wrapper(
            instances.create,
        )
        self.update = async_to_streamed_response_wrapper(
            instances.update,
        )
        self.list = async_to_streamed_response_wrapper(
            instances.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            instances.delete,
        )
        self.chat_completions = async_to_streamed_response_wrapper(
            instances.chat_completions,
        )
        self.move = async_to_streamed_response_wrapper(
            instances.move,
        )
        self.read = async_to_streamed_response_wrapper(
            instances.read,
        )
        self.search = async_to_streamed_response_wrapper(
            instances.search,
        )
        self.stats = async_to_streamed_response_wrapper(
            instances.stats,
        )

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithStreamingResponse:
        return AsyncJobsResourceWithStreamingResponse(self._instances.jobs)

    @cached_property
    def items(self) -> AsyncItemsResourceWithStreamingResponse:
        return AsyncItemsResourceWithStreamingResponse(self._instances.items)
