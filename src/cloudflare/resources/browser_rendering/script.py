# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, cast
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import ResultWrapper
from ..._base_client import make_request_options
from ...types.browser_rendering import script_create_params, script_execute_params
from ...types.browser_rendering.script_create_response import ScriptCreateResponse
from ...types.browser_rendering.script_execute_response import ScriptExecuteResponse

__all__ = ["ScriptResource", "AsyncScriptResource"]


class ScriptResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ScriptResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return ScriptResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ScriptResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return ScriptResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        account_id: str,
        code: str,
        browser: Literal["kitesurf"] | Omit = omit,
        keep_alive: float | Omit = omit,
        lab: bool | Omit = omit,
        recording: bool | Omit = omit,
        library: Literal["playwright", "puppeteer"] | Omit = omit,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScriptCreateResponse:
        """Acquires a browser session and runs the provided code in it.

        The session stays
        open for reuse; close it with `DELETE /devtools/browser/:sessionId` or
        `browser.close()`, otherwise it ends at the idle timeout.

        Args:
          account_id: Account ID.

          code: Function body executed against the selected library's runner.

          browser: Rendering backend for this script. Set to `kitesurf` to run it on Kitesurf
              (beta), which supports CDP only and rejects `keep_alive`, `lab` and `recording`.

          keep_alive: Keep-alive time in milliseconds

          lab: Use experimental browser.

          recording: Record the browser session. Retrieve it with `GET /recording/:session_id`.

          library: Library the script runs with. Defaults to raw CDP when omitted.

          api_timeout: Maximum script run time in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            ScriptCreateResponse,
            self._post(
                path_template("/accounts/{account_id}/browser-rendering/script", account_id=account_id),
                body=maybe_transform(
                    {
                        "code": code,
                        "library": library,
                        "api_timeout": api_timeout,
                    },
                    script_create_params.ScriptCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=maybe_transform(
                        {
                            "browser": browser,
                            "keep_alive": keep_alive,
                            "lab": lab,
                            "recording": recording,
                        },
                        script_create_params.ScriptCreateParams,
                    ),
                    post_parser=ResultWrapper[ScriptCreateResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[ScriptCreateResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def execute(
        self,
        session_id: str,
        *,
        account_id: str,
        code: str,
        library: Literal["playwright", "puppeteer"] | Omit = omit,
        target_id: str | Omit = omit,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScriptExecuteResponse:
        """Runs the provided code in an existing browser session.

        The session stays open;
        close it with `DELETE /devtools/browser/:sessionId` or `browser.close()`,
        otherwise it ends at the idle timeout.

        Args:
          account_id: Account ID.

          session_id: Browser session ID

          code: Function body executed against the selected library's runner.

          library: Library the script runs with. Defaults to raw CDP when omitted.

          target_id: Page target the script attaches to. Defaults to the session's first page.

          api_timeout: Maximum script run time in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return cast(
            ScriptExecuteResponse,
            self._post(
                path_template(
                    "/accounts/{account_id}/browser-rendering/script/{session_id}",
                    account_id=account_id,
                    session_id=session_id,
                ),
                body=maybe_transform(
                    {
                        "code": code,
                        "library": library,
                        "target_id": target_id,
                        "api_timeout": api_timeout,
                    },
                    script_execute_params.ScriptExecuteParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    post_parser=ResultWrapper[ScriptExecuteResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[ScriptExecuteResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class AsyncScriptResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncScriptResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncScriptResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncScriptResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncScriptResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        account_id: str,
        code: str,
        browser: Literal["kitesurf"] | Omit = omit,
        keep_alive: float | Omit = omit,
        lab: bool | Omit = omit,
        recording: bool | Omit = omit,
        library: Literal["playwright", "puppeteer"] | Omit = omit,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScriptCreateResponse:
        """Acquires a browser session and runs the provided code in it.

        The session stays
        open for reuse; close it with `DELETE /devtools/browser/:sessionId` or
        `browser.close()`, otherwise it ends at the idle timeout.

        Args:
          account_id: Account ID.

          code: Function body executed against the selected library's runner.

          browser: Rendering backend for this script. Set to `kitesurf` to run it on Kitesurf
              (beta), which supports CDP only and rejects `keep_alive`, `lab` and `recording`.

          keep_alive: Keep-alive time in milliseconds

          lab: Use experimental browser.

          recording: Record the browser session. Retrieve it with `GET /recording/:session_id`.

          library: Library the script runs with. Defaults to raw CDP when omitted.

          api_timeout: Maximum script run time in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return cast(
            ScriptCreateResponse,
            await self._post(
                path_template("/accounts/{account_id}/browser-rendering/script", account_id=account_id),
                body=await async_maybe_transform(
                    {
                        "code": code,
                        "library": library,
                        "api_timeout": api_timeout,
                    },
                    script_create_params.ScriptCreateParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    query=await async_maybe_transform(
                        {
                            "browser": browser,
                            "keep_alive": keep_alive,
                            "lab": lab,
                            "recording": recording,
                        },
                        script_create_params.ScriptCreateParams,
                    ),
                    post_parser=ResultWrapper[ScriptCreateResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[ScriptCreateResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def execute(
        self,
        session_id: str,
        *,
        account_id: str,
        code: str,
        library: Literal["playwright", "puppeteer"] | Omit = omit,
        target_id: str | Omit = omit,
        api_timeout: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ScriptExecuteResponse:
        """Runs the provided code in an existing browser session.

        The session stays open;
        close it with `DELETE /devtools/browser/:sessionId` or `browser.close()`,
        otherwise it ends at the idle timeout.

        Args:
          account_id: Account ID.

          session_id: Browser session ID

          code: Function body executed against the selected library's runner.

          library: Library the script runs with. Defaults to raw CDP when omitted.

          target_id: Page target the script attaches to. Defaults to the session's first page.

          api_timeout: Maximum script run time in milliseconds.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return cast(
            ScriptExecuteResponse,
            await self._post(
                path_template(
                    "/accounts/{account_id}/browser-rendering/script/{session_id}",
                    account_id=account_id,
                    session_id=session_id,
                ),
                body=await async_maybe_transform(
                    {
                        "code": code,
                        "library": library,
                        "target_id": target_id,
                        "api_timeout": api_timeout,
                    },
                    script_execute_params.ScriptExecuteParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    post_parser=ResultWrapper[ScriptExecuteResponse]._unwrapper,
                ),
                cast_to=cast(
                    Any, ResultWrapper[ScriptExecuteResponse]
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )


class ScriptResourceWithRawResponse:
    def __init__(self, script: ScriptResource) -> None:
        self._script = script

        self.create = to_raw_response_wrapper(
            script.create,
        )
        self.execute = to_raw_response_wrapper(
            script.execute,
        )


class AsyncScriptResourceWithRawResponse:
    def __init__(self, script: AsyncScriptResource) -> None:
        self._script = script

        self.create = async_to_raw_response_wrapper(
            script.create,
        )
        self.execute = async_to_raw_response_wrapper(
            script.execute,
        )


class ScriptResourceWithStreamingResponse:
    def __init__(self, script: ScriptResource) -> None:
        self._script = script

        self.create = to_streamed_response_wrapper(
            script.create,
        )
        self.execute = to_streamed_response_wrapper(
            script.execute,
        )


class AsyncScriptResourceWithStreamingResponse:
    def __init__(self, script: AsyncScriptResource) -> None:
        self._script = script

        self.create = async_to_streamed_response_wrapper(
            script.create,
        )
        self.execute = async_to_streamed_response_wrapper(
            script.execute,
        )
