# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Type, Iterable, cast
from typing_extensions import Literal

import httpx

from ....._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ....._wrappers import ResultWrapper
from .....pagination import SyncV4PagePaginationArray, AsyncV4PagePaginationArray
from ....._base_client import AsyncPaginator, make_request_options
from .....types.workers.beta.workers import (
    version_get_params,
    version_list_params,
    version_create_params,
    version_profile_params,
)
from .....types.workers.beta.workers.version import Version
from .....types.workers.beta.workers.version_delete_response import VersionDeleteResponse

__all__ = ["VersionsResource", "AsyncVersionsResource"]


class VersionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> VersionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return VersionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VersionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return VersionsResourceWithStreamingResponse(self)

    def create(
        self,
        worker_id: str,
        *,
        account_id: str,
        deploy: bool | Omit = omit,
        annotations: version_create_params.Annotations | Omit = omit,
        assets: version_create_params.Assets | Omit = omit,
        bindings: Iterable[version_create_params.Binding] | Omit = omit,
        cache_options: version_create_params.CacheOptions | Omit = omit,
        compatibility_date: str | Omit = omit,
        compatibility_flags: SequenceNotStr[str] | Omit = omit,
        containers: Iterable[version_create_params.Container] | Omit = omit,
        env: Dict[str, version_create_params.Env] | Omit = omit,
        exports: Dict[str, version_create_params.Exports] | Omit = omit,
        limits: version_create_params.Limits | Omit = omit,
        main_module: str | Omit = omit,
        migrations: version_create_params.Migrations | Omit = omit,
        modules: Iterable[version_create_params.Module] | Omit = omit,
        package_dependencies: Iterable[version_create_params.PackageDependency] | Omit = omit,
        placement: version_create_params.Placement | Omit = omit,
        usage_model: Literal["standard", "bundled", "unbound"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Version:
        """
        Create a new version for a Worker.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          deploy: If true, a deployment will be created that sends 100% of traffic to the new
              version.

          annotations: Metadata about the version.

          assets: Configuration for assets within a Worker.

              [`_headers`](https://developers.cloudflare.com/workers/static-assets/headers/#custom-headers)
              and
              [`_redirects`](https://developers.cloudflare.com/workers/static-assets/redirects/)
              files should be included as modules named `_headers` and `_redirects` with
              content type `text/plain`.

          bindings: Bindings attached to the version, as an array of objects that each name
              themselves. A create or patch request can send `bindings` or `env`, and a read
              returns both. A request that sends both fails with error 10021.

          cache_options: Global CacheW configuration for the Worker. When caching is on, the platform
              provisions a `cloudflare.app` zone for the Worker. A `type: worker` entry in the
              `exports` map can override this value for a single entrypoint.

          compatibility_date: Date indicating targeted support in the Workers runtime. Backwards incompatible
              fixes to the runtime following this date will not affect this Worker.

          compatibility_flags: Enables or disables specific Workers runtime features, such as upcoming features
              or changes outside the `compatibility_date`.

              Responses list only the flags this version sets explicitly and exclude behavior
              that `compatibility_date` enables. Responses omit the field when the list is
              empty, so a missing field means the version sets zero flags.

          containers: List of containers attached to a Worker. Containers can only be attached to
              Durable Object classes of this Worker script.

          env: Bindings attached to the version, as a map from binding name to binding. Each
              value holds the same payload as the matching `bindings` entry, without `name`.
              Reads derive `env` from `bindings`, so the two fields always list the same
              bindings and `env` carries nothing extra. Reads omit secret values in both
              fields.

              A create or patch request can send `env` or `bindings`, and a request that sends
              both fails with error 10021. To copy a version, drop `env` from the read before
              sending it back, and use `inherit` bindings for secrets. In a patch, `env`
              entries merge one binding at a time: set an entry to `null` to remove that
              binding, while a `bindings` array replaces the whole set.

          exports: Declarative exports for the version, including Durable Object classes (with
              their `storage` backend) and named Worker entrypoints. On reads, tombstoned
              lifecycle entries are omitted, so only live exports (`created` and
              `expecting-transfer`) are returned. `exports` and `migrations` are mutually
              exclusive on upload.

          limits: Resource limits enforced at runtime.

          main_module: The name of the main module in the `modules` array (e.g. the name of the module
              that exports a `fetch` handler).

          migrations: Migrations for Durable Objects associated with the version. Migrations are
              applied when the version is deployed.

          modules: Code, sourcemaps, and other content used at runtime.

              Source maps use content type `application/source-map`. Responses include them
              only when requested with `include=modules,sourcemaps`. Workers stores the source
              map fields used to remap stack traces, so a returned source map is equivalent to
              the uploaded file but not byte-identical.

              This includes
              [`_headers`](https://developers.cloudflare.com/workers/static-assets/headers/#custom-headers)
              and
              [`_redirects`](https://developers.cloudflare.com/workers/static-assets/redirects/)
              files used to configure
              [Static Assets](https://developers.cloudflare.com/workers/static-assets/).
              `_headers` and `_redirects` files should be included as modules named `_headers`
              and `_redirects` with content type `text/plain`.

          package_dependencies: The list of npm packages that were installed and used when this Worker version
              was built.

          placement: Configuration for
              [Smart Placement](https://developers.cloudflare.com/workers/configuration/smart-placement).
              Specify mode='smart' for Smart Placement, or one of region/hostname/host.

          usage_model: Usage model for the version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        return self._post(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions",
                account_id=account_id,
                worker_id=worker_id,
            ),
            body=maybe_transform(
                {
                    "annotations": annotations,
                    "assets": assets,
                    "bindings": bindings,
                    "cache_options": cache_options,
                    "compatibility_date": compatibility_date,
                    "compatibility_flags": compatibility_flags,
                    "containers": containers,
                    "env": env,
                    "exports": exports,
                    "limits": limits,
                    "main_module": main_module,
                    "migrations": migrations,
                    "modules": modules,
                    "package_dependencies": package_dependencies,
                    "placement": placement,
                    "usage_model": usage_model,
                },
                version_create_params.VersionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"deploy": deploy}, version_create_params.VersionCreateParams),
                post_parser=ResultWrapper[Version]._unwrapper,
            ),
            cast_to=cast(Type[Version], ResultWrapper[Version]),
        )

    def list(
        self,
        worker_id: str,
        *,
        account_id: str,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncV4PagePaginationArray[Version]:
        """
        List all versions for a Worker.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          page: Current page.

          per_page: Items per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        return self._get_api_list(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions",
                account_id=account_id,
                worker_id=worker_id,
            ),
            page=SyncV4PagePaginationArray[Version],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                    },
                    version_list_params.VersionListParams,
                ),
            ),
            model=Version,
        )

    def delete(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VersionDeleteResponse:
        """
        Delete a Worker version.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          version_id: Identifier for the version, which can be a UUID, a UUID prefix (minimum length
              8), or the literal "latest" to operate on the most recently created version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        return self._delete(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VersionDeleteResponse,
        )

    def get(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        include: Literal["modules", "modules,sourcemaps"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Version:
        """
        Get details about a specific Worker version.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          version_id: Identifier for the version, which can be a UUID, a UUID prefix (minimum length
              8), or the literal "latest" to operate on the most recently created version.

          include: Optional properties to include in the response. `modules` includes the `modules`
              property, which contains code and may add several megabytes to the response
              size. `modules,sourcemaps` also includes the version's source maps in `modules`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        return self._get(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"include": include}, version_get_params.VersionGetParams),
                post_parser=ResultWrapper[Version]._unwrapper,
            ),
            cast_to=cast(Type[Version], ResultWrapper[Version]),
        )

    def profile(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        duration_ms: int,
        actor_id: str | Omit = omit,
        namespace_id: str | Omit = omit,
        profile_type: Literal["cpu", "heap"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Captures a CPU or heap profile from a recently active isolate running the
        specified Worker version. This endpoint requires the Worker profiling feature to
        be enabled for the account.

        Args:
          account_id: Identifier.

          worker_id: Identifies the Worker by ID or name.

          version_id: Identifies the version by UUID or UUID prefix with a minimum length of eight
              characters. Use "latest" to select the most recently created version, which may
              not be deployed. Use "latest-deployed" to profile a version in the active
              deployment. Versions are tried in order of traffic share until one has a loaded
              isolate.

          duration_ms: Profile duration in milliseconds.

          actor_id: Identifies the exact Durable Object actor to profile. Must be specified together
              with namespace_id. The actor must currently be active and running the requested
              version.

          namespace_id: Identifies the Durable Object namespace containing the actor to profile. Must be
              specified together with actor_id.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        extra_headers = {"Accept": "application/protobuf", **(extra_headers or {})}
        return self._post(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}/profile",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            body=maybe_transform(
                {
                    "duration_ms": duration_ms,
                    "actor_id": actor_id,
                    "namespace_id": namespace_id,
                    "profile_type": profile_type,
                },
                version_profile_params.VersionProfileParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BinaryAPIResponse,
        )


class AsyncVersionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncVersionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVersionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVersionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncVersionsResourceWithStreamingResponse(self)

    async def create(
        self,
        worker_id: str,
        *,
        account_id: str,
        deploy: bool | Omit = omit,
        annotations: version_create_params.Annotations | Omit = omit,
        assets: version_create_params.Assets | Omit = omit,
        bindings: Iterable[version_create_params.Binding] | Omit = omit,
        cache_options: version_create_params.CacheOptions | Omit = omit,
        compatibility_date: str | Omit = omit,
        compatibility_flags: SequenceNotStr[str] | Omit = omit,
        containers: Iterable[version_create_params.Container] | Omit = omit,
        env: Dict[str, version_create_params.Env] | Omit = omit,
        exports: Dict[str, version_create_params.Exports] | Omit = omit,
        limits: version_create_params.Limits | Omit = omit,
        main_module: str | Omit = omit,
        migrations: version_create_params.Migrations | Omit = omit,
        modules: Iterable[version_create_params.Module] | Omit = omit,
        package_dependencies: Iterable[version_create_params.PackageDependency] | Omit = omit,
        placement: version_create_params.Placement | Omit = omit,
        usage_model: Literal["standard", "bundled", "unbound"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Version:
        """
        Create a new version for a Worker.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          deploy: If true, a deployment will be created that sends 100% of traffic to the new
              version.

          annotations: Metadata about the version.

          assets: Configuration for assets within a Worker.

              [`_headers`](https://developers.cloudflare.com/workers/static-assets/headers/#custom-headers)
              and
              [`_redirects`](https://developers.cloudflare.com/workers/static-assets/redirects/)
              files should be included as modules named `_headers` and `_redirects` with
              content type `text/plain`.

          bindings: Bindings attached to the version, as an array of objects that each name
              themselves. A create or patch request can send `bindings` or `env`, and a read
              returns both. A request that sends both fails with error 10021.

          cache_options: Global CacheW configuration for the Worker. When caching is on, the platform
              provisions a `cloudflare.app` zone for the Worker. A `type: worker` entry in the
              `exports` map can override this value for a single entrypoint.

          compatibility_date: Date indicating targeted support in the Workers runtime. Backwards incompatible
              fixes to the runtime following this date will not affect this Worker.

          compatibility_flags: Enables or disables specific Workers runtime features, such as upcoming features
              or changes outside the `compatibility_date`.

              Responses list only the flags this version sets explicitly and exclude behavior
              that `compatibility_date` enables. Responses omit the field when the list is
              empty, so a missing field means the version sets zero flags.

          containers: List of containers attached to a Worker. Containers can only be attached to
              Durable Object classes of this Worker script.

          env: Bindings attached to the version, as a map from binding name to binding. Each
              value holds the same payload as the matching `bindings` entry, without `name`.
              Reads derive `env` from `bindings`, so the two fields always list the same
              bindings and `env` carries nothing extra. Reads omit secret values in both
              fields.

              A create or patch request can send `env` or `bindings`, and a request that sends
              both fails with error 10021. To copy a version, drop `env` from the read before
              sending it back, and use `inherit` bindings for secrets. In a patch, `env`
              entries merge one binding at a time: set an entry to `null` to remove that
              binding, while a `bindings` array replaces the whole set.

          exports: Declarative exports for the version, including Durable Object classes (with
              their `storage` backend) and named Worker entrypoints. On reads, tombstoned
              lifecycle entries are omitted, so only live exports (`created` and
              `expecting-transfer`) are returned. `exports` and `migrations` are mutually
              exclusive on upload.

          limits: Resource limits enforced at runtime.

          main_module: The name of the main module in the `modules` array (e.g. the name of the module
              that exports a `fetch` handler).

          migrations: Migrations for Durable Objects associated with the version. Migrations are
              applied when the version is deployed.

          modules: Code, sourcemaps, and other content used at runtime.

              Source maps use content type `application/source-map`. Responses include them
              only when requested with `include=modules,sourcemaps`. Workers stores the source
              map fields used to remap stack traces, so a returned source map is equivalent to
              the uploaded file but not byte-identical.

              This includes
              [`_headers`](https://developers.cloudflare.com/workers/static-assets/headers/#custom-headers)
              and
              [`_redirects`](https://developers.cloudflare.com/workers/static-assets/redirects/)
              files used to configure
              [Static Assets](https://developers.cloudflare.com/workers/static-assets/).
              `_headers` and `_redirects` files should be included as modules named `_headers`
              and `_redirects` with content type `text/plain`.

          package_dependencies: The list of npm packages that were installed and used when this Worker version
              was built.

          placement: Configuration for
              [Smart Placement](https://developers.cloudflare.com/workers/configuration/smart-placement).
              Specify mode='smart' for Smart Placement, or one of region/hostname/host.

          usage_model: Usage model for the version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        return await self._post(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions",
                account_id=account_id,
                worker_id=worker_id,
            ),
            body=await async_maybe_transform(
                {
                    "annotations": annotations,
                    "assets": assets,
                    "bindings": bindings,
                    "cache_options": cache_options,
                    "compatibility_date": compatibility_date,
                    "compatibility_flags": compatibility_flags,
                    "containers": containers,
                    "env": env,
                    "exports": exports,
                    "limits": limits,
                    "main_module": main_module,
                    "migrations": migrations,
                    "modules": modules,
                    "package_dependencies": package_dependencies,
                    "placement": placement,
                    "usage_model": usage_model,
                },
                version_create_params.VersionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"deploy": deploy}, version_create_params.VersionCreateParams),
                post_parser=ResultWrapper[Version]._unwrapper,
            ),
            cast_to=cast(Type[Version], ResultWrapper[Version]),
        )

    def list(
        self,
        worker_id: str,
        *,
        account_id: str,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Version, AsyncV4PagePaginationArray[Version]]:
        """
        List all versions for a Worker.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          page: Current page.

          per_page: Items per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        return self._get_api_list(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions",
                account_id=account_id,
                worker_id=worker_id,
            ),
            page=AsyncV4PagePaginationArray[Version],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                    },
                    version_list_params.VersionListParams,
                ),
            ),
            model=Version,
        )

    async def delete(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VersionDeleteResponse:
        """
        Delete a Worker version.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          version_id: Identifier for the version, which can be a UUID, a UUID prefix (minimum length
              8), or the literal "latest" to operate on the most recently created version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        return await self._delete(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VersionDeleteResponse,
        )

    async def get(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        include: Literal["modules", "modules,sourcemaps"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Version:
        """
        Get details about a specific Worker version.

        Args:
          account_id: Identifier.

          worker_id: Identifier for the Worker, which can be ID or name.

          version_id: Identifier for the version, which can be a UUID, a UUID prefix (minimum length
              8), or the literal "latest" to operate on the most recently created version.

          include: Optional properties to include in the response. `modules` includes the `modules`
              property, which contains code and may add several megabytes to the response
              size. `modules,sourcemaps` also includes the version's source maps in `modules`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        return await self._get(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"include": include}, version_get_params.VersionGetParams),
                post_parser=ResultWrapper[Version]._unwrapper,
            ),
            cast_to=cast(Type[Version], ResultWrapper[Version]),
        )

    async def profile(
        self,
        version_id: str,
        *,
        account_id: str,
        worker_id: str,
        duration_ms: int,
        actor_id: str | Omit = omit,
        namespace_id: str | Omit = omit,
        profile_type: Literal["cpu", "heap"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Captures a CPU or heap profile from a recently active isolate running the
        specified Worker version. This endpoint requires the Worker profiling feature to
        be enabled for the account.

        Args:
          account_id: Identifier.

          worker_id: Identifies the Worker by ID or name.

          version_id: Identifies the version by UUID or UUID prefix with a minimum length of eight
              characters. Use "latest" to select the most recently created version, which may
              not be deployed. Use "latest-deployed" to profile a version in the active
              deployment. Versions are tried in order of traffic share until one has a loaded
              isolate.

          duration_ms: Profile duration in milliseconds.

          actor_id: Identifies the exact Durable Object actor to profile. Must be specified together
              with namespace_id. The actor must currently be active and running the requested
              version.

          namespace_id: Identifies the Durable Object namespace containing the actor to profile. Must be
              specified together with actor_id.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not worker_id:
            raise ValueError(f"Expected a non-empty value for `worker_id` but received {worker_id!r}")
        if not version_id:
            raise ValueError(f"Expected a non-empty value for `version_id` but received {version_id!r}")
        extra_headers = {"Accept": "application/protobuf", **(extra_headers or {})}
        return await self._post(
            path_template(
                "/accounts/{account_id}/workers/workers/{worker_id}/versions/{version_id}/profile",
                account_id=account_id,
                worker_id=worker_id,
                version_id=version_id,
            ),
            body=await async_maybe_transform(
                {
                    "duration_ms": duration_ms,
                    "actor_id": actor_id,
                    "namespace_id": namespace_id,
                    "profile_type": profile_type,
                },
                version_profile_params.VersionProfileParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AsyncBinaryAPIResponse,
        )


class VersionsResourceWithRawResponse:
    def __init__(self, versions: VersionsResource) -> None:
        self._versions = versions

        self.create = to_raw_response_wrapper(
            versions.create,
        )
        self.list = to_raw_response_wrapper(
            versions.list,
        )
        self.delete = to_raw_response_wrapper(
            versions.delete,
        )
        self.get = to_raw_response_wrapper(
            versions.get,
        )
        self.profile = to_custom_raw_response_wrapper(
            versions.profile,
            BinaryAPIResponse,
        )


class AsyncVersionsResourceWithRawResponse:
    def __init__(self, versions: AsyncVersionsResource) -> None:
        self._versions = versions

        self.create = async_to_raw_response_wrapper(
            versions.create,
        )
        self.list = async_to_raw_response_wrapper(
            versions.list,
        )
        self.delete = async_to_raw_response_wrapper(
            versions.delete,
        )
        self.get = async_to_raw_response_wrapper(
            versions.get,
        )
        self.profile = async_to_custom_raw_response_wrapper(
            versions.profile,
            AsyncBinaryAPIResponse,
        )


class VersionsResourceWithStreamingResponse:
    def __init__(self, versions: VersionsResource) -> None:
        self._versions = versions

        self.create = to_streamed_response_wrapper(
            versions.create,
        )
        self.list = to_streamed_response_wrapper(
            versions.list,
        )
        self.delete = to_streamed_response_wrapper(
            versions.delete,
        )
        self.get = to_streamed_response_wrapper(
            versions.get,
        )
        self.profile = to_custom_streamed_response_wrapper(
            versions.profile,
            StreamedBinaryAPIResponse,
        )


class AsyncVersionsResourceWithStreamingResponse:
    def __init__(self, versions: AsyncVersionsResource) -> None:
        self._versions = versions

        self.create = async_to_streamed_response_wrapper(
            versions.create,
        )
        self.list = async_to_streamed_response_wrapper(
            versions.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            versions.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            versions.get,
        )
        self.profile = async_to_custom_streamed_response_wrapper(
            versions.profile,
            AsyncStreamedBinaryAPIResponse,
        )
