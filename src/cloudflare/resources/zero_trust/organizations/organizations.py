# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Type, Optional, cast

import httpx

from .doh import (
    DOHResource,
    AsyncDOHResource,
    DOHResourceWithRawResponse,
    AsyncDOHResourceWithRawResponse,
    DOHResourceWithStreamingResponse,
    AsyncDOHResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import ResultWrapper
from .trust_settings import (
    TrustSettingsResource,
    AsyncTrustSettingsResource,
    TrustSettingsResourceWithRawResponse,
    AsyncTrustSettingsResourceWithRawResponse,
    TrustSettingsResourceWithStreamingResponse,
    AsyncTrustSettingsResourceWithStreamingResponse,
)
from ...._base_client import make_request_options
from ....types.zero_trust import (
    organization_create_params,
    organization_update_params,
    organization_revoke_users_params,
)
from ....types.zero_trust.organization import Organization
from ....types.zero_trust.login_design_param import LoginDesignParam
from ....types.zero_trust.organization_list_response import OrganizationListResponse
from ....types.zero_trust.organization_revoke_users_response import OrganizationRevokeUsersResponse

__all__ = ["OrganizationsResource", "AsyncOrganizationsResource"]


class OrganizationsResource(SyncAPIResource):
    @cached_property
    def doh(self) -> DOHResource:
        return DOHResource(self._client)

    @cached_property
    def trust_settings(self) -> TrustSettingsResource:
        return TrustSettingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> OrganizationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return OrganizationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> OrganizationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return OrganizationsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        allow_authenticate_via_warp: bool | Omit = omit,
        auth_domain: str | Omit = omit,
        auto_redirect_to_identity: bool | Omit = omit,
        deny_unmatched_requests: bool | Omit = omit,
        deny_unmatched_requests_exempted_zone_names: SequenceNotStr[str] | Omit = omit,
        disable_end_user_app_creation: bool | Omit = omit,
        is_ui_read_only: bool | Omit = omit,
        login_design: LoginDesignParam | Omit = omit,
        mfa_config: organization_create_params.MfaConfig | Omit = omit,
        mfa_piv_key_requirements: organization_create_params.MfaPivKeyRequirements | Omit = omit,
        mfa_required_for_all_apps: bool | Omit = omit,
        name: str | Omit = omit,
        service_token_inactivity: organization_create_params.ServiceTokenInactivity | Omit = omit,
        session_duration: str | Omit = omit,
        strict_service_token_auth: bool | Omit = omit,
        ui_read_only_toggle_reason: str | Omit = omit,
        user_seat_expiration_inactive_time: str | Omit = omit,
        warp_auth_non_browser_401: bool | Omit = omit,
        warp_auth_session_duration: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[Organization]:
        """
        Sets up a Zero Trust organization for your account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          allow_authenticate_via_warp: When set to true, users can authenticate via WARP for any application in your
              organization. Application settings will take precedence over this value.

          auth_domain: The unique subdomain assigned to your Zero Trust organization. If omitted on
              creation, a unique subdomain is auto-generated in the format
              `adjective-noun-hex4` (e.g. `frosty-moon-7a3b.cloudflareaccess.com`).

          auto_redirect_to_identity: When set to `true`, users skip the identity provider selection step during
              login.

          deny_unmatched_requests: Determines whether to deny all requests to Cloudflare-protected resources that
              lack an associated Access application. If enabled, you must explicitly configure
              an Access application and policy to allow traffic to your Cloudflare-protected
              resources. For domains you want to be public across all subdomains, add the
              domain to the `deny_unmatched_requests_exempted_zone_names` array.

          deny_unmatched_requests_exempted_zone_names: Contains zone names to exempt from the `deny_unmatched_requests` feature.
              Requests to a subdomain in an exempted zone will block unauthenticated traffic
              by default if there is a configured Access application and policy that matches
              the request.

          disable_end_user_app_creation: Whether creation of end user applications is disabled for this organization.

          is_ui_read_only: Lock all settings as Read-Only in the Dashboard, regardless of user permission.
              Updates may only be made via the API or Terraform for this account when enabled.

          mfa_config: Configures multi-factor authentication (MFA) settings for an organization.

          mfa_piv_key_requirements: Configures PIV key requirements for MFA using hardware security keys.

          mfa_required_for_all_apps: Determines whether global MFA settings apply to applications by default. The
              organization must have MFA enabled with at least one authentication method and a
              session duration configured. Note: 'allowed_authenticators' cannot contain only
              the infrastructure SSH authenticators ('piv_key' and 'ssh_fido2_key') if the
              organization has any non-infrastructure applications.

          name: The name of your Zero Trust organization. When omitted on creation, defaults to
              the provided auth_domain; when both are omitted, defaults to the auto-generated
              subdomain slug (e.g. frosty-moon-7a3b).

          service_token_inactivity: Configures automatic enforcement for inactive service tokens. A service token is
              inactive if no policy references it, and it has not successfully authenticated
              with an Access application during the selected inactivity period. This setting
              applies to every service token in your Zero Trust account.

          session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `300ms` or `2h45m`. Valid time units are: ns, us (or µs), ms, s, m,
              h.

          strict_service_token_auth: Enables new behaviors for requests made with Access service tokens. Unauthorized
              requests emit audit logs, and return a 401 or 403 status code in the response
              instead of redirecting to the login page. Successful requests no longer receive
              a CF_Authorization cookie in the response. Zero Trust organizations created on
              or after October 5, 2026 will have this setting enabled by default, and cannot
              disable it.

          ui_read_only_toggle_reason: A description of the reason why the UI read only field is being toggled.

          user_seat_expiration_inactive_time: The amount of time a user seat is inactive before it expires. When the user seat
              exceeds the set time of inactivity, the user is removed as an active seat and no
              longer counts against your Teams seat count. Minimum value for this setting is 1
              month (730h). Must be in the format `300ms` or `2h45m`. Valid time units are:
              `ns`, `us` (or `µs`), `ms`, `s`, `m`, `h`.

          warp_auth_non_browser_401: When enabled, unsuccessful WARP authentication requests with a non-HTML Accept
              header return a 401 response instead of redirecting to the login page.

          warp_auth_session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `30m` or `2h45m`. Valid time units are: m, h.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=maybe_transform(
                {
                    "allow_authenticate_via_warp": allow_authenticate_via_warp,
                    "auth_domain": auth_domain,
                    "auto_redirect_to_identity": auto_redirect_to_identity,
                    "deny_unmatched_requests": deny_unmatched_requests,
                    "deny_unmatched_requests_exempted_zone_names": deny_unmatched_requests_exempted_zone_names,
                    "disable_end_user_app_creation": disable_end_user_app_creation,
                    "is_ui_read_only": is_ui_read_only,
                    "login_design": login_design,
                    "mfa_config": mfa_config,
                    "mfa_piv_key_requirements": mfa_piv_key_requirements,
                    "mfa_required_for_all_apps": mfa_required_for_all_apps,
                    "name": name,
                    "service_token_inactivity": service_token_inactivity,
                    "session_duration": session_duration,
                    "strict_service_token_auth": strict_service_token_auth,
                    "ui_read_only_toggle_reason": ui_read_only_toggle_reason,
                    "user_seat_expiration_inactive_time": user_seat_expiration_inactive_time,
                    "warp_auth_non_browser_401": warp_auth_non_browser_401,
                    "warp_auth_session_duration": warp_auth_session_duration,
                },
                organization_create_params.OrganizationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[Organization]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[Organization]], ResultWrapper[Organization]),
        )

    def update(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        allow_authenticate_via_warp: bool | Omit = omit,
        auth_domain: str | Omit = omit,
        auto_redirect_to_identity: bool | Omit = omit,
        custom_pages: organization_update_params.CustomPages | Omit = omit,
        deny_unmatched_requests: bool | Omit = omit,
        deny_unmatched_requests_exempted_zone_names: SequenceNotStr[str] | Omit = omit,
        disable_end_user_app_creation: bool | Omit = omit,
        is_ui_read_only: bool | Omit = omit,
        login_design: LoginDesignParam | Omit = omit,
        mfa_config: organization_update_params.MfaConfig | Omit = omit,
        mfa_piv_key_requirements: organization_update_params.MfaPivKeyRequirements | Omit = omit,
        mfa_required_for_all_apps: bool | Omit = omit,
        name: str | Omit = omit,
        service_token_inactivity: organization_update_params.ServiceTokenInactivity | Omit = omit,
        session_duration: str | Omit = omit,
        strict_service_token_auth: bool | Omit = omit,
        ui_read_only_toggle_reason: str | Omit = omit,
        user_seat_expiration_inactive_time: str | Omit = omit,
        warp_auth_non_browser_401: bool | Omit = omit,
        warp_auth_session_duration: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[Organization]:
        """
        Updates the configuration for your Zero Trust organization.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          allow_authenticate_via_warp: When set to true, users can authenticate via WARP for any application in your
              organization. Application settings will take precedence over this value.

          auth_domain: The unique subdomain assigned to your Zero Trust organization. If omitted on
              creation, a unique subdomain is auto-generated in the format
              `adjective-noun-hex4` (e.g. `frosty-moon-7a3b.cloudflareaccess.com`).

          auto_redirect_to_identity: When set to `true`, users skip the identity provider selection step during
              login.

          deny_unmatched_requests: Determines whether to deny all requests to Cloudflare-protected resources that
              lack an associated Access application. If enabled, you must explicitly configure
              an Access application and policy to allow traffic to your Cloudflare-protected
              resources. For domains you want to be public across all subdomains, add the
              domain to the `deny_unmatched_requests_exempted_zone_names` array.

          deny_unmatched_requests_exempted_zone_names: Contains zone names to exempt from the `deny_unmatched_requests` feature.
              Requests to a subdomain in an exempted zone will block unauthenticated traffic
              by default if there is a configured Access application and policy that matches
              the request.

          disable_end_user_app_creation: Whether creation of end user applications is disabled for this organization.

          is_ui_read_only: Lock all settings as Read-Only in the Dashboard, regardless of user permission.
              Updates may only be made via the API or Terraform for this account when enabled.

          mfa_config: Configures multi-factor authentication (MFA) settings for an organization.

          mfa_piv_key_requirements: Configures PIV key requirements for MFA using hardware security keys.

          mfa_required_for_all_apps: Determines whether global MFA settings apply to applications by default. The
              organization must have MFA enabled with at least one authentication method and a
              session duration configured. Note: 'allowed_authenticators' cannot contain only
              the infrastructure SSH authenticators ('piv_key' and 'ssh_fido2_key') if the
              organization has any non-infrastructure applications.

          name: The name of your Zero Trust organization. When omitted on creation, defaults to
              the provided auth_domain; when both are omitted, defaults to the auto-generated
              subdomain slug (e.g. frosty-moon-7a3b).

          service_token_inactivity: Configures automatic enforcement for inactive service tokens. A service token is
              inactive if no policy references it, and it has not successfully authenticated
              with an Access application during the selected inactivity period. This setting
              applies to every service token in your Zero Trust account.

          session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `300ms` or `2h45m`. Valid time units are: ns, us (or µs), ms, s, m,
              h.

          strict_service_token_auth: Enables new behaviors for requests made with Access service tokens. Unauthorized
              requests emit audit logs, and return a 401 or 403 status code in the response
              instead of redirecting to the login page. Successful requests no longer receive
              a CF_Authorization cookie in the response. Zero Trust organizations created on
              or after October 5, 2026 will have this setting enabled by default, and cannot
              disable it.

          ui_read_only_toggle_reason: A description of the reason why the UI read only field is being toggled.

          user_seat_expiration_inactive_time: The amount of time a user seat is inactive before it expires. When the user seat
              exceeds the set time of inactivity, the user is removed as an active seat and no
              longer counts against your Teams seat count. Minimum value for this setting is 1
              month (730h). Must be in the format `300ms` or `2h45m`. Valid time units are:
              `ns`, `us` (or `µs`), `ms`, `s`, `m`, `h`.

          warp_auth_non_browser_401: When enabled, unsuccessful WARP authentication requests with a non-HTML Accept
              header return a 401 response instead of redirecting to the login page.

          warp_auth_session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `30m` or `2h45m`. Valid time units are: m, h.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._put(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=maybe_transform(
                {
                    "allow_authenticate_via_warp": allow_authenticate_via_warp,
                    "auth_domain": auth_domain,
                    "auto_redirect_to_identity": auto_redirect_to_identity,
                    "custom_pages": custom_pages,
                    "deny_unmatched_requests": deny_unmatched_requests,
                    "deny_unmatched_requests_exempted_zone_names": deny_unmatched_requests_exempted_zone_names,
                    "disable_end_user_app_creation": disable_end_user_app_creation,
                    "is_ui_read_only": is_ui_read_only,
                    "login_design": login_design,
                    "mfa_config": mfa_config,
                    "mfa_piv_key_requirements": mfa_piv_key_requirements,
                    "mfa_required_for_all_apps": mfa_required_for_all_apps,
                    "name": name,
                    "service_token_inactivity": service_token_inactivity,
                    "session_duration": session_duration,
                    "strict_service_token_auth": strict_service_token_auth,
                    "ui_read_only_toggle_reason": ui_read_only_toggle_reason,
                    "user_seat_expiration_inactive_time": user_seat_expiration_inactive_time,
                    "warp_auth_non_browser_401": warp_auth_non_browser_401,
                    "warp_auth_session_duration": warp_auth_session_duration,
                },
                organization_update_params.OrganizationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[Organization]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[Organization]], ResultWrapper[Organization]),
        )

    def list(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[OrganizationListResponse]:
        """
        Returns the configuration for your Zero Trust organization.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._get(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[OrganizationListResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[OrganizationListResponse]], ResultWrapper[OrganizationListResponse]),
        )

    def revoke_users(
        self,
        *,
        email: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        query_devices: bool | Omit = omit,
        body_devices: bool | Omit = omit,
        user_uid: str | Omit = omit,
        warp_session_reauth: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[OrganizationRevokeUsersResponse]:
        """
        Revokes a user's access across all applications.

        Args:
          email: The email of the user to revoke.

          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          query_devices: When set to `true`, all devices associated with the user will be revoked.

          body_devices: When set to `true`, all devices associated with the user will be revoked.

          user_uid: The uuid of the user to revoke.

          warp_session_reauth: When set to `true`, the user will be required to re-authenticate to WARP for all
              Gateway policies that enforce a WARP client session duration. When `false`, the
              user’s WARP session will remain active

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations/revoke_user",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=maybe_transform(
                {
                    "email": email,
                    "body_devices": body_devices,
                    "user_uid": user_uid,
                    "warp_session_reauth": warp_session_reauth,
                },
                organization_revoke_users_params.OrganizationRevokeUsersParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"query_devices": query_devices}, organization_revoke_users_params.OrganizationRevokeUsersParams
                ),
                post_parser=ResultWrapper[Optional[OrganizationRevokeUsersResponse]]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OrganizationRevokeUsersResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )


class AsyncOrganizationsResource(AsyncAPIResource):
    @cached_property
    def doh(self) -> AsyncDOHResource:
        return AsyncDOHResource(self._client)

    @cached_property
    def trust_settings(self) -> AsyncTrustSettingsResource:
        return AsyncTrustSettingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncOrganizationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#accessing-raw-response-data-eg-headers
        """
        return AsyncOrganizationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncOrganizationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cloudflare/cloudflare-python#with_streaming_response
        """
        return AsyncOrganizationsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        allow_authenticate_via_warp: bool | Omit = omit,
        auth_domain: str | Omit = omit,
        auto_redirect_to_identity: bool | Omit = omit,
        deny_unmatched_requests: bool | Omit = omit,
        deny_unmatched_requests_exempted_zone_names: SequenceNotStr[str] | Omit = omit,
        disable_end_user_app_creation: bool | Omit = omit,
        is_ui_read_only: bool | Omit = omit,
        login_design: LoginDesignParam | Omit = omit,
        mfa_config: organization_create_params.MfaConfig | Omit = omit,
        mfa_piv_key_requirements: organization_create_params.MfaPivKeyRequirements | Omit = omit,
        mfa_required_for_all_apps: bool | Omit = omit,
        name: str | Omit = omit,
        service_token_inactivity: organization_create_params.ServiceTokenInactivity | Omit = omit,
        session_duration: str | Omit = omit,
        strict_service_token_auth: bool | Omit = omit,
        ui_read_only_toggle_reason: str | Omit = omit,
        user_seat_expiration_inactive_time: str | Omit = omit,
        warp_auth_non_browser_401: bool | Omit = omit,
        warp_auth_session_duration: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[Organization]:
        """
        Sets up a Zero Trust organization for your account or zone.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          allow_authenticate_via_warp: When set to true, users can authenticate via WARP for any application in your
              organization. Application settings will take precedence over this value.

          auth_domain: The unique subdomain assigned to your Zero Trust organization. If omitted on
              creation, a unique subdomain is auto-generated in the format
              `adjective-noun-hex4` (e.g. `frosty-moon-7a3b.cloudflareaccess.com`).

          auto_redirect_to_identity: When set to `true`, users skip the identity provider selection step during
              login.

          deny_unmatched_requests: Determines whether to deny all requests to Cloudflare-protected resources that
              lack an associated Access application. If enabled, you must explicitly configure
              an Access application and policy to allow traffic to your Cloudflare-protected
              resources. For domains you want to be public across all subdomains, add the
              domain to the `deny_unmatched_requests_exempted_zone_names` array.

          deny_unmatched_requests_exempted_zone_names: Contains zone names to exempt from the `deny_unmatched_requests` feature.
              Requests to a subdomain in an exempted zone will block unauthenticated traffic
              by default if there is a configured Access application and policy that matches
              the request.

          disable_end_user_app_creation: Whether creation of end user applications is disabled for this organization.

          is_ui_read_only: Lock all settings as Read-Only in the Dashboard, regardless of user permission.
              Updates may only be made via the API or Terraform for this account when enabled.

          mfa_config: Configures multi-factor authentication (MFA) settings for an organization.

          mfa_piv_key_requirements: Configures PIV key requirements for MFA using hardware security keys.

          mfa_required_for_all_apps: Determines whether global MFA settings apply to applications by default. The
              organization must have MFA enabled with at least one authentication method and a
              session duration configured. Note: 'allowed_authenticators' cannot contain only
              the infrastructure SSH authenticators ('piv_key' and 'ssh_fido2_key') if the
              organization has any non-infrastructure applications.

          name: The name of your Zero Trust organization. When omitted on creation, defaults to
              the provided auth_domain; when both are omitted, defaults to the auto-generated
              subdomain slug (e.g. frosty-moon-7a3b).

          service_token_inactivity: Configures automatic enforcement for inactive service tokens. A service token is
              inactive if no policy references it, and it has not successfully authenticated
              with an Access application during the selected inactivity period. This setting
              applies to every service token in your Zero Trust account.

          session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `300ms` or `2h45m`. Valid time units are: ns, us (or µs), ms, s, m,
              h.

          strict_service_token_auth: Enables new behaviors for requests made with Access service tokens. Unauthorized
              requests emit audit logs, and return a 401 or 403 status code in the response
              instead of redirecting to the login page. Successful requests no longer receive
              a CF_Authorization cookie in the response. Zero Trust organizations created on
              or after October 5, 2026 will have this setting enabled by default, and cannot
              disable it.

          ui_read_only_toggle_reason: A description of the reason why the UI read only field is being toggled.

          user_seat_expiration_inactive_time: The amount of time a user seat is inactive before it expires. When the user seat
              exceeds the set time of inactivity, the user is removed as an active seat and no
              longer counts against your Teams seat count. Minimum value for this setting is 1
              month (730h). Must be in the format `300ms` or `2h45m`. Valid time units are:
              `ns`, `us` (or `µs`), `ms`, `s`, `m`, `h`.

          warp_auth_non_browser_401: When enabled, unsuccessful WARP authentication requests with a non-HTML Accept
              header return a 401 response instead of redirecting to the login page.

          warp_auth_session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `30m` or `2h45m`. Valid time units are: m, h.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=await async_maybe_transform(
                {
                    "allow_authenticate_via_warp": allow_authenticate_via_warp,
                    "auth_domain": auth_domain,
                    "auto_redirect_to_identity": auto_redirect_to_identity,
                    "deny_unmatched_requests": deny_unmatched_requests,
                    "deny_unmatched_requests_exempted_zone_names": deny_unmatched_requests_exempted_zone_names,
                    "disable_end_user_app_creation": disable_end_user_app_creation,
                    "is_ui_read_only": is_ui_read_only,
                    "login_design": login_design,
                    "mfa_config": mfa_config,
                    "mfa_piv_key_requirements": mfa_piv_key_requirements,
                    "mfa_required_for_all_apps": mfa_required_for_all_apps,
                    "name": name,
                    "service_token_inactivity": service_token_inactivity,
                    "session_duration": session_duration,
                    "strict_service_token_auth": strict_service_token_auth,
                    "ui_read_only_toggle_reason": ui_read_only_toggle_reason,
                    "user_seat_expiration_inactive_time": user_seat_expiration_inactive_time,
                    "warp_auth_non_browser_401": warp_auth_non_browser_401,
                    "warp_auth_session_duration": warp_auth_session_duration,
                },
                organization_create_params.OrganizationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[Organization]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[Organization]], ResultWrapper[Organization]),
        )

    async def update(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        allow_authenticate_via_warp: bool | Omit = omit,
        auth_domain: str | Omit = omit,
        auto_redirect_to_identity: bool | Omit = omit,
        custom_pages: organization_update_params.CustomPages | Omit = omit,
        deny_unmatched_requests: bool | Omit = omit,
        deny_unmatched_requests_exempted_zone_names: SequenceNotStr[str] | Omit = omit,
        disable_end_user_app_creation: bool | Omit = omit,
        is_ui_read_only: bool | Omit = omit,
        login_design: LoginDesignParam | Omit = omit,
        mfa_config: organization_update_params.MfaConfig | Omit = omit,
        mfa_piv_key_requirements: organization_update_params.MfaPivKeyRequirements | Omit = omit,
        mfa_required_for_all_apps: bool | Omit = omit,
        name: str | Omit = omit,
        service_token_inactivity: organization_update_params.ServiceTokenInactivity | Omit = omit,
        session_duration: str | Omit = omit,
        strict_service_token_auth: bool | Omit = omit,
        ui_read_only_toggle_reason: str | Omit = omit,
        user_seat_expiration_inactive_time: str | Omit = omit,
        warp_auth_non_browser_401: bool | Omit = omit,
        warp_auth_session_duration: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[Organization]:
        """
        Updates the configuration for your Zero Trust organization.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          allow_authenticate_via_warp: When set to true, users can authenticate via WARP for any application in your
              organization. Application settings will take precedence over this value.

          auth_domain: The unique subdomain assigned to your Zero Trust organization. If omitted on
              creation, a unique subdomain is auto-generated in the format
              `adjective-noun-hex4` (e.g. `frosty-moon-7a3b.cloudflareaccess.com`).

          auto_redirect_to_identity: When set to `true`, users skip the identity provider selection step during
              login.

          deny_unmatched_requests: Determines whether to deny all requests to Cloudflare-protected resources that
              lack an associated Access application. If enabled, you must explicitly configure
              an Access application and policy to allow traffic to your Cloudflare-protected
              resources. For domains you want to be public across all subdomains, add the
              domain to the `deny_unmatched_requests_exempted_zone_names` array.

          deny_unmatched_requests_exempted_zone_names: Contains zone names to exempt from the `deny_unmatched_requests` feature.
              Requests to a subdomain in an exempted zone will block unauthenticated traffic
              by default if there is a configured Access application and policy that matches
              the request.

          disable_end_user_app_creation: Whether creation of end user applications is disabled for this organization.

          is_ui_read_only: Lock all settings as Read-Only in the Dashboard, regardless of user permission.
              Updates may only be made via the API or Terraform for this account when enabled.

          mfa_config: Configures multi-factor authentication (MFA) settings for an organization.

          mfa_piv_key_requirements: Configures PIV key requirements for MFA using hardware security keys.

          mfa_required_for_all_apps: Determines whether global MFA settings apply to applications by default. The
              organization must have MFA enabled with at least one authentication method and a
              session duration configured. Note: 'allowed_authenticators' cannot contain only
              the infrastructure SSH authenticators ('piv_key' and 'ssh_fido2_key') if the
              organization has any non-infrastructure applications.

          name: The name of your Zero Trust organization. When omitted on creation, defaults to
              the provided auth_domain; when both are omitted, defaults to the auto-generated
              subdomain slug (e.g. frosty-moon-7a3b).

          service_token_inactivity: Configures automatic enforcement for inactive service tokens. A service token is
              inactive if no policy references it, and it has not successfully authenticated
              with an Access application during the selected inactivity period. This setting
              applies to every service token in your Zero Trust account.

          session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `300ms` or `2h45m`. Valid time units are: ns, us (or µs), ms, s, m,
              h.

          strict_service_token_auth: Enables new behaviors for requests made with Access service tokens. Unauthorized
              requests emit audit logs, and return a 401 or 403 status code in the response
              instead of redirecting to the login page. Successful requests no longer receive
              a CF_Authorization cookie in the response. Zero Trust organizations created on
              or after October 5, 2026 will have this setting enabled by default, and cannot
              disable it.

          ui_read_only_toggle_reason: A description of the reason why the UI read only field is being toggled.

          user_seat_expiration_inactive_time: The amount of time a user seat is inactive before it expires. When the user seat
              exceeds the set time of inactivity, the user is removed as an active seat and no
              longer counts against your Teams seat count. Minimum value for this setting is 1
              month (730h). Must be in the format `300ms` or `2h45m`. Valid time units are:
              `ns`, `us` (or `µs`), `ms`, `s`, `m`, `h`.

          warp_auth_non_browser_401: When enabled, unsuccessful WARP authentication requests with a non-HTML Accept
              header return a 401 response instead of redirecting to the login page.

          warp_auth_session_duration: The amount of time that tokens issued for applications will be valid. Must be in
              the format `30m` or `2h45m`. Valid time units are: m, h.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._put(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=await async_maybe_transform(
                {
                    "allow_authenticate_via_warp": allow_authenticate_via_warp,
                    "auth_domain": auth_domain,
                    "auto_redirect_to_identity": auto_redirect_to_identity,
                    "custom_pages": custom_pages,
                    "deny_unmatched_requests": deny_unmatched_requests,
                    "deny_unmatched_requests_exempted_zone_names": deny_unmatched_requests_exempted_zone_names,
                    "disable_end_user_app_creation": disable_end_user_app_creation,
                    "is_ui_read_only": is_ui_read_only,
                    "login_design": login_design,
                    "mfa_config": mfa_config,
                    "mfa_piv_key_requirements": mfa_piv_key_requirements,
                    "mfa_required_for_all_apps": mfa_required_for_all_apps,
                    "name": name,
                    "service_token_inactivity": service_token_inactivity,
                    "session_duration": session_duration,
                    "strict_service_token_auth": strict_service_token_auth,
                    "ui_read_only_toggle_reason": ui_read_only_toggle_reason,
                    "user_seat_expiration_inactive_time": user_seat_expiration_inactive_time,
                    "warp_auth_non_browser_401": warp_auth_non_browser_401,
                    "warp_auth_session_duration": warp_auth_session_duration,
                },
                organization_update_params.OrganizationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[Organization]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[Organization]], ResultWrapper[Organization]),
        )

    async def list(
        self,
        *,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[OrganizationListResponse]:
        """
        Returns the configuration for your Zero Trust organization.

        Args:
          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._get(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=ResultWrapper[Optional[OrganizationListResponse]]._unwrapper,
            ),
            cast_to=cast(Type[Optional[OrganizationListResponse]], ResultWrapper[OrganizationListResponse]),
        )

    async def revoke_users(
        self,
        *,
        email: str,
        account_id: str | Omit = omit,
        zone_id: str | Omit = omit,
        query_devices: bool | Omit = omit,
        body_devices: bool | Omit = omit,
        user_uid: str | Omit = omit,
        warp_session_reauth: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Optional[OrganizationRevokeUsersResponse]:
        """
        Revokes a user's access across all applications.

        Args:
          email: The email of the user to revoke.

          account_id: The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.

          zone_id: The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.

          query_devices: When set to `true`, all devices associated with the user will be revoked.

          body_devices: When set to `true`, all devices associated with the user will be revoked.

          user_uid: The uuid of the user to revoke.

          warp_session_reauth: When set to `true`, the user will be required to re-authenticate to WARP for all
              Gateway policies that enforce a WARP client session duration. When `false`, the
              user’s WARP session will remain active

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if account_id and zone_id:
            raise ValueError("You cannot provide both account_id and zone_id")

        if account_id:
            account_or_zone = "accounts"
            account_or_zone_id = account_id
        else:
            if not zone_id:
                raise ValueError("You must provide either account_id or zone_id")

            account_or_zone = "zones"
            account_or_zone_id = zone_id
        return await self._post(
            path_template(
                "/{account_or_zone}/{account_or_zone_id}/access/organizations/revoke_user",
                account_or_zone=account_or_zone,
                account_or_zone_id=account_or_zone_id,
            ),
            body=await async_maybe_transform(
                {
                    "email": email,
                    "body_devices": body_devices,
                    "user_uid": user_uid,
                    "warp_session_reauth": warp_session_reauth,
                },
                organization_revoke_users_params.OrganizationRevokeUsersParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"query_devices": query_devices}, organization_revoke_users_params.OrganizationRevokeUsersParams
                ),
                post_parser=ResultWrapper[Optional[OrganizationRevokeUsersResponse]]._unwrapper,
            ),
            cast_to=cast(
                Any, ResultWrapper[OrganizationRevokeUsersResponse]
            ),  # Enum types cannot be passed in as arguments in the type system
        )


class OrganizationsResourceWithRawResponse:
    def __init__(self, organizations: OrganizationsResource) -> None:
        self._organizations = organizations

        self.create = to_raw_response_wrapper(
            organizations.create,
        )
        self.update = to_raw_response_wrapper(
            organizations.update,
        )
        self.list = to_raw_response_wrapper(
            organizations.list,
        )
        self.revoke_users = to_raw_response_wrapper(
            organizations.revoke_users,
        )

    @cached_property
    def doh(self) -> DOHResourceWithRawResponse:
        return DOHResourceWithRawResponse(self._organizations.doh)

    @cached_property
    def trust_settings(self) -> TrustSettingsResourceWithRawResponse:
        return TrustSettingsResourceWithRawResponse(self._organizations.trust_settings)


class AsyncOrganizationsResourceWithRawResponse:
    def __init__(self, organizations: AsyncOrganizationsResource) -> None:
        self._organizations = organizations

        self.create = async_to_raw_response_wrapper(
            organizations.create,
        )
        self.update = async_to_raw_response_wrapper(
            organizations.update,
        )
        self.list = async_to_raw_response_wrapper(
            organizations.list,
        )
        self.revoke_users = async_to_raw_response_wrapper(
            organizations.revoke_users,
        )

    @cached_property
    def doh(self) -> AsyncDOHResourceWithRawResponse:
        return AsyncDOHResourceWithRawResponse(self._organizations.doh)

    @cached_property
    def trust_settings(self) -> AsyncTrustSettingsResourceWithRawResponse:
        return AsyncTrustSettingsResourceWithRawResponse(self._organizations.trust_settings)


class OrganizationsResourceWithStreamingResponse:
    def __init__(self, organizations: OrganizationsResource) -> None:
        self._organizations = organizations

        self.create = to_streamed_response_wrapper(
            organizations.create,
        )
        self.update = to_streamed_response_wrapper(
            organizations.update,
        )
        self.list = to_streamed_response_wrapper(
            organizations.list,
        )
        self.revoke_users = to_streamed_response_wrapper(
            organizations.revoke_users,
        )

    @cached_property
    def doh(self) -> DOHResourceWithStreamingResponse:
        return DOHResourceWithStreamingResponse(self._organizations.doh)

    @cached_property
    def trust_settings(self) -> TrustSettingsResourceWithStreamingResponse:
        return TrustSettingsResourceWithStreamingResponse(self._organizations.trust_settings)


class AsyncOrganizationsResourceWithStreamingResponse:
    def __init__(self, organizations: AsyncOrganizationsResource) -> None:
        self._organizations = organizations

        self.create = async_to_streamed_response_wrapper(
            organizations.create,
        )
        self.update = async_to_streamed_response_wrapper(
            organizations.update,
        )
        self.list = async_to_streamed_response_wrapper(
            organizations.list,
        )
        self.revoke_users = async_to_streamed_response_wrapper(
            organizations.revoke_users,
        )

    @cached_property
    def doh(self) -> AsyncDOHResourceWithStreamingResponse:
        return AsyncDOHResourceWithStreamingResponse(self._organizations.doh)

    @cached_property
    def trust_settings(self) -> AsyncTrustSettingsResourceWithStreamingResponse:
        return AsyncTrustSettingsResourceWithStreamingResponse(self._organizations.trust_settings)
