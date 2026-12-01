# Changelog

## 5.11.0 (2026-12-01)

Full Changelog: [v5.10.0...v5.11.0](https://github.com/cloudflare/cloudflare-python/compare/v5.10.0...v5.11.0)

This release adds the Analytics Engine SQL, Workers Observability issues and agent
traces, Zero Trust regions and trust settings, Firewall payload logging, and Zone OHTTP
gateway APIs, plus new methods across AI Gateway, Realtime Kit, Workers for Platforms,
and Zero Trust devices. It also changes pagination for several `list()` methods, makes
Worker script `content.get()` return the script as a string, and removes or renames a
number of request and response fields. Review the breaking changes before upgrading.

See the [v5.11.0 Migration Guide](./docs/migration-guides/v5.11.0-migration-guide.md) for upgrade examples.

### Breaking Changes

* **cloudforce_one:** `client.cloudforce_one.threat_events.bulk_create_relationships()` has been removed, along with
  the `ThreatEventBulkCreateRelationshipsParams` and `ThreatEventBulkCreateRelationshipsResponse` types.
  `client.cloudforce_one.threat_signals.articles.list()` and `threat_signals.search.search()` now take `feed_id` as a
  list of strings instead of a single string.
* **pagination:** the following `list()` methods now return `SyncV4PagePaginationArray` instead of `SyncSinglePage`:
  `client.hostnames.settings.tls`, `client.keyless_certificates`, `client.mtls_certificates`,
  `client.origin_tls_client_auth` (and its `hostname_certificates` and `zone_certificates` sub-resources),
  `client.pages.projects.domains`, `client.queues`, and `client.zero_trust.networks.virtual_networks`.
  `client.tenants.accounts.list()` now returns `SyncSinglePage[AccountListResponse]` instead of
  `SyncV4PagePaginationArray[AccountListResponse]`, and its `page` and `per_page` parameters were removed.
* **zero_trust:** `client.zero_trust.devices.deployment_groups.list()` is no longer paginated and now returns
  `DeploymentGroupListResponse` (a `List[DeploymentGroup]`) instead of `SyncV4PagePaginationArray[DeploymentGroup]`.
  The `network` parameter was removed from `client.zero_trust.networks.subnets.warp.edit()`.
* **workers:** `client.workers.scripts.content.get()` and
  `client.workers_for_platforms.dispatch.namespaces.scripts.content.get()` now return the script source as `str`
  instead of `BinaryAPIResponse`.
* **web3:** `client.web3.hostnames.ipfs_universal_paths.content_lists.entries.list()` now returns `EntryListResponse`
  instead of `Optional[EntryListResponse]`.
* **turnstile:** the `region` parameter was removed from `client.turnstile.widgets.update()`; a widget's region can
  only be set when it is created. The unused `direction`, `filter`, `order`, `page`, and `per_page` parameters were
  removed from `client.turnstile.widgets.create()`.
* **accounts:** the `type` parameter was removed from `client.accounts.update()`.
* **alerting:** the `url` and `secret` parameters were removed from `client.alerting.destinations.webhooks.update()`.
* **calls:** the `key` field of `TURNCreateResponse` (`client.calls.turn.create()`) was renamed to `secret`.
* **dns:** `foundation_dns` was removed from `client.dns.settings.zone.edit()` and `client.dns.settings.account.edit()`
  (`zone_defaults`) parameters and from their `get()` and `edit()` responses.
* **stream:** `client.stream.webhooks.update()` now takes a single `notification_url` parameter, replacing
  `body_notification_url_1` and `body_notification_url_2`.
* **security_txt:** `contact` and `expires` are now required in `client.security_txt.update()` and are no longer
  optional in `SecurityTXTGetResponse`.
* **ssl:** `CertificatePackCreateResponse` (`client.ssl.certificate_packs.create()`) no longer includes
  `certificates`, `cloudflare_branding`, `dcv_delegation_records`, `primary_certificate`, `validation_errors`, or
  `validation_records`, and the `Certificate`, `CertificateGeoRestrictions`, `DCVDelegationRecord`,
  `ValidationError`, and `ValidationRecord` classes were removed from that module. Use
  `client.ssl.certificate_packs.get()` for the full certificate pack.
* **custom_hostnames:** `custom_certificate` and `custom_key` were removed from the `ssl` object in custom hostname
  create, edit, get, and list responses (and the certificate pack certificate update response).
* **network_interconnects:** `account` and `owner` were removed from the physical and GCP partner interconnect
  bodies in `client.network_interconnects.interconnects` create, get, and list responses.
* **origin_ca_certificates:** the `limit` and `offset` parameters were removed from
  `client.origin_ca_certificates.list()`. `csr`, `hostnames`, `request_type`, and `requested_validity` are now
  optional on `OriginCACertificate`.
* **realtime_kit:** `client.realtime_kit.active_session.kick_participants()` now requires `participant_ids`, and the
  `custom_participant_ids` parameter was removed; the kicked participant entries in its response no longer include
  `created_at`, `updated_at`, `email`, `name`, or `picture`. Recording storage configuration unions (meetings and
  recordings) were restructured to add a `cloudflare` storage type, so the numbered `...StorageConfigUnionMemberN`
  classes now refer to different providers.
* **url_scanner:** `CD`, `CW`, `GD`, `GU`, `HT`, `LR`, `MA`, and `MM` are no longer accepted `country` values in
  `client.url_scanner.scans.create()`.
* **pipelines:** `per_page` in `client.pipelines.list()` is now a number instead of a string.
* **zero_trust:** `environment` in `client.zero_trust.casb.applications.list()` is now
  `Literal["fedramp", "standard"]` instead of `str`.
* **zones:** `ZoneHold.include_subdomains` (`client.zones.holds`) is now `Optional[bool]` instead of `Optional[str]`.
* **response models:** `CustomTrustStore.updated_at` (`client.acm.custom_trust_store`),
  `Config.hide_original_ip` (`client.google_tag_gateway.config`), `ASN.confidence_level`
  (`client.radar.entities.asns.get()`), and the `end` field of workflow instance steps are now optional.
  `Event.event_details` in `client.zero_trust.risk_scoring.get()` is now `Optional[Dict[str, object]]`.
* **union types:** union members were renumbered where new variants were added in the middle of a union:
  `client.cloudforce_one.threat_events.list()` `search` filters (new `notIn` and `containsAny` operators) and
  `client.workflows.versions.graph()` nodes (new `step_runner` and `step_dynamic` nodes). Code that imports the numbered
  `...UnionMemberN` classes must be updated; code that passes plain dicts or matches on `type` is unaffected.

### Features

* **analytics_engine:** add top-level `client.analytics_engine` with `sql.query()`
* **workers:** add `client.workers.observability.issues` (and its `automations` sub-resource) and
  `client.workers.observability.agents.traces`
* **zero_trust:** add `client.zero_trust.regions` with `update()`, `list()`, `delete()`, and `get()`
* **zero_trust:** add `client.zero_trust.organizations.trust_settings` with `update()`, `delete()`, `get()`, and
  `replace()`
* **zero_trust:** add `client.zero_trust.devices.override_codes.create()` and
  `client.zero_trust.tunnels.cloudflared.configurations.delete()`
* **firewall:** add `client.firewall.payload_logging` with `update()`, `delete()`, and `get()`
* **zones:** add `client.zones.ohttp_gateway` with `create()`, `delete()`, and `get()`, and the `avif` zone setting
* **security_center:** add `client.security_center.state` with `update()` and `get()`
* **addressing:** add `client.addressing.address_maps.zones` with `update()` and `delete()`
* **alerting:** add `client.alerting.policies.test()` and `client.alerting.policies.email` with `details()` and
  `unsubscribe()`
* **browser_rendering:** add `client.browser_rendering.script` with `create()` and `execute()`
* **custom_pages:** add `client.custom_pages.preview_tokens.create()`
* **ai_gateway:** add `eligibility()`, `get_eligibility()`, and `limits()` to `client.ai_gateway.billing.topup`
* **containers:** add `client.containers.usage()`
* **email_security:** add `client.email_security.submissions.create()`
* **network_interconnects:** add `client.network_interconnects.interconnects.loa_default_name()`
* **realtime_kit:** add `active_session.mute_participants()` and `mute_all_participants()`,
  `apps.get_app_by_id()` and `update_app_by_id()`, `livestreams.get_livestream_session_details_for_meeting()` and
  `get_livestream_sessions_for_session()`, `meetings.replace_participant()` and `revoke_participant_token()`, and
  `webhooks.get_all_webhooks()`; recording storage now supports the `cloudflare` storage type
* **workers_for_platforms:** add `update()` and `edit()` to `client.workers_for_platforms.dispatch.namespaces`
* **workers:** add the `worker_loader` binding type
* **resource_tagging:** add `app_library_application` tagged resources

#### New Resources

**Analytics Engine** (`client.analytics_engine`)

- `sql.query()`

**Workers Observability Issues** (`client.workers.observability.issues`)

- `update()`, `list()`, `add()`, `get()`, `group()`, `notify()`, `occurrences()`, `remove()`, `summary()`, and
  `ungroup()`
- `automations.create()`, `automations.update()`, `automations.list()`, `automations.delete()`, and
  `automations.get()`

**Workers Observability Agents** (`client.workers.observability.agents`)

- `traces.list()`, `traces.events()`, and `traces.get()`

**Zero Trust Regions** (`client.zero_trust.regions`)

- `update()`, `list()`, `delete()`, and `get()`

**Zero Trust Organization Trust Settings** (`client.zero_trust.organizations.trust_settings`)

- `update()`, `delete()`, `get()`, and `replace()`

**Firewall Payload Logging** (`client.firewall.payload_logging`)

- `update()`, `delete()`, and `get()`

**Zone OHTTP Gateway** (`client.zones.ohttp_gateway`)

- `create()`, `delete()`, and `get()`

### Chores

* **internal:** pin a stable Node.js runtime for pyright type checks (`pyright[nodejs]` dev dependency)

## 5.10.0 (2026-11-05)

Full Changelog: [v5.9.0...v5.10.0](https://github.com/cloudflare/cloudflare-python/compare/v5.9.0...v5.10.0)

This release adds the K2 streaming, Monetization, Zero Trust CWS, and Billing
Spend Policies APIs, plus Zero Trust Access user populations and MFA catalog
resources. It also removes the Magic Cloud Networking and Tenant Custom
Nameservers resources and changes several pagination and response types. Review
the breaking changes before upgrading.

See the [v5.10.0 Migration Guide](./docs/migration-guides/v5.10.0-migration-guide.md) for upgrade examples.

### Breaking Changes

* **magic_cloud_networking:** `client.magic_cloud_networking` has been removed entirely, including the `catalog_syncs`
  (and `prebuilt_policies`), `on_ramps` (and `address_spaces`), `cloud_integrations`, and `resources` sub-resources
  and all `cloudflare.types.magic_cloud_networking` exports.
* **tenant_custom_nameservers:** `client.tenant_custom_nameservers` has been removed, along with its `create()`,
  `delete()`, and `get()` methods and the `TenantCustomNameserverCreateResponse`, `TenantCustomNameserverDeleteResponse`,
  and `TenantCustomNameserverGetResponse` types.
* **tenants:** `client.tenants.get()` has been removed, along with the `account_types`, `entitlements`, and
  `memberships` sub-resources and the `Tenant` and `TenantAccount` types. `client.tenants.accounts.list()` now returns
  `SyncV4PagePaginationArray[AccountListResponse]` instead of `SyncSinglePage[TenantAccount]`.
* **user:** `client.user.tenants.list()` now returns `SyncSinglePage[TenantListResponse]` instead of
  `SyncSinglePage[Organization]`, and the `Organization` type was removed from `cloudflare.types.user`.
* **accounts:** the `client.accounts.pay_bad_debt` sub-resource has been removed. `client.accounts.subscriptions.bulk.create()`
  now returns `BulkCreateResponse` instead of `Optional[BulkCreateResponse]`.
* **registrar:** the `client.registrar.domains` sub-resource has been removed.
* **browser_rendering:** `client.browser_rendering.devtools.browser.connect()` and `launch()` have been removed, along
  with the `devtools.browser.page` sub-resource.
* **aisearch:** the instance path identifier was renamed from `name` to `namespace` across every
  `client.aisearch.namespaces.instances` method and its `items` and `jobs` sub-resources. Callers passing `name=` must
  switch to `namespace=`.
* **rulesets:** `client.rulesets.list()` is no longer paginated and now returns `RulesetListResponse` directly (was
  `SyncCursorPagination[RulesetListResponse]`). `client.rulesets.versions.list()` and
  `client.rulesets.phases.versions.list()` likewise now return `VersionListResponse` instead of
  `SyncSinglePage[VersionListResponse]`.
* **pagination:** `client.zero_trust.resource_library.applications.list()` and `categories.list()` now return
  `SyncCursorPaginationAfter` instead of `SyncSinglePage`. `client.diagnostics.endpoint_healthchecks.list()` now returns
  `SyncSinglePage[EndpointHealthcheckListResponse]` instead of `Optional[EndpointHealthcheckListResponse]`.
* **vectorize:** `client.vectorize.indexes.get_by_ids()` now uses `GET` and returns
  `SyncSinglePage[IndexGetByIDsResponse]` instead of issuing `POST` and returning `object`.
* **response models:** `client.zero_trust.access.users.last_seen_identity.get()` now returns
  `Optional[LastSeenIdentityGetResponse]` and the `Identity` type was removed.
  `client.workers_for_platforms.dispatch.namespaces.scripts.tags.delete()` now returns `TagDeleteResponse` instead of
  `object`.
* **removed types:** the shared `LoadBalancerPreview` type was removed, along with
  `magic_transit.WANStaticAddressingParam`, `organizations.OrganizationProfileParam`, and
  `precursor.EnforcementRuleParam`.

### Features

* **k2:** add top-level `client.k2` with `streams` and `streams.subscriptions` APIs
* **monetization:** add top-level `client.monetization` with zone-level monetization `rules` APIs
* **zero_trust:** add `client.zero_trust.cws` with `basic_auth_credentials` (and `secrets`), `deployments`,
  `domain_acls`, `policies`, `policy_sets`, `rego_metadata`, `rego_modules`, `tenant_structures` (and `nodes`), and
  `workloads` APIs
* **billing:** add `client.billing.spend_policies` with `create()`, `update()`, `list()`, `delete()`, and `get()`,
  plus `activity` and `audit` listing sub-resources
* **zero_trust:** add `client.zero_trust.access.user_populations` (and its `users` sub-resource) with full CRUD
* **zero_trust:** add `client.zero_trust.access.mfa.authenticator_catalog` and `client.zero_trust.access.logs.jit_requests`
* **zero_trust:** add `mfa_authenticators` and `passkeys` delete sub-resources to `client.zero_trust.access.users`
* **zero_trust:** add `client.zero_trust.casb.posture.asset_schemas`; add `create()`, `update()`, `delete()`, and
  `validate()` to `client.zero_trust.casb.posture.finding_types`
* **zero_trust:** add `client.zero_trust.dlp.validators` (and its `proximity_words` sub-resource)
* **zero_trust:** add `client.zero_trust.gateway.dns_destination_ips`
* **zero_trust:** add `delete()` and `get()` to `client.zero_trust.identity_providers.scim.groups` and `scim.users`
* **dns:** add `client.dns.settings.account.nameserver_sets` with `create()`, `list()`, `delete()`, and `get()`
* **r2:** add `client.r2.buckets.jobs` with `create()`, `list()`, and `get()`
* **aisearch:** add `client.aisearch.namespaces.instances.move()`
* **api_gateway:** add `client.api_gateway.discovery.operations.edit()`
* **d1:** add `client.d1.database.undelete()`
* **workers:** add `client.workers.beta.workers.versions.profile()`
* **zero_trust:** add `client.zero_trust.access.custom_pages.validate()`

#### New Resources

**K2** (`client.k2`)

- `streams.create()`, `streams.update()`, `streams.list()`, `streams.delete()`, and `streams.get()`
- `streams.subscriptions.list()`

**Monetization** (`client.monetization`)

- `rules.update()`, `rules.delete()`, `rules.delete_rule()`, `rules.edit_rule()`, `rules.get()`, and `rules.get_rule()`

**Zero Trust CWS** (`client.zero_trust.cws`)

- `basic_auth_credentials.create()`, `list()`, `delete()`, `get()`, and `basic_auth_credentials.secrets.*`
- `deployments.create()`, `update()`, `list()`, `delete()`, and `get()`
- `domain_acls.create()`, `update()`, `list()`, `delete()`, and `get()`
- `policies.create()`, `update()`, `list()`, `delete()`, and `get()`
- `policy_sets.create()`, `update()`, `list()`, `delete()`, and `get()`
- `rego_metadata.create()`, `update()`, `list()`, `delete()`, and `get()`
- `rego_modules.create()`, `update()`, `list()`, `delete()`, and `get()`
- `tenant_structures.create()`, `update()`, `list()`, `delete()`, `get()`, and `tenant_structures.nodes.*`
- `workloads.create()`, `update()`, `list()`, `delete()`, and `get()`

**Billing Spend Policies** (`client.billing.spend_policies`)

- `create()`, `update()`, `list()`, `delete()`, and `get()`
- `activity.list()` and `audit.list()`

**Zero Trust Access User Populations** (`client.zero_trust.access.user_populations`)

- `create()`, `update()`, `list()`, `delete()`, and `get()`
- `users.create()`, `users.update()`, `users.list()`, `users.delete()`, `users.get()`, and `users.replace()`

## 5.9.0 (2026-10-02)

Full Changelog: [v5.8.0...v5.9.0](https://github.com/cloudflare/cloudflare-python/compare/v5.8.0...v5.9.0)

This release adds the Containers, R2 Data Catalog, and Cloudforce One threat
signals APIs, plus cache invalidation and a registrar transfer-check method.

### Breaking Changes

* **addressing:** `client.addressing.address_maps.zones.update()` and `delete()` have been removed, along with the
  `ZoneUpdateResponse` and `ZoneDeleteResponse` types.
* **pagination:** `client.email_security.phishguard.reports.list()` now returns `SyncV4PagePaginationArray` instead of
  `SyncSinglePage`. Auto-iteration is unchanged; code reading page-level fields may need updating.

### Features

* **containers:** add top-level `client.containers` with application, instance, rollout, version, image, and registry APIs
* **basin_catalog:** add top-level `client.basin_catalog` (R2 Data Catalog) with catalog, credential, namespace, table, and maintenance-config APIs
* **cloudforce_one:** add `client.cloudforce_one.threat_signals` with article, category, feed, indicator, search, and skill APIs
* **cache:** add `client.cache.invalidate()` and `client.cache.invalidate_environment()`
* **registrar:** add `client.registrar.transfer_check()`

## 5.8.0 (2026-09-25)

Full Changelog: [v5.7.0...v5.8.0](https://github.com/cloudflare/cloudflare-python/compare/v5.7.0...v5.8.0)

This release adds Managed Defense vulnerability discovery, Field Extractors, billing and subscription APIs, Magic
Transit BGP filter profiles, registrar transfer APIs, Zero Trust posture policies, and zone observability tracing.
It also includes generated signature and response-model corrections. Review the breaking changes before upgrading.

See the [v5.8.0 Migration Guide](./docs/migration-guides/v5.8.0-migration-guide.md) for upgrade examples.

### Breaking Changes

* **addressing:** `client.addressing.address_maps.accounts.update()` and `delete()` now take
  `member_account_id` as the positional identifier and `address_map_id` as a keyword argument.
* **request bodies:** unused `body` parameters were removed from token value updates, Address Maps IP and zone
  updates, Cache Reserve clear, DNS scan and zone transfer actions, Email Routing enable/disable, Access bookmarks,
  and Gateway certificate activation/deactivation.
* **r2:** request keyword `jurisdiction` was renamed to `cf_r2_jurisdiction` across bucket, object, domain,
  lifecycle, lock, CORS, event-notification, and Sippy operations. The new keyword also accepts `fedramp-high`.
* **firewall and rate_limits:** legacy WAF override and rate-limit methods now return `None`. The `Override`,
  `OverrideDeleteResponse`, `RateLimit`, `RateLimitDeleteResponse`, `WAFRule`, and `RewriteAction` exports were
  removed. Firewall bulk edit/update now require an `id` instead of a `body` collection, and WAF package retrieval
  now returns a raw string/object union.
* **cloud_connector:** `RuleUpdateParams.rules` is now required.
* **response models:** Hyperdrive configs, cache origin cloud regions, and Zero Trust organizations now use
  corrected operation-specific or shared response types. mTLS certificate `list()`, `delete()`, and `get()` now use
  the shared `MTLSCertificate` type; `create()` still returns `Optional[MTLSCertificateCreateResponse]`. Hyperdrive
  create parameters are now origin/integration variants, replacing direct `Origin`, `Caching`, and `MTLS` helper
  imports.
* **pagination:** Workers deployment listing now returns `SyncV4PagePagination` and adds page/date filters; Gateway
  list items and PAC files now return `SyncV4PagePaginationArray` and add page controls; device override-code
  listing now returns `Optional[OverrideCodeListResponse]`.
* **email_routing:** `client.email_routing.dns.delete()` now uses `DELETE` and returns `Optional[Settings]` instead
  of a page of DNS records. `dns.get()` is now optional and returns `List[DNSRecord]` rather than an envelope union.
* **waiting_rooms:** waiting-room, event, page-preview, status, details, and settings operations now return
  `Optional[...]`; callers must handle `None`.
* **browser_rendering:** create parameter types for URL/HTML-based rendering endpoints are now unions requiring
  either `url` or `html`. Session endpoints such as `devtools.browser.create()` are unaffected. Nested `Viewport`,
  `Cookie`, and `PDFOptions` imports moved under generated variant types.
* **pipelines:** per-response schema field exports were replaced by shared `SourceField`, `SourceFieldParam`,
  `ListField`, `ListFieldParam`, `StructField`, and `StructFieldParam` types.
* **zero_trust:** `ApplicationCreateParams` for Resource Library applications is now a union requiring either
  `hostnames` or `ip_subnets`. Access Browser RDP and Infrastructure `target_attributes` response fields are now
  optional.
* **rulesets:** generated nested rule symbols were normalized, including `BlockRule` to `RuleBlockRule`,
  `CompressResponseRule` to `RuleResponseCompressionRule`, and `SetConfigRule` to `RuleSetConfigurationRule`;
  several response rule fields are now required.
* **required fields:** Calls SFU/TURN fields, Flagship response `type`, and Workers domain `environment` are now
  required.
* **magic_transit:** connector create/edit/update parameters and connector responses no longer contain `primary`
  or `site_id`.
* **email_security:** bulk-job statuses no longer include `SKIPPED`, message status no longer includes
  `DISCOVERING`, and bulk responses add required cancellation/skip counts.
* **zero_trust:** CASB remediation vendors no longer include `Okta` or `Workday`.
* **optional fields:** AI Search namespace `created_at`, selected billing usage fields, and Workers observability
  `request_id` fields are now optional.
* **radar and realtime_kit:** selected date/time and numeric response fields now use `date`/`datetime` and `int`
  instead of `str` and `float`; session participant `per_page` is now an `int`.
* **response shapes:** URL Scanner robots rules now use a dictionary shape, and DLS prefix-binding response
  messages/errors now use shared `ResponseInfo` entries.
* **removed types:** `stream.Clip`, `stream.Playback`, `stream.Watermark`, and `cache.State` were removed, along with
  nested types from the removed legacy rate-limit models.

### Features

* **managed_defense:** add `client.managed_defense.vulnerability_discovery` with repository, scan, and report APIs
* **field_extractors:** add top-level `client.field_extractors` with `update()`, `delete()`, and `get()` methods
* **abuse_reports:** add submitted-report listing and retrieval, including submitted email listing
* **accounts:** add entitlements, payment methods, invoice payment, bad-debt payment, receipts, invoices, and client
  secret APIs
* **subscriptions:** add cancel-downgrade, identifier lookup, cancel reasons, actions, and bulk operations
* **billing:** add address validation, credits, history, bad debt, unpaid invoices, rate plans, expanded profiles,
  and profile payment methods
* **magic_transit:** add BGP filter profile CRUD methods
* **registrar:** add transfer-in creation and transfer status retrieval
* **zero_trust:** add CASB posture policy CRUD methods
* **zones:** add entitlement listing and observability tracing settings and rule methods
* **hyperdrive:** add `client.hyperdrive.configs.restart()`
* **workers:** add `force` to beta worker deletion and pagination/date filters to deployment listing
* **zero_trust:** add search, filter, ordering, and direction controls to Gateway locations, proxy endpoints, and
  rules; add pagination controls to Gateway list items and PAC files
* **devices:** add a `profile_type` filter for custom policy listing
* **snippets:** rule methods now return typed paginator responses instead of `object`
* **ssl:** add reusable `Host`, `Status`, and `ValidationMethod` aliases
* **aisearch:** add OCR, custom metadata, hostname filtering, and updated hybrid-search options
* **accounts:** add `standalone` and `Idempotency-Key` account creation options
* **bot_management:** add AI training, AI user, AI search, migration opt-out, and JavaScript detection policy fields
* **workers:** add K2 bindings, observability issues, asset base paths, preview configuration, and version author
  fields
* **zero_trust:** add Access destination path overrides, infrastructure/device tags, identity-provider login options,
  and organization service-token inactivity settings
* **model additions:** add CASB AWS, ServiceNow, and Zoom vendors; Spectrum Worker traffic; registrar
  `transfer_pending`; Waiting Rooms Latvian locale; zone upload limits through 5000; Queues jurisdiction; AI Gateway
  BYOK-only mode; Logpush attack-traffic filtering; Resource Tagging CWS variants; and Rulesets WebMCP settings

#### New Resources

**Managed Defense Vulnerability Discovery** (`client.managed_defense.vulnerability_discovery`)

- `repositories.create()`, `repositories.list()`, and `repositories.get()`
- `scans.create()`, `scans.list()`, `scans.get()`, and `scans.get_report()`
- `reports.get()`

**Field Extractors** (`client.field_extractors`)

- `update()`
- `delete()`
- `get()`

**Magic Transit BGP Filter Profiles** (`client.magic_transit.bgp_filter_profiles`)

- `create()`, `update()`, `list()`, `delete()`, and `get()`

**Zero Trust CASB Posture Policies** (`client.zero_trust.casb.posture.policies`)

- `create()`, `update()`, `list()`, `delete()`, and `get()`

**Zone Observability Tracing** (`client.zones.observability.tracing`)

- `settings.update()`, `settings.delete()`, and `settings.get()`
- `rules.update()`, `rules.delete()`, and `rules.get()`

---

## 5.7.0 (2026-09-03)

Full Changelog: [v5.6.0...v5.7.0](https://github.com/cloudflare/cloudflare-python/compare/v5.6.0...v5.7.0)

### Breaking Changes

* **realtime_kit:** The `create_independent_livestream()` method has been removed from `client.realtime_kit.livestreams`. The `LivestreamCreateIndependentLivestreamParams` and `LivestreamCreateIndependentLivestreamResponse` types are no longer available.
* **intel:** The deprecated `dismiss()` method has been removed from `client.intel.attack_surface_report.issues`. The `IssueDismissResponse` and `IssueDismissParams` types are no longer available.
* **page_shield:** The `Setting` type has been removed from `cloudflare.types.page_shield`. The `get()` method now returns `Optional[PageShieldGetResponse]` and the `update()` method returns `PageShieldUpdateResponse`. The `Connection` type has been replaced by `ConnectionGetResponse` and `ConnectionListResponse`. The `Script` type has been replaced by `ScriptListResponse`. The `Policy` type has been replaced by per-method response types.
* **schema_validation:** The `schemas.delete()` method return type changed from `SchemaDeleteResponse` to `object`. The `SchemaDeleteResponse` type has been removed from `cloudflare.types.schema_validation`.
* **magic_transit:** The `HealthCheckParam` type has been removed from `cloudflare.types.magic_transit`. The `IPSECTunnelPSKGenerateParams` type has been removed from `cloudflare.types.magic_transit`.

### Features

* **email_security:** add `client.email_security.settings.content_policies` resource with `create()`, `list()`, `delete()`, `batch()`, `edit()`, and `get()` methods
* **email_sending:** add `client.email_sending.suppressions` resource with `create()`, `list()`, `delete()`, `edit()`, `get()`, and `import_()` methods; add `edit()` to `client.email_sending.subdomains`
* **logpush:** add `client.logpush.transformers` resource with `create()`, `update()`, `list()`, `delete()`, `get()`, and `preview()` methods; add `client.logpush.transformers.content` and `client.logpush.transformers.versions` sub-resources
* **spectrum:** add `client.spectrum.protocols` resource with `list()` method
* **zones:** add `client.zones.nel` resource with `edit()` and `get()` methods
* **ssl:** add `client.ssl.recommendations` resource with `get()` method
* **user:** add `client.user.spectrum_analytics.zones.reports` resource with `get()` method
* **browser_rendering:** add `client.browser_rendering.devtools.browser.live_view` resource with `create()` method
* **precursor:** add top-level `client.precursor` resource with `update()` and `get()` methods
* **email_security:** add `batch()` to `client.email_security.settings.allow_policies`, `client.email_security.settings.block_senders`, and `client.email_security.settings.trusted_domains`; add `create()`, `update()`, and `batch()` to `client.email_security.settings.domains`
* **addressing:** add `delete()` to `client.addressing.prefixes.bgp_prefixes`
* **r2_data_catalog:** add `delete()` to `client.r2_data_catalog`
* **zero_trust:** add `create()`, `update()`, and `delete()` to `client.zero_trust.resource_library.applications`
* **realtime_kit:** add `replace_preset_by_id()` to `client.realtime_kit.presets`
* **content_scanning:** add `update()` to `client.content_scanning.payloads`
* **token_validation:** add `edit()` to `client.token_validation.configuration.credentials`

#### New Resources

**Logpush Transformers** (`client.logpush.transformers`)

- `create(*, account_id, **params) -> Optional[TransformerCreateResponse]`
- `update(transformer_id, *, account_id, **params) -> Optional[TransformerUpdateResponse]`
- `list(*, account_id) -> SyncSinglePage[TransformerListResponse]`
- `delete(transformer_id, *, account_id) -> Optional[TransformerDeleteResponse]`
- `get(transformer_id, *, account_id) -> Optional[TransformerGetResponse]`
- `preview(*, account_id, **params) -> SyncSinglePage[TransformerPreviewResponse]`

New types:
```python
from cloudflare.types.logpush import (
    TransformerCreateResponse,
    TransformerUpdateResponse,
    TransformerListResponse,
    TransformerDeleteResponse,
    TransformerGetResponse,
    TransformerPreviewResponse,
)
```

**Logpush Transformer Content** (`client.logpush.transformers.content`)

- `get(transformer_id, *, account_id) -> ContentGetResponse`

**Logpush Transformer Versions** (`client.logpush.transformers.versions`)

- `list(transformer_id, *, account_id, **params) -> SyncSinglePage[VersionListResponse]`

**Email Security Content Policies** (`client.email_security.settings.content_policies`)

- `create(*, account_id, **params) -> Optional[ContentPolicyCreateResponse]`
- `list(*, account_id, **params) -> SyncV4PagePaginationArray[ContentPolicyListResponse]`
- `delete(policy_id, *, account_id) -> Optional[ContentPolicyDeleteResponse]`
- `batch(*, account_id, **params) -> Optional[ContentPolicyBatchResponse]`
- `edit(policy_id, *, account_id, **params) -> Optional[ContentPolicyEditResponse]`
- `get(policy_id, *, account_id) -> Optional[ContentPolicyGetResponse]`

New types:
```python
from cloudflare.types.email_security.settings import (
    ContentPolicyCreateResponse,
    ContentPolicyListResponse,
    ContentPolicyDeleteResponse,
    ContentPolicyBatchResponse,
    ContentPolicyEditResponse,
    ContentPolicyGetResponse,
)
```

**Email Sending Suppressions** (`client.email_sending.suppressions`)

- `create(*, account_id, **params) -> SuppressionCreateResponse`
- `list(*, account_id, **params) -> SyncCursorPagination[SuppressionListResponse]`
- `delete(suppression_id, *, account_id) -> SuppressionDeleteResponse`
- `edit(suppression_id, *, account_id, **params) -> SuppressionEditResponse`
- `get(suppression_id, *, account_id) -> SuppressionGetResponse`
- `import_(*, account_id, **params) -> SuppressionImportResponse`

New types:
```python
from cloudflare.types.email_sending import (
    SuppressionCreateResponse,
    SuppressionListResponse,
    SuppressionDeleteResponse,
    SuppressionEditResponse,
    SuppressionGetResponse,
    SuppressionImportResponse,
)
```

**Zones NEL** (`client.zones.nel`)

- `edit(*, zone_id, **params) -> Setting`
- `get(*, zone_id) -> Setting`

**Spectrum Protocols** (`client.spectrum.protocols`)

- `list(*, zone_id) -> SyncSinglePage[ProtocolListResponse]`

New types:
```python
from cloudflare.types.spectrum import ProtocolListResponse
```

**SSL Recommendations** (`client.ssl.recommendations`)

- `get(*, zone_id) -> RecommendationGetResponse`

New types:
```python
from cloudflare.types.ssl import RecommendationGetResponse
```

**User Spectrum Analytics Zone Reports** (`client.user.spectrum_analytics.zones.reports`)

- `get(*, **params) -> ReportGetResponse`

New types:
```python
from cloudflare.types.user.spectrum_analytics.zones import ReportGetResponse
```

**Browser Rendering Live View** (`client.browser_rendering.devtools.browser.live_view`)

- `create(browser_session_id, *, account_id, **params) -> LiveViewCreateResponse`

**Precursor** (`client.precursor`)

Top-level resource for precursor configuration management.

- `update(*, account_id, **params) -> Optional[PrecursorConfig]`
- `get(*, account_id) -> Optional[PrecursorConfig]`

New types:
```python
from cloudflare.types.precursor import PrecursorConfig
```

---

## 5.6.0 (2026-07-22)

Full Changelog: [v5.5.0...v5.6.0](https://github.com/cloudflare/cloudflare-python/compare/v5.5.0...v5.6.0)

### Breaking Changes

* **accounts:** The `create()` and `get()` methods have been removed from `client.accounts.subscriptions`. The `SubscriptionCreateParams` type is no longer available.
* **acm:** The `CertificateAuthority` type has been removed from `cloudflare.types.acm`.
* **certificate_authorities:** The `HostnameAssociation` type has been removed from `cloudflare.types.certificate_authorities`.
* **cloudforce_one:** The `indicator_types` sub-resource has been removed from `client.cloudforce_one.threat_events`. Use the new `client.cloudforce_one.threat_events.indicators.types` resource instead.
* **hyperdrive:** The pagination type for `client.hyperdrive.configs.list()` changed from `SyncSinglePage` to `SyncV4PagePaginationArray`. Code that relied on single-page iteration semantics may need adjustment.
* **load_balancers:** All methods on `client.load_balancers` now use a polymorphic `/{account_or_zone}/{account_or_zone_id}/load_balancers` endpoint pattern instead of the previous `/zones/{zone_id}/load_balancers`. Method signatures now accept either `account_id` or `zone_id`.
* **moq:** The `rotate()` method and `TokenRotateResponse` type have been removed from `client.moq.relays.tokens`. Use the new `create()`, `list()`, and `delete()` methods instead.
* **mtls_certificates:** The `MTLSCertificate` type has been replaced with `MTLSCertificateGetResponse`, `MTLSCertificateListResponse`, and `MTLSCertificateDeleteResponse`. The return types of `list()`, `delete()`, and `get()` have changed accordingly.
* **custom_certificates:** The `Status` type has been removed from `cloudflare.types.custom_certificates`.
* **ssl:** The `Host`, `Status`, and `ValidationMethod` types have been removed from `cloudflare.types.ssl`. The `hosts` parameter on `client.ssl.certificate_packs.create()` changed from `SequenceNotStr[Host]` to `SequenceNotStr[str]`.
* **zero_trust:** The `setup_flows` sub-resource has been removed from `client.zero_trust.casb.applications`. The `get()` method endpoint changed from `/accounts/{account_id}/one/applications/{slug}` to `/accounts/{account_id}/one/applications/{application_id}`.

### Features

* **analytics_query:** add analytics_query resource with `summary()`, `timeseries()`, and `top_n()` methods, plus `data_security.content_findings` and `data_security.findings` sub-resources ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **ai_audit:** add `client.ai_audit.robots` resource with `bulk_get()` and `get()` methods ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **cloudforce_one:** add extensive threat_events sub-resources: `aggregate`, `graphql`, `graph`, `queries`, `relationships`, `indicators` (with `aggregate`, `types`, `by_dataset`), `tags` (with `categories`, `indicators`), `target_industries`, `categories`, and `datasets` ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **magic_transit:** add `client.magic_transit.connectors.interrupts` resource with `create()` and `list()` methods ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **moq:** add `create()`, `list()`, and `delete()` methods to `client.moq.relays.tokens` ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **registrar_sandbox:** add registrar_sandbox resource with `check()`, `search()`, and sub-resources for `registrations`, `registration_status`, and `update_status` ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **zero_trust:** add `client.zero_trust.casb.applications.auth_methods` resource with `list()` method ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))
* **zero_trust:** add comprehensive CASB posture management: `client.zero_trust.casb.posture` with sub-resources for `findings` (list, export, ignore, unignore, tune/reset severity), `finding_types`, `content`, `exports`, `remediations`, and `webhooks` ([7245164](https://github.com/cloudflare/cloudflare-python/commit/72451646f))

#### New Resources

**AIAudit Robots** (`client.ai_audit.robots`)

- `bulk_get(*, zone_id, **params) -> Optional[RobotBulkGetResponse]`
- `get(*, zone_id, **params) -> Optional[RobotGetResponse]`

New types:
```python
from cloudflare.types.ai_audit import RobotBulkGetResponse, RobotGetResponse
```

**MagicTransit Connector Interrupts** (`client.magic_transit.connectors.interrupts`)

- `create(connector_id, *, account_id, **params) -> InterruptCreateResponse`
- `list(connector_id, *, account_id) -> SyncSinglePage[InterruptListResponse]`

New types:
```python
from cloudflare.types.magic_transit.connectors import (
    InterruptCreateResponse,
    InterruptListResponse,
)
```

**CASB Application Auth Methods** (`client.zero_trust.casb.applications.auth_methods`)

- `list(application_id, *, account_id) -> AuthMethodListResponse`

New types:
```python
from cloudflare.types.zero_trust.casb.applications import AuthMethodListResponse
```

**MoQ Relay Tokens** (`client.moq.relays.tokens`)

- `create(relay_id, *, account_id, **params) -> Optional[TokenCreateResponse]`
- `list(relay_id, *, account_id) -> Optional[TokenListResponse]`
- `delete(jti, *, account_id, relay_id) -> TokenDeleteResponse`

New types:
```python
from cloudflare.types.moq.relays import (
    TokenCreateResponse,
    TokenListResponse,
    TokenDeleteResponse,
)
```

**CloudforceOne ThreatEvents Sub-Resources** (`client.cloudforce_one.threat_events`)

The following sub-resources were added under `client.cloudforce_one.threat_events`:

- `aggregate`
- `graphql`
- `graph`
- `queries`
- `relationships`
- `indicators` (with `aggregate`, `types`, `by_dataset` sub-resources)
- `tags` (with `categories`, `indicators` sub-resources)
- `target_industries`
- `categories`
- `datasets`

**AnalyticsQuery** (`client.analytics_query`)

Query analytics data across datasets with summary, timeseries, and top-N aggregations.

- `summary(dataset, *, account_id, **params) -> AnalyticsQuerySummaryResponse`
- `timeseries(dataset, *, account_id, **params) -> AnalyticsQueryTimeseriesResponse`
- `top_n(dataset, *, account_id, **params) -> SyncSinglePage[AnalyticsQueryTopNResponse]`

New types:
```python
from cloudflare.types import (
    AnalyticsQuerySummaryResponse,
    AnalyticsQueryTimeseriesResponse,
    AnalyticsQueryTopNResponse,
)
```

**DataSecurity ContentFindings** (`client.analytics_query.data_security.content_findings`)

- `top_n(*, account_id, **params) -> SyncSinglePage[ContentFindingTopNResponse]`

**DataSecurity Findings** (`client.analytics_query.data_security.findings`)

- `summary(*, account_id, **params) -> FindingSummaryResponse`
- `timeseries(*, account_id, **params) -> FindingTimeseriesResponse`

**RegistrarSandbox** (`client.registrar_sandbox`)

Sandbox environment for domain registration operations.

- `check(*, account_id, **params) -> RegistrarSandboxCheckResponse`
- `search(*, account_id, **params) -> RegistrarSandboxSearchResponse`

**Registrations** (`client.registrar_sandbox.registrations`)

- `create(*, account_id, **params) -> RegistrationCreateResponse`
- `list(*, account_id, **params) -> SyncCursorPagination[RegistrationListResponse]`
- `edit(domain_id, *, account_id, **params) -> RegistrationEditResponse`
- `get(domain_id, *, account_id) -> RegistrationGetResponse`

**RegistrationStatus** (`client.registrar_sandbox.registration_status`)

- `get(domain_name, *, account_id) -> RegistrationStatusGetResponse`

New types:
```python
from cloudflare.types.registrar_sandbox import RegistrationStatusGetResponse
```

**UpdateStatus** (`client.registrar_sandbox.update_status`)

- `get(domain_name, *, account_id) -> UpdateStatusGetResponse`

New types:
```python
from cloudflare.types.registrar_sandbox import UpdateStatusGetResponse
```

**CASB Posture** (`client.zero_trust.casb.posture`)

Full CASB posture management with findings, remediation, and webhook support.

- `posture.findings.list(*, account_id, **params) -> SyncV4PagePaginationArray[FindingListResponse]`
- `posture.findings.export(*, account_id, **params) -> Optional[FindingExportResponse]`
- `posture.findings.get(finding_id, *, account_id) -> Optional[FindingGetResponse]`
- `posture.findings.ignore(*, account_id, **params) -> Optional[FindingIgnoreResponse]`
- `posture.findings.unignore(*, account_id, **params) -> Optional[FindingUnignoreResponse]`
- `posture.findings.tune_severity(finding_id, *, account_id, **params) -> Optional[FindingTuneSeverityResponse]`
- `posture.findings.reset_severity(finding_id, *, account_id) -> Optional[FindingResetSeverityResponse]`
- `posture.findings.instances.list(*, account_id, **params) -> SyncV4PagePaginationArray[InstanceListResponse]`
- `posture.webhooks.create(*, account_id, **params) -> WebhookCreateResponse`
- `posture.webhooks.list(*, account_id) -> SyncSinglePage[WebhookListResponse]`
- `posture.remediations.jobs.create(*, account_id, **params) -> JobCreateResponse`
- `posture.remediations.jobs.list(*, account_id, **params) -> SyncV4PagePaginationArray[JobListResponse]`

New types:
```python
from cloudflare.types.zero_trust.casb.posture import (
    FindingListResponse,
    FindingExportResponse,
    FindingGetResponse,
    FindingIgnoreResponse,
    FindingUnignoreResponse,
    FindingTuneSeverityResponse,
    FindingResetSeverityResponse,
)
```

**FindingTypes** (`client.zero_trust.casb.posture.finding_types`)

- `list(*, account_id, **params) -> SyncV4PagePaginationArray[FindingTypeListResponse]`
- `get(finding_type_id, *, account_id) -> Optional[FindingTypeGetResponse]`

New types:
```python
from cloudflare.types.zero_trust.casb.posture import (
    FindingTypeListResponse,
    FindingTypeGetResponse,
)
```

**Content** (`client.zero_trust.casb.posture.content`)

- `list(*, account_id, **params) -> SyncV4PagePaginationArray[ContentListResponse]`
- `export(*, account_id, **params) -> Optional[ContentExportResponse]`

New types:
```python
from cloudflare.types.zero_trust.casb.posture import (
    ContentListResponse,
    ContentExportResponse,
)
```

**Exports** (`client.zero_trust.casb.posture.exports`)

- `list(*, account_id, **params) -> SyncV4PagePaginationArray[ExportListResponse]`
- `get(id, *, account_id) -> Optional[ExportGetResponse]`

New types:
```python
from cloudflare.types.zero_trust.casb.posture import (
    ExportListResponse,
    ExportGetResponse,
)
```

## 5.5.0 (2026-07-10)

Full Changelog: [v5.4.0...v5.5.0](https://github.com/cloudflare/cloudflare-python/compare/v5.4.0...v5.5.0)

### Breaking Changes

* **ssl:** The `recommendations` sub-resource has been removed. `client.ssl.recommendations.get()` and the `RecommendationGetResponse` type are no longer available.
* **email_routing:** The `list` method has been removed from `client.email_routing.rules`. Only `create`, `update`, `delete`, and `get` remain. The `RuleListParams` type has been removed.
* **zero_trust:** The `UserPolicyCheckGeo` type has been removed from `cloudflare.types.zero_trust.access.applications`. The geo information is now inlined as `UserIdentityGeo` within `UserPolicyCheckListResponse`.
* **zero_trust:** The pagination type for `client.zero_trust.devices.ip_profiles.list()` changed from `SyncSinglePage` to `SyncV4PagePaginationArray`. Code that relied on single-page iteration semantics may need adjustment.
* **aisearch:** The `SourceParamsWebCrawlerStoreOptions` type and the `store_options` field on `SourceParamsWebCrawler` have been removed from instance create/update params and responses. The `parse_type` enum value `"feed-rss"` has been removed (only `"sitemap"` and `"crawl"` remain). The `search_query` field on `InstanceSearchResponse` and `NamespaceSearchResponse` changed from required `str` to `Optional[str]`. A new required `query_kind` field (`Literal["text", "image", "multimodal"]`) has been added to search responses.
* **zero_trust:** In `Organization` and related params, `MfaSSHPivKeyRequirements` has been renamed to `MfaPivKeyRequirements`, the `mfa_ssh_piv_key_requirements` field has been renamed to `mfa_piv_key_requirements`, and the `allowed_authenticators` enum value `"ssh_piv_key"` has been changed to `"piv_key"`.

### Features

* **email_auth:** add email_auth resource ([43fb66a](https://github.com/cloudflare/cloudflare-python/commit/43fb66a7e))
* **moq:** add moq resource ([c409a18](https://github.com/cloudflare/cloudflare-python/commit/c409a1818))
* **logs:** add log_explorer sub-resource with query, datasets, and available datasets ([b8896ca](https://github.com/cloudflare/cloudflare-python/commit/b8896ca79))
* **email_security:** add bulk message operations to investigate ([e96350d](https://github.com/cloudflare/cloudflare-python/commit/e96350d9a))
* **aisearch:** add multimodal support with image_url content parts and new `@cf/qwen/qwen3-vl-embedding-2b` embedding model ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **zero_trust:** add Worker destination types (`WorkerDestination`, `PreviewWorkerDestination`, `AllWorkersDestination`, `AllPreviewWorkersDestination`) to Access applications and `eager_redirect_cookie_setting` field to self-hosted applications ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **magic_transit:** add `primary` and `site_id` fields to connector create/edit params ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **rulesets:** add `Vary` cache settings with `ActionParametersVary`, `ActionParametersVaryDefault`, and `ActionParametersVaryHeaders` types ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **cloudforce_one:** `threat_events.datasets.list()` now accepts optional params ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **email_security:** add `expected_disposition` param to `investigate.move.create()` and `investigate.move.bulk()` ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **email_routing:** add `support_subaddress` field to `Settings` response type ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **zero_trust:** add `max_ttl_secs` field to `GatewayConfigurationSettings` and new `MaxTTL` type to gateway `Location` for DNS TTL cap control ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **zero_trust:** add `GlobalAcceleration` type to default and custom device policy settings ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **accounts:** add `category` field to `PermissionGroupGetResponse` and `PermissionGroupListResponse` for account and user tokens ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))

#### New Resources

**EmailAuth** (`client.email_auth`)

DMARC report management and SPF inspection for email authentication.

**DMARCReports** (`client.email_auth.dmarc_reports`)

- `edit(*, zone_id, **params) -> Optional[DMARCReportEditResponse]`
- `get(*, zone_id) -> Optional[DMARCReportGetResponse]`

New types:
```python
from cloudflare.types.email_auth import DMARCReportEditResponse, DMARCReportGetResponse
```

**SPF Inspect** (`client.email_auth.spf.inspect`)

- `get(*, zone_id, **params) -> Optional[InspectGetResponse]`

New types:
```python
from cloudflare.types.email_auth.spf import InspectGetResponse
```

**MoQ** (`client.moq`)

Media over QUIC relay management.

**Relays** (`client.moq.relays`)

- `create(*, account_id, **params) -> Optional[RelayCreateResponse]`
- `update(relay_id, *, account_id, **params) -> Optional[RelayUpdateResponse]`
- `list(*, account_id, **params) -> SyncSinglePage[RelayListResponse]`
- `delete(relay_id, *, account_id) -> object`
- `get(relay_id, *, account_id) -> Optional[RelayGetResponse]`

New types:
```python
from cloudflare.types.moq import (
    RelayCreateResponse,
    RelayUpdateResponse,
    RelayListResponse,
    RelayGetResponse,
)
```

**Tokens** (`client.moq.relays.tokens`)

- `rotate(relay_id, *, account_id, **params) -> Optional[TokenRotateResponse]`

New types:
```python
from cloudflare.types.moq.relays import TokenRotateResponse
```

**Log Explorer** (`client.logs.log_explorer`)

SQL-based log querying and dataset management.

**Query** (`client.logs.log_explorer.query`)

- `sql(body, *, account_id, zone_id, **params) -> SyncSinglePage[QuerySqlResponse]`

New types:
```python
from cloudflare.types.logs.log_explorer import QuerySqlResponse
```

**Datasets** (`client.logs.log_explorer.datasets`)

- `create(*, account_id, zone_id, **params) -> Optional[Dataset]`
- `update(dataset_id, *, account_id, zone_id, **params) -> Optional[Dataset]`
- `list(*, account_id, zone_id, **params) -> SyncSinglePage[DatasetSummary]`
- `get(dataset_id, *, account_id, zone_id) -> Optional[Dataset]`

**Available** (`client.logs.log_explorer.datasets.available`)

- `list(*, account_id, zone_id) -> SyncSinglePage[AvailableDataset]`

New types:
```python
from cloudflare.types.logs.log_explorer import (
    Dataset,
    DatasetSummary,
    CreateRequest,
    UpdateRequest,
)
from cloudflare.types.logs.log_explorer.datasets import AvailableDataset, AvailableList
```

**Email Security Investigate Bulk** (`client.email_security.investigate.bulk`)

Bulk message movement and quarantine release operations.

- `create(*, account_id, **params) -> BulkCreateResponse`
- `list(*, account_id, **params) -> SyncV4PagePaginationArray[BulkListResponse]`
- `delete(job_id, *, account_id) -> BulkDeleteResponse`
- `get(job_id, *, account_id) -> BulkGetResponse`

**Cancel** (`client.email_security.investigate.bulk.cancel`)

- `create(job_id, *, account_id) -> CancelCreateResponse`

**Messages** (`client.email_security.investigate.bulk.messages`)

- `list(job_id, *, account_id, **params) -> SyncV4PagePaginationArray[MessageListResponse]`

New types:
```python
from cloudflare.types.email_security.investigate import (
    BulkCreateResponse,
    BulkListResponse,
    BulkDeleteResponse,
    BulkGetResponse,
)
from cloudflare.types.email_security.investigate.bulk import (
    CancelCreateResponse,
    MessageListResponse,
)
```

### Chores

* **billing:** update generated types and methods ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **pipelines:** update generated types and methods ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))
* **workers:** update generated types and methods ([de12426](https://github.com/cloudflare/cloudflare-python/commit/de1242647))

## 5.4.0 (2026-06-16)

Full Changelog: [v5.3.0...v5.4.0](https://github.com/cloudflare/cloudflare-python/compare/v5.3.0...v5.4.0)

### Features

* feat(ai_gateway): add custom_providers resource ([b982ff3](https://github.com/cloudflare/cloudflare-python/commit/b982ff391eab267ef16c719d0fc798d970292ed2))
* feat(api): map ipsec_tunnels/psk, sites/app_policies and cf1_sites for magic-on-ramps ([5d8e422](https://github.com/cloudflare/cloudflare-python/commit/5d8e422736d8e044d2c73065cbb8595573b2656d))
* feat(ct_alerter): add CT alerting subscription endpoint mappings ([5bb529c](https://github.com/cloudflare/cloudflare-python/commit/5bb529c2eabe4ce0c23cddbf8073c6a025dc3024))
* feat(tenants): add tenants resource SDK mapping [PT-2567] ([7677b4c](https://github.com/cloudflare/cloudflare-python/commit/7677b4c9566495b627b2cd90c9220268f9c6c46d))


### Chores

* **api:** update composite API spec ([2b0e738](https://github.com/cloudflare/cloudflare-python/commit/2b0e7388107c4110489484c2b38d4d9295b15af2))
* **api:** update composite API spec ([c7202c9](https://github.com/cloudflare/cloudflare-python/commit/c7202c9f9215a179b17362439c59b2e99566ab40))
* **api:** update composite API spec ([f94e4de](https://github.com/cloudflare/cloudflare-python/commit/f94e4de91421e736243f75eee987c888f06d8f0b))
* **api:** update composite API spec ([656f973](https://github.com/cloudflare/cloudflare-python/commit/656f97390d51da3e224e67f2305d6d46f7ae239a))
* **api:** update composite API spec ([05e802d](https://github.com/cloudflare/cloudflare-python/commit/05e802d1940e1b0bfe59a25c388b83f53edd238e))
* **api:** update composite API spec ([3817b57](https://github.com/cloudflare/cloudflare-python/commit/3817b571d02b2d23f087bbdb574853632d0bc1db))
* **api:** update composite API spec ([3e26c73](https://github.com/cloudflare/cloudflare-python/commit/3e26c739c29586ab33e05bb4dc6673d06748d013))
* **api:** update composite API spec ([0ff89f9](https://github.com/cloudflare/cloudflare-python/commit/0ff89f99ddfbaf078d3b20eada5fd2bc4139fc65))
* **api:** update composite API spec ([eeec39a](https://github.com/cloudflare/cloudflare-python/commit/eeec39a7ab478625ead7a1e6276c1c258ff574fd))
* **api:** update composite API spec ([45260b9](https://github.com/cloudflare/cloudflare-python/commit/45260b91f48ed30eb69f1ecd184f245b03a59146))
* **api:** update composite API spec ([72eb205](https://github.com/cloudflare/cloudflare-python/commit/72eb20551c18d2cae3dfbef960a12ff22b4a7de7))
* **internal:** codegen related update ([86bdf98](https://github.com/cloudflare/cloudflare-python/commit/86bdf981e37d4b028f4e555d7e0b1e76324f23b3))

## 5.3.0 (2026-06-11)

Full Changelog: [v5.2.0...v5.3.0](https://github.com/cloudflare/cloudflare-python/compare/v5.2.0...v5.3.0)

### Features

* **ai_audit:** add ai_audit resource ([d0efa14](https://github.com/cloudflare/cloudflare-python/commit/d0efa14f7828a24f18795bd8f805bde77f8b00af))
* **billing:** update codegen output ([7e3d4f7](https://github.com/cloudflare/cloudflare-python/commit/7e3d4f746e5cfa219a37f59d8937dbce0b0f82cb))
* chore: skip failing Go SDK tests for workers bulk secret update ([c705bbb](https://github.com/cloudflare/cloudflare-python/commit/c705bbb4c0f0052e5d9dc6085edbc66da07788ad))
* **custom_csrs:** add custom_csrs resource ([1a65a8d](https://github.com/cloudflare/cloudflare-python/commit/1a65a8d8e5908b1e8b2d5a4eaf59706f5834e4c2))
* **dls:** add dls resource ([a7fcbad](https://github.com/cloudflare/cloudflare-python/commit/a7fcbada30168f18c1eba24c8a400b4675827008))
* **email_security:** update codegen output ([872b610](https://github.com/cloudflare/cloudflare-python/commit/872b61088d344da9b25463eec8fbb035ac51093b))
* feat: add custom_csrs Stainless config (zone + account) ([235ed9b](https://github.com/cloudflare/cloudflare-python/commit/235ed9ba695b42e98255bdeebed87ff2d6f14e4e))
* feat(access): add idp_federation_grants resource ([4b724b0](https://github.com/cloudflare/cloudflare-python/commit/4b724b0b1464369c82896f60406ac63269fdbc22))
* feat(ai_audit): add robots route mappings for APIX-785 ([5ea6509](https://github.com/cloudflare/cloudflare-python/commit/5ea650945d77d38631e6e5b56a4f5a51d17a873a))
* feat(api): add csam_scanner Stainless resource (TMD-1300, LRSP-1810) ([2cf53e2](https://github.com/cloudflare/cloudflare-python/commit/2cf53e2bb5433f5d841cc8a3fb25bb49b26ac39a))
* feat(api): add tenant custom nameservers resource mapping ([1260f11](https://github.com/cloudflare/cloudflare-python/commit/1260f1182b3d8e715928852ed1e88d727e7459b0))
* feat(api): sync workflows API endpoints (2 new) ([ab25412](https://github.com/cloudflare/cloudflare-python/commit/ab254121224485839c1f3c1da11ad3a9b83ed120))
* feat(dex): add device ISPs endpoint mapping ([fb51578](https://github.com/cloudflare/cloudflare-python/commit/fb51578010e79acf564b50d805d637541815f79a))
* feat(dlp): add custom prompt topics endpoint [production] ([116abcb](https://github.com/cloudflare/cloudflare-python/commit/116abcbfae46e4190b3fc592eb6b4435c468a168))
* feat(email_security): add url_ignore_patterns and sending_domain_restrictions endpoints ([a038d94](https://github.com/cloudflare/cloudflare-python/commit/a038d948c88d15a2154d1896a44829e183707e19))
* feat(oauth): Add SDK support for oauth clients and scopes ([82cc646](https://github.com/cloudflare/cloudflare-python/commit/82cc646be0397e5ed410c30c2881cee5a6508583))
* feat(resource_sharing): add Terraform resource definitions for shares ([b9d7b79](https://github.com/cloudflare/cloudflare-python/commit/b9d7b797d3a2ea59533d07d281143928a68a4687))
* feat(resource_tagging): add summary endpoint mapping ([65beeea](https://github.com/cloudflare/cloudflare-python/commit/65beeea39b992bc90ebb12d1f3abe3667acc6d65))
* feat(snippets): add terraform id_property annotations for snippet and snippet_rules ([ce2f012](https://github.com/cloudflare/cloudflare-python/commit/ce2f0120d7c1e110a9f032114b55763fef0af1d0))
* feat(workers): adds Workers &gt; Observability > Live Tail resources ([6a13d99](https://github.com/cloudflare/cloudflare-python/commit/6a13d99214fd190bc3e59a1c968bf3c37fa0f632))
* feat(workers): adds Workers &gt; Observability > Shared Queries resources ([42f37a3](https://github.com/cloudflare/cloudflare-python/commit/42f37a36e36fc6ad5a5345515627e4bc9d0841fe))
* fix(dns): Exclude dns_records From combineCloudflareResources in Prod Config (APIX-981) ([7e5da92](https://github.com/cloudflare/cloudflare-python/commit/7e5da92440b525eaff14d05cba1b5f099373508a))
* **organizations:** update codegen output ([bbaf331](https://github.com/cloudflare/cloudflare-python/commit/bbaf331ab0531e42bd09decd3a85db918b98191f))
* **realtime_kit:** update codegen output ([e9b1086](https://github.com/cloudflare/cloudflare-python/commit/e9b1086dbcb88426e6340919a758421cc76e1da1))
* **secrets_store:** update codegen output ([c1c6173](https://github.com/cloudflare/cloudflare-python/commit/c1c6173be47433e11c8638526135e0fafe11b27d))
* **workers:** update codegen output ([5925d38](https://github.com/cloudflare/cloudflare-python/commit/5925d388fa1ddd77e5c6ce6d1fb4eefc2a59a096))
* **zero_trust:** update codegen output ([fc596ad](https://github.com/cloudflare/cloudflare-python/commit/fc596ad416b2d28d0c83524bd97a7ea4a5cd1df8))


### Bug Fixes

* **addressing:** restore regional_hostnames sub-resource ([4d04810](https://github.com/cloudflare/cloudflare-python/commit/4d0481058b267b697907e089dbfbb06a7311620b))


### Chores

* **acm:** update codegen output ([eda74c9](https://github.com/cloudflare/cloudflare-python/commit/eda74c99c3dae8172510933a447136afaad15e6d))
* **addressing:** update codegen output ([1d760ad](https://github.com/cloudflare/cloudflare-python/commit/1d760ad9890e78da913e8feb9e3b57f88bf00fd5))
* **aisearch:** update codegen output ([d4fd61d](https://github.com/cloudflare/cloudflare-python/commit/d4fd61d2b0c972538cdfb27baa926d12f4f42b36))
* **ai:** update codegen output ([b2b40bb](https://github.com/cloudflare/cloudflare-python/commit/b2b40bb4155d933d6336dca094d5c61c990f776e))
* **api_gateway:** update codegen output ([1ed70ec](https://github.com/cloudflare/cloudflare-python/commit/1ed70ec92724fe2838c2d61e6d5554249781ebb9))
* **api:** update composite API spec ([df4bf20](https://github.com/cloudflare/cloudflare-python/commit/df4bf2083955dd860bd34b9e983c4e47fed52d11))
* **api:** update composite API spec ([f88efed](https://github.com/cloudflare/cloudflare-python/commit/f88efedc777742aed07a10f516bf38f856d16462))
* **api:** update composite API spec ([615120d](https://github.com/cloudflare/cloudflare-python/commit/615120d8945a1ace082539c211c57c6333fcd4e0))
* **api:** update composite API spec ([ea8bb23](https://github.com/cloudflare/cloudflare-python/commit/ea8bb2365e76ffe7949d98b462b70889907adbda))
* **api:** update composite API spec ([6bdc0f8](https://github.com/cloudflare/cloudflare-python/commit/6bdc0f83244ff885d01f1eca982b8c26ddaca9e1))
* **api:** update composite API spec ([c4f868e](https://github.com/cloudflare/cloudflare-python/commit/c4f868ed040923d2bf790ac5a909b5677879c8ba))
* **api:** update composite API spec ([09ece76](https://github.com/cloudflare/cloudflare-python/commit/09ece763faed80422ba22a207234166b6a3f3967))
* **api:** update composite API spec ([c0d2ad2](https://github.com/cloudflare/cloudflare-python/commit/c0d2ad2104ebee58e5faf757a94ae670dda86879))
* **api:** update composite API spec ([586a864](https://github.com/cloudflare/cloudflare-python/commit/586a864bbe16c765a9a35949391461bfc61498ef))
* **api:** update composite API spec ([fae1b3c](https://github.com/cloudflare/cloudflare-python/commit/fae1b3cc9c284b392b582e73518c45e7e7362243))
* **api:** update composite API spec ([6cd86a9](https://github.com/cloudflare/cloudflare-python/commit/6cd86a9d78e3ea146af2f06a89e0ba54a4364086))
* **api:** update composite API spec ([b89e415](https://github.com/cloudflare/cloudflare-python/commit/b89e415150042a1d512fd7e221ec2739cfe422eb))
* **api:** update composite API spec ([5fe06d2](https://github.com/cloudflare/cloudflare-python/commit/5fe06d2198d3657133ce17ff34c2e58f46c1e581))
* **api:** update composite API spec ([248ef29](https://github.com/cloudflare/cloudflare-python/commit/248ef2934e53a19d918402265330db6abec4eaa0))
* **api:** update composite API spec ([1014d23](https://github.com/cloudflare/cloudflare-python/commit/1014d23e4162aa5669d5cd986f5b10217d60fd34))
* **api:** update composite API spec ([2efef30](https://github.com/cloudflare/cloudflare-python/commit/2efef304e693de2f16d251beada0cacf043a3c83))
* **api:** update composite API spec ([ec06854](https://github.com/cloudflare/cloudflare-python/commit/ec06854210a46d87c4656be0242f97a30dda8479))
* **api:** update composite API spec ([dbdd926](https://github.com/cloudflare/cloudflare-python/commit/dbdd92624848d3a91f621bb2a614553d65165e87))
* **api:** update composite API spec ([58e1844](https://github.com/cloudflare/cloudflare-python/commit/58e1844503bd3fe73037576f7256e02fabda89f8))
* **api:** update composite API spec ([f314578](https://github.com/cloudflare/cloudflare-python/commit/f314578a9163c3d09087ab7f629953c58e7e277b))
* **api:** update composite API spec ([0ee1c04](https://github.com/cloudflare/cloudflare-python/commit/0ee1c04ef4beba3682440d7f4b01f92392efd448))
* **api:** update composite API spec ([a95f2b1](https://github.com/cloudflare/cloudflare-python/commit/a95f2b1e26204ab5aa9e265732f89b6e7204e1ba))
* **api:** update composite API spec ([983a618](https://github.com/cloudflare/cloudflare-python/commit/983a618b0ae7b5df1ea87001809037dd9ba45dc4))
* **api:** update composite API spec ([f82cfe9](https://github.com/cloudflare/cloudflare-python/commit/f82cfe9746003f43d014339e1518150fc0bdf58b))
* **api:** update composite API spec ([e572e2e](https://github.com/cloudflare/cloudflare-python/commit/e572e2ee245f76ea754c05db9b07e164a28f772e))
* **browser_rendering:** update codegen output ([7c891e8](https://github.com/cloudflare/cloudflare-python/commit/7c891e80cb4035b1ce1ef9e8f7eff3cf5f9f117f))
* **certificate_authorities:** update codegen output ([f5629c2](https://github.com/cloudflare/cloudflare-python/commit/f5629c253f9aeeecf78da69e6eeb9f4532964086))
* **client_certificates:** update codegen output ([c014ae3](https://github.com/cloudflare/cloudflare-python/commit/c014ae3768f342d1c9020467fa728b8de7be5915))
* **cloudforce_one:** update codegen output ([a461a15](https://github.com/cloudflare/cloudflare-python/commit/a461a15dd66339df6dcca7c56ffc9053451db0d6))
* **custom_certificates:** update codegen output ([820bf1f](https://github.com/cloudflare/cloudflare-python/commit/820bf1f3933d6ea1e163843192aaecd682b66dbe))
* **dns_firewall:** update codegen output ([ee98647](https://github.com/cloudflare/cloudflare-python/commit/ee9864760596243bb77e4aa98cc3243799608b53))
* **email_sending:** update codegen output ([2775ec1](https://github.com/cloudflare/cloudflare-python/commit/2775ec1e146de2c821132231e456d34b1b0af695))
* **hostnames:** update codegen output ([a295ea7](https://github.com/cloudflare/cloudflare-python/commit/a295ea7892010ed9bc83b2ac5c19d0df5ed55eea))
* **images:** update codegen output ([dcd6c23](https://github.com/cloudflare/cloudflare-python/commit/dcd6c23886ac440773b556ee8de408132d57d6d2))
* **intel:** update codegen output ([9e20f98](https://github.com/cloudflare/cloudflare-python/commit/9e20f98ac8857bf39f207380b23c068b3068eca9))
* **keyless_certificates:** update codegen output ([2e22a13](https://github.com/cloudflare/cloudflare-python/commit/2e22a13432e2fdf94ac6a0d1dbdc99c09a839030))
* **kv:** update codegen output ([1c61523](https://github.com/cloudflare/cloudflare-python/commit/1c615239a1e6f3319514874b6c1844d05b1ec2c9))
* **magic_transit:** update codegen output ([e6f19df](https://github.com/cloudflare/cloudflare-python/commit/e6f19dfeff3d9f2f6b6d5ceca10c87f4a2387859))
* **origin_ca_certificates:** update codegen output ([2db4fd8](https://github.com/cloudflare/cloudflare-python/commit/2db4fd8de081b9597aafaf26ef2ea09473aaf4d0))
* **pages:** update codegen output ([18e69ef](https://github.com/cloudflare/cloudflare-python/commit/18e69ef2b81bdd6f9362abc49089fdce60db7bc2))
* **pipelines:** update codegen output ([54d77a0](https://github.com/cloudflare/cloudflare-python/commit/54d77a0c3803905375334fe96c17bf677db9b4b4))
* **radar:** update codegen output ([4ecdcba](https://github.com/cloudflare/cloudflare-python/commit/4ecdcba288985fffbb6b399c25918293459d3196))
* remove files deleted on staging-next ([923e0c4](https://github.com/cloudflare/cloudflare-python/commit/923e0c498754fae812aea26b7803bb3600df8bdd))
* **resource_sharing:** update codegen output ([fb10919](https://github.com/cloudflare/cloudflare-python/commit/fb1091971a1bc00ff8687ad83a68387c53f118a7))
* **snippets:** update codegen output ([2fda51f](https://github.com/cloudflare/cloudflare-python/commit/2fda51fd0d6d95beb6ac92e76fcb8bfb205359d8))
* **spectrum:** update codegen output ([2482db5](https://github.com/cloudflare/cloudflare-python/commit/2482db5c8c0cf2bf07f6d1cc397e6a70d456909c))
* **ssl:** update codegen output ([112e002](https://github.com/cloudflare/cloudflare-python/commit/112e0021de2bf9caa92247714647a64da7745cfa))
* sync shared codegen files from staging-next ([82ca15e](https://github.com/cloudflare/cloudflare-python/commit/82ca15e9e68b06a086f49c94432ed0679f4206f1))
* **workers_for_platforms:** update codegen output ([27f97c7](https://github.com/cloudflare/cloudflare-python/commit/27f97c7abd242e50219d657d2f641b192be5dba8))
* **workflows:** update codegen output ([8fdc5dd](https://github.com/cloudflare/cloudflare-python/commit/8fdc5dddde7bc16582a2e88f8062271a41315c02))
* **zones:** update codegen output ([6add91d](https://github.com/cloudflare/cloudflare-python/commit/6add91d7edd2ecdf2aa6b24f78ea6820d3f2936f))

## 5.2.0 (2026-05-21)

Full Changelog: [v5.1.0...v5.2.0](https://github.com/cloudflare/cloudflare-python/compare/v5.1.0...v5.2.0)

### Features

* **ai_gateway:** update generated types and methods ([4923bbb](https://github.com/cloudflare/cloudflare-python/commit/4923bbb97bb42db7e8a6ae54cfa29d2e5bd99d47))
* **ai_security:** add ai_security resource ([29cb585](https://github.com/cloudflare/cloudflare-python/commit/29cb58506942df30e0cb087f2d7f211a53360d05))
* **cache:** update generated types and methods ([b7ae845](https://github.com/cloudflare/cloudflare-python/commit/b7ae845ad230f7db0aebfa30f84e6c7c0266278d))
* **ddos_protection:** add ddos_protection resource ([87f7e95](https://github.com/cloudflare/cloudflare-python/commit/87f7e95e47142d94642fa3ae865559b6c3af989b))
* **load_balancers:** update generated types and methods ([bb6815d](https://github.com/cloudflare/cloudflare-python/commit/bb6815d0212081da8f2e0e834d6d30e5fce78c41))
* **r2:** update generated types and methods ([72d2149](https://github.com/cloudflare/cloudflare-python/commit/72d2149e5b7905c4caf266dbefffa626eb4c2d13))
* **radar:** update generated types and methods ([fb2f0c4](https://github.com/cloudflare/cloudflare-python/commit/fb2f0c41d93bf66b8fff170e460ab79d19fc9fbb))
* **secrets_store:** update generated types and methods ([636414f](https://github.com/cloudflare/cloudflare-python/commit/636414fc201aba49dc31e544f024a67a1e7b5082))
* **workers_for_platforms:** update generated types and methods ([7bfed3c](https://github.com/cloudflare/cloudflare-python/commit/7bfed3ced962e765b884e68ae4c1c48e56e1b6b5))
* **workers:** update generated types and methods ([0bdb685](https://github.com/cloudflare/cloudflare-python/commit/0bdb6858af43a110a91a5d770b69367aca922117))
* **zero_trust:** update generated types and methods ([aeff7d5](https://github.com/cloudflare/cloudflare-python/commit/aeff7d56432a1f6844b310f9ce7fca9ac09da5e5))


### Chores

* **acm:** update generated types and methods ([8b03b3d](https://github.com/cloudflare/cloudflare-python/commit/8b03b3dc081c0fa7cf6bbaca188927379c418b93))
* **ai:** update generated types and methods ([2f6bdf7](https://github.com/cloudflare/cloudflare-python/commit/2f6bdf7476969dad83fe85c0ae493d7b3f4fa58c))
* **api_gateway:** update generated types and methods ([5b79a34](https://github.com/cloudflare/cloudflare-python/commit/5b79a34891fe355456e1decebcf462ac1e171ff5))
* **cloudforce_one:** update generated types and methods ([fc72368](https://github.com/cloudflare/cloudflare-python/commit/fc723685b90eafb8a2f232c72e6f03dd4ad2f823))
* **d1:** update generated types and methods ([6a05b68](https://github.com/cloudflare/cloudflare-python/commit/6a05b682b6b8a3d1bc64440de52a17d4e8df9034))
* **email_security:** update generated types and methods ([c89d1ce](https://github.com/cloudflare/cloudflare-python/commit/c89d1ceeb880ff26c06707731b17e4f2e7041b3d))
* **intel:** update generated types and methods ([b097e5d](https://github.com/cloudflare/cloudflare-python/commit/b097e5d93a5a3c2626088a2132d75625755c2141))
* **logpush:** update generated types and methods ([f26713b](https://github.com/cloudflare/cloudflare-python/commit/f26713be3354fc403b062b15d0c191fadec283d0))
* **resource_sharing:** update generated types and methods ([792bf24](https://github.com/cloudflare/cloudflare-python/commit/792bf248ba72dfc93e5bc4b79734475ece24d52b))
* restore version ([9f99d4b](https://github.com/cloudflare/cloudflare-python/commit/9f99d4b9d86612713073afd9144de0512df6442b))
* sync shared codegen files from staging-next ([fbb556c](https://github.com/cloudflare/cloudflare-python/commit/fbb556c19cb25f308ba43c94959c669b772f6663))

## 5.1.0 (2026-05-06)

Full Changelog: [v5.0.0...v5.1.0](https://github.com/cloudflare/cloudflare-python/compare/v5.0.0...v5.1.0)

### Features

* **security_center:** add `audit_logs`, `classification`, and `context` sub-resources to insights ([ed7d261](https://github.com/cloudflare/cloudflare-python/commit/ed7d261e6))
* **zero_trust:** add `deployment_groups` sub-resource to devices ([7121a55](https://github.com/cloudflare/cloudflare-python/commit/7121a55d3))
* **aisearch:** update generated types and methods ([54b87759](https://github.com/cloudflare/cloudflare-python/commit/54b87759b))
* **email_security:** update generated types and methods ([23a979df](https://github.com/cloudflare/cloudflare-python/commit/23a979df2))
* **radar:** update generated types and methods ([b48274ef](https://github.com/cloudflare/cloudflare-python/commit/b48274ef7))
* **zones:** update generated types and methods ([f0a54099](https://github.com/cloudflare/cloudflare-python/commit/f0a540997))

#### Security Center - New Insights Sub-Resources

**AuditLogs** (`client.security_center.insights.audit_logs`)

- `list(*, account_id, zone_id, **params) -> SyncCursorPagination[AuditLogListResponse]`
- `list_by_insight(issue_id, *, account_id, zone_id, **params) -> SyncCursorPagination[AuditLogListByInsightResponse]`

New types:
```python
from cloudflare.types.security_center.insights import (
    AuditLogListResponse,
    AuditLogListByInsightResponse,
)
```

**Classification** (`client.security_center.insights.classification`)

- `update(issue_id, *, account_id, zone_id, **params) -> ClassificationUpdateResponse`

New types:
```python
from cloudflare.types.security_center.insights import ClassificationUpdateResponse
```

**Context** (`client.security_center.insights.context`)

- `get(issue_id, *, account_id) -> Optional[ContextGetResponse]`

New types:
```python
from cloudflare.types.security_center.insights import ContextGetResponse
```

#### Zero Trust - Device Deployment Groups

New sub-resource `client.zero_trust.devices.deployment_groups`:

- `create(*, account_id, **params) -> DeploymentGroup`
- `list(*, account_id, **params) -> SyncV4PagePaginationArray[DeploymentGroup]`
- `delete(group_id, *, account_id) -> DeploymentGroupDeleteResponse`
- `edit(group_id, *, account_id, **params) -> DeploymentGroup`
- `get(group_id, *, account_id) -> DeploymentGroup`

New types:
```python
from cloudflare.types.zero_trust.devices import DeploymentGroup, DeploymentGroupDeleteResponse
```

## 5.0.0 (2026-04-30)

Full Changelog: [v4.3.1...v5.0.0](https://github.com/cloudflare/cloudflare-python/compare/v4.3.1...v5.0.0)

This is a major release of the Cloudflare Python SDK. It drops support for
Python 3.8, adds 11 new API services, introduces optional aiohttp backend
support for improved async concurrency, and includes hundreds of type and
method updates across the entire API surface.

Please review the breaking changes below before upgrading. A migration guide
is available at [docs/migration-guides/v5.0.0-migration-guide.md](./docs/migration-guides/v5.0.0-migration-guide.md).

---

#### Breaking Changes

- **Python 3.8 is no longer supported.** The minimum required version is now Python 3.9. ([pyproject.toml](https://github.com/cloudflare/cloudflare-python/compare/v4.3.1...v5.0.0))
- **`typing-extensions` minimum version bumped** from `>=4.10` to `>=4.14`.

Additionally, the following resources have breaking changes:

- `abusereports`
- `acm.totaltls`
- `apigateway.configurations`
- `cloudforceone.threatevents`
- `d1.database`
- `intel.indicatorfeeds`
- `logpush.edge`
- `origintlsclientauth.hostnames`
- `queues.consumers`
- `radar.bgp`
- `rulesets.rules`
- `schemavalidation.schemas`
- `snippets`
- `zerotrust.dlp`
- `zerotrust.networks`

See the [v5.0.0 Migration Guide](./docs/migration-guides/v5.0.0-migration-guide.md) for upgrade instructions and resource-specific guidance.

---

#### Features

* **aiohttp backend support:** The async client now supports an optional `aiohttp` HTTP backend for improved concurrency performance. Install with `pip install cloudflare[aiohttp]` and use `DefaultAioHttpClient()` as the `http_client` parameter.
* **Python 3.13 and 3.14 support** added as tested classifiers.

##### New Services

The following top-level resources are new in this release:

* **AISearch** (`aisearch`): AI-powered search capabilities
* **Connectivity** (`connectivity`): Connectivity testing and diagnostics
* **EmailSending** (`email_sending`): Email send and send_raw endpoints
* **Fraud** (`fraud`): Fraud detection and prevention
* **GoogleTagGateway** (`google_tag_gateway`): Google Tag Gateway management
* **Organizations** (`organizations`): Organization audit logs and management
* **R2DataCatalog** (`r2_data_catalog`): R2 Data Catalog operations
* **RealtimeKit** (`realtime_kit`): Realtime communication (Calls/TURN)
* **ResourceTagging** (`resource_tagging`): Resource tagging and labeling
* **TokenValidation** (`token_validation`): Token validation configuration and rules
* **VulnerabilityScanner** (`vulnerability_scanner`): Vulnerability scanning, credential sets, and target environments

##### New Endpoints on Existing Services

* **accounts:** update generated types and methods
* **api_gateway:** add labels endpoints (WAM-1196)
* **billing:** add billable usage PayGo endpoint
* **brand_protection:** add v2 endpoints
* **browser_rendering:** add devtools methods (BRAPI-1051)
* **cache:** add origin cloud regions resource
* **custom_origin_trust_store:** enable custom origin trust store
* **dns:** add dns_records/usage endpoints (DNS-12466)
* **email_security:** add phishguard reports endpoint
* **iam:** add user_groups and user_group_members resources
* **radar:** add Botnet Threat Feed and Post-Quantum endpoints
* **workers:** add Observability Destinations resources (WO-989)
* **zero_trust:** add Access Users endpoint (AUTH-7071), DEX rules, Device IP Profile, Device Subnet, WARP Connector connections and failover endpoints, WARP Subnet endpoints, Gateway PAC files (GIN-1439)
* **zones:** add zone environments endpoints

##### Updated Services

Nearly every existing service received type and method updates through
composite API spec refreshes. Notable updates include:

* **email_security:** remove deprecated type definitions
* **radar:** restructured to use per-resource api.md sub-files (no client path changes)
* **workers_for_platforms:** update generated types
* **r2:** update generated types
* **fraud:** update generated types and methods


#### Bug Fixes

* **_models:** add `polymorphic_serialization` parameter to `model_dump` overrides ([342b5a8](https://github.com/cloudflare/cloudflare-python/commit/342b5a84daaf5c09e3e1612809d956d916a43621))
* **pipelines:** add `BaseModel` base to response `SchemaFieldStruct`/`SchemaFieldList` stubs ([d33af8b](https://github.com/cloudflare/cloudflare-python/commit/d33af8b5d5c1705fde4ae73efdbe3bfe3ba321df))
* **dlp:** add missing `model_rebuild`/`update_forward_refs` for `SharedEntryCustomEntry` classes ([25ec10c](https://github.com/cloudflare/cloudflare-python/commit/25ec10c814d138f8dea08a79f9984b70abb58477))
* **workers:** make `RunQueryParametersNeedleValue` a `BaseModel` with `arbitrary_types_allowed` ([6b7efbc](https://github.com/cloudflare/cloudflare-python/commit/6b7efbc51e6189ba18225c57637015f050060683))
* **stream:** remove duplicate `notification_url` field in webhook response types ([fc9fb2f](https://github.com/cloudflare/cloudflare-python/commit/fc9fb2f895c5de968f67c62bb599a6792be9fa8f))
* resolve pre-existing codegen type errors ([fed88d6](https://github.com/cloudflare/cloudflare-python/commit/fed88d6c5a5e482a9de595a1431915320fa11d23))
* **radar:** fix `type: ignore[call-arg]` placement for mypy compatibility ([fac9404](https://github.com/cloudflare/cloudflare-python/commit/fac9404ebfa1eb5383a3d3c54f49e4120eb8cd11))
* fix broken reference for the queues `consumer` model ([3f5cf39](https://github.com/cloudflare/cloudflare-python/commit/3f5cf39405b6b38fc594ce348d93a6e7da92c276))


#### Chores

* **build:** migrate from rye to uv for project management ([2f283c2](https://github.com/cloudflare/cloudflare-python/commit/2f283c29584b49e7c000f5e04aa5edc62db36ab9))
* **ci:** pin single Python version and pydantic v2 for test runs ([86676bc](https://github.com/cloudflare/cloudflare-python/commit/86676bca670d38d5947041bc5677138640dd6d92))
* **typing:** add mypy configuration with strict mode ([pyproject.toml](https://github.com/cloudflare/cloudflare-python/compare/v4.3.1...v5.0.0))
* **api:** 80+ composite API spec updates across the release cycle


#### Documentation

* add Authentication section to README ([70d934a](https://github.com/cloudflare/cloudflare-python/commit/70d934abd91cfa8f8444e0651ac97012c1d0edcf))
* add aiohttp backend usage instructions to README
* add MCP server integration badges (Cursor, VS Code)

## 5.0.0-beta.2 (2026-04-20)

Full Changelog: [v5.0.0-beta.1...v5.0.0-beta.2](https://github.com/cloudflare/cloudflare-python/compare/v5.0.0-beta.1...v5.0.0-beta.2)

### Features

* **abuse_reports:** update generated types and methods ([61ae69f](https://github.com/cloudflare/cloudflare-python/commit/61ae69f88c2bac2630a3079b597fddebde8d7e86))
* **accounts:** update generated types and methods ([2f2af75](https://github.com/cloudflare/cloudflare-python/commit/2f2af75446c7c0221a741efec0889021630c4df0))
* **acm:** update generated types and methods ([d8104ee](https://github.com/cloudflare/cloudflare-python/commit/d8104ee12cc4e761de3e7383521d32c651f629bb))
* **addressing:** update generated types and methods ([c757ba5](https://github.com/cloudflare/cloudflare-python/commit/c757ba583b145117b5853634c3c252cad80bde95))
* **ai_gateway:** update generated types and methods ([c8d5a84](https://github.com/cloudflare/cloudflare-python/commit/c8d5a84c121daf1c66aabb6a096b310eba1db6d3))
* **aisearch:** update generated types and methods ([b7ff8f4](https://github.com/cloudflare/cloudflare-python/commit/b7ff8f4d3f648d336c9ff829aff880ccf39fdc9d))
* **ai:** update generated types and methods ([5a22559](https://github.com/cloudflare/cloudflare-python/commit/5a225597b00b5401da05629e8bb83a14745efa98))
* **alerting:** update generated types and methods ([5e6647d](https://github.com/cloudflare/cloudflare-python/commit/5e6647de2717658c966b2d0d4e59fab61786ddef))
* **api_gateway:** update generated types and methods ([352a544](https://github.com/cloudflare/cloudflare-python/commit/352a5444bb6799051921c19fde91528791f0b24d))
* **argo:** update generated types and methods ([069e3d1](https://github.com/cloudflare/cloudflare-python/commit/069e3d16be241815d48d7aab9f2e14641eb1ce50))
* **audit_logs:** add audit_logs resource ([3b7936f](https://github.com/cloudflare/cloudflare-python/commit/3b7936fe88e54e3a06d1acf0f902a05294a56062))
* **billing:** update generated types and methods ([a33015c](https://github.com/cloudflare/cloudflare-python/commit/a33015c9c2f68478da4108116f0ab0d5b1b9e028))
* **botnet_feed:** update generated types and methods ([87570c2](https://github.com/cloudflare/cloudflare-python/commit/87570c243da6e0c2633e44c823c8093818972702))
* **brand_protection:** update generated types and methods ([deb9bfc](https://github.com/cloudflare/cloudflare-python/commit/deb9bfc72663bbd0317006b6c1c779c778c50bb7))
* **browser_rendering:** update generated types and methods ([03c87c3](https://github.com/cloudflare/cloudflare-python/commit/03c87c3ec6e46da5315da231c53fa4f1893ced06))
* **cache:** update generated types and methods ([0aebb39](https://github.com/cloudflare/cloudflare-python/commit/0aebb39b96ba8b7c01693047fe76c684fb8e8031))
* **calls:** update generated types and methods ([bdda465](https://github.com/cloudflare/cloudflare-python/commit/bdda465058157f28de77f97be48da1265da19a5f))
* **certificate_authorities:** update generated types and methods ([6c547f2](https://github.com/cloudflare/cloudflare-python/commit/6c547f272d2880317d23e03876ecab05c7731f5e))
* chore: skip failing tests from TypeScript CI run 24427365644 ([9f455bc](https://github.com/cloudflare/cloudflare-python/commit/9f455bcb4b3b928b9aa260238249fb8b74965ba9))
* chore: skip prism PUT test for workers domain ([4c4fb7a](https://github.com/cloudflare/cloudflare-python/commit/4c4fb7a862f291e00fcf3c71b8792f2d96068e0c))
* chore(zero_trust_device_ip_profile): skip go prism tests ([2358e0a](https://github.com/cloudflare/cloudflare-python/commit/2358e0af7d1023765832e67d1bf727b68eee4eb3))
* **cloud_connector:** update generated types and methods ([d8fc035](https://github.com/cloudflare/cloudflare-python/commit/d8fc0352dee6b1a23184c80b081dd5405ef46616))
* **cloudforce_one:** update generated types and methods ([191bf4b](https://github.com/cloudflare/cloudflare-python/commit/191bf4b1caf8d9fcab53699d84733b5ce4edf774))
* **connectivity:** update generated types and methods ([ca1d6d2](https://github.com/cloudflare/cloudflare-python/commit/ca1d6d25fa1e035ee89b3c952f6f28819b9f9ee7))
* **content_scanning:** update generated types and methods ([71987d0](https://github.com/cloudflare/cloudflare-python/commit/71987d04b411eafc12664fbe8ad153fb4d48a841))
* **custom_certificates:** update generated types and methods ([9e10c25](https://github.com/cloudflare/cloudflare-python/commit/9e10c25984210f7022c4f2bd98f16c22ab636bf9))
* **custom_hostnames:** update generated types and methods ([5097baf](https://github.com/cloudflare/cloudflare-python/commit/5097baf9b4260d06ad2b9cd4b641528308005d9f))
* **custom_pages:** update generated types and methods ([10c791e](https://github.com/cloudflare/cloudflare-python/commit/10c791ef8fa4cf6732ee93c43554c9b060d69797))
* **d1:** update generated types and methods ([d7801b2](https://github.com/cloudflare/cloudflare-python/commit/d7801b2c3c038932c7113c4ca84d277c009ea7c3))
* **diagnostics:** update generated types and methods ([dd9dc45](https://github.com/cloudflare/cloudflare-python/commit/dd9dc4511c91977a1dbfd374e4fd688bb1c67d1e))
* **dns_firewall:** update generated types and methods ([be295a7](https://github.com/cloudflare/cloudflare-python/commit/be295a77db39c222e9f79a4c0182bc89bff476b2))
* **dns:** update generated types and methods ([a11dee2](https://github.com/cloudflare/cloudflare-python/commit/a11dee2acf35796fff74f0602d25c37093f6f27a))
* **durable_objects:** update generated types and methods ([5ed7ab2](https://github.com/cloudflare/cloudflare-python/commit/5ed7ab2ab78c2c44ff60224d90cd8fef3c8c9105))
* **email_routing:** update generated types and methods ([316a3b0](https://github.com/cloudflare/cloudflare-python/commit/316a3b03d669a0d41e84e0f5e0efd193930c77bd))
* **email_security:** update generated types and methods ([9e189e5](https://github.com/cloudflare/cloudflare-python/commit/9e189e5c7cbb05bad1362edba815b1f0e6288c99))
* **email_sending:** update generated types and methods ([cd9cdde](https://github.com/cloudflare/cloudflare-python/commit/cd9cdde85558b9ddfb4c333872b32bb63676b788))
* feat: add billable usage PayGo endpoint to billing resource ([8270297](https://github.com/cloudflare/cloudflare-python/commit/8270297ac9ed0af06b09b8c84aa8d4d6a450b430))
* feat: add dns_records/usage endpoints (DNS-12466) ([00c000e](https://github.com/cloudflare/cloudflare-python/commit/00c000ed5337fb3b1f6569b628b07c12d8dd488b))
* feat: BRAPI-1051 add browser rendering devtools methods ([9ad597b](https://github.com/cloudflare/cloudflare-python/commit/9ad597b91f7c1f4b2877064cb01d3a09853ae3a8))
* feat: DISCO-101 add google_tag_gateway resource ([f79025e](https://github.com/cloudflare/cloudflare-python/commit/f79025ea53c69c9eef458ce68f4ccee0b55b6d6d))
* feat: GIN-1439: Add gateway PAC files ([89ad3ec](https://github.com/cloudflare/cloudflare-python/commit/89ad3ecda80085641644c675ebd4581d5688edf8))
* feat(api_gateway): WAM-1196: add stainless SDK bindings for labels endpoints ([860f0f1](https://github.com/cloudflare/cloudflare-python/commit/860f0f159cac4d087761b4b20528600fd426f073))
* feat(brand_protection): add v2 endpoints ([c525e9c](https://github.com/cloudflare/cloudflare-python/commit/c525e9c04e2901e4457a61a54a4f9eaca141f935))
* feat(custom_origin_trust_store): enable custom_origin_trust_store ([2309442](https://github.com/cloudflare/cloudflare-python/commit/23094425d29e7fffdd5bf82d326aa7ec7e929f6f))
* feat(dex): add DEX rules ([1e9c242](https://github.com/cloudflare/cloudflare-python/commit/1e9c2423aed148c30b92b5a3d25b3d62252f4137))
* feat(email_security): Add phishguard reports endpoint ([e7c939e](https://github.com/cloudflare/cloudflare-python/commit/e7c939ecfa41ca7c825b3d4ff592c62619d26c31))
* feat(email_sending): EMAIL-1451: add send/send_raw endpoints and move email resources to Workers & Pages nav ([fb77d7b](https://github.com/cloudflare/cloudflare-python/commit/fb77d7b6b49838d3b3046ab617cb76cee45633b8))
* feat(ip_profile): onboard new terraform resource cloudflare_zero_trust_device_ip_profile ([fe2b21d](https://github.com/cloudflare/cloudflare-python/commit/fe2b21d02c0cd4ecbf5216714907cfb95f374083))
* feat(radar): Add Botnet and PQ Endpoints to developer docs ([ec3681f](https://github.com/cloudflare/cloudflare-python/commit/ec3681f12a7c0335a60b0778190c80b72f76422b))
* feat(stainless): add WARP Connector connections and failover endpoints ([7a5d5f8](https://github.com/cloudflare/cloudflare-python/commit/7a5d5f808ed9d6856ac24cbe9c73c774a74b6190))
* feat(stainless): AUTH-7071 Complete Access Users endpoint ([52a4415](https://github.com/cloudflare/cloudflare-python/commit/52a4415eb345c4316b353404bfe9bf228573a197))
* feat(stainless): TUN-10249 Add WARP Subnet endpoints ([3accc56](https://github.com/cloudflare/cloudflare-python/commit/3accc56c43e04292b700ea573d036872a8e9cb7b))
* feat(tags): GRM-385 add resource_tagging routes ([e6917d2](https://github.com/cloudflare/cloudflare-python/commit/e6917d2724f84bfac4693c6625d11ee0f5361f03))
* feat(terraform): add custom_page_asset resource for custom assets ([719a778](https://github.com/cloudflare/cloudflare-python/commit/719a77818a7f4d011ea6bb7d6c1bbac55a20c661))
* feat(vulnerability_scanner): add Stainless config for Vulnerability Scanner API ([1b779d6](https://github.com/cloudflare/cloudflare-python/commit/1b779d607af47049ff708be0f27b3a0b17f94815))
* feat(workers): WO-989 Adds Workers&gt;Observability>Destinations resources ([c1fdeae](https://github.com/cloudflare/cloudflare-python/commit/c1fdeae1ec8cb33145101286fcd97576e36f532d))
* feat(zero_trust_device_subnet): onboard new terraform resource cloudflare_zero_trust_device_subnet ([bcafc86](https://github.com/cloudflare/cloudflare-python/commit/bcafc86a702e490d04adbf58fd34cd6b3396d897))
* feat(zones): onboard zone environments endpoints for SDK generation ([2431f72](https://github.com/cloudflare/cloudflare-python/commit/2431f723be3cb06c78c5b5a7e2de21615f636c53))
* **firewall:** update generated types and methods ([937aa80](https://github.com/cloudflare/cloudflare-python/commit/937aa80e5455b098bf1ff0b62e50eaae3a91fcd4))
* fix: add 'rdp' as an initialism ([6242c20](https://github.com/cloudflare/cloudflare-python/commit/6242c20ec596748717cddaadd9999738cb924b8f))
* fix: broken reference for the queues 'consumer' model ([3f5cf39](https://github.com/cloudflare/cloudflare-python/commit/3f5cf39405b6b38fc594ce348d93a6e7da92c276))
* **google_tag_gateway:** update generated types and methods ([86fe312](https://github.com/cloudflare/cloudflare-python/commit/86fe312c538a58e669c1af8b20d47326361a92c4))
* **healthchecks:** update generated types and methods ([33a9be1](https://github.com/cloudflare/cloudflare-python/commit/33a9be1fd32249114c60b603a3ca32fb720b2ff6))
* **hostnames:** update generated types and methods ([7acc871](https://github.com/cloudflare/cloudflare-python/commit/7acc8716348e41ac4c83a259d6d540f2a54a106d))
* **hyperdrive:** update generated types and methods ([63d8085](https://github.com/cloudflare/cloudflare-python/commit/63d80856752c064b856091a4ce13db883232ca2f))
* **iam:** update generated types and methods ([28f60ab](https://github.com/cloudflare/cloudflare-python/commit/28f60ab9b84a27d969d4f7d807d3eeccae90a458))
* **images:** update generated types and methods ([95e3af2](https://github.com/cloudflare/cloudflare-python/commit/95e3af24e70682f14c499d3bc6c49cde593b47b0))
* **intel:** update generated types and methods ([687bf99](https://github.com/cloudflare/cloudflare-python/commit/687bf99cac26f8e5214d43cedb74186298928bf7))
* **kv:** update generated types and methods ([fccefbd](https://github.com/cloudflare/cloudflare-python/commit/fccefbdf122df102ef5ad1a4b07bcbedcd3c30d3))
* **leaked_credential_checks:** update generated types and methods ([ffdcb83](https://github.com/cloudflare/cloudflare-python/commit/ffdcb83287c1c4bd2ba0752e2a475649007a7e29))
* **load_balancers:** update generated types and methods ([a77c864](https://github.com/cloudflare/cloudflare-python/commit/a77c864ae578d8ef4420bbee6d7d74341d8887f5))
* **logpush:** update generated types and methods ([b006349](https://github.com/cloudflare/cloudflare-python/commit/b006349927b3d9f59dd96947808f83d62231b09f))
* **logs:** update generated types and methods ([d670d48](https://github.com/cloudflare/cloudflare-python/commit/d670d486a653463a728993bf0b5db4200b0893a8))
* **magic_cloud_networking:** update generated types and methods ([43cfdad](https://github.com/cloudflare/cloudflare-python/commit/43cfdad893f017a7751806f9742143d2e3fc460a))
* **magic_network_monitoring:** update generated types and methods ([868860b](https://github.com/cloudflare/cloudflare-python/commit/868860b1f805fc34d37546632f7b2e8d3200f6bb))
* **magic_transit:** update generated types and methods ([9ed1208](https://github.com/cloudflare/cloudflare-python/commit/9ed1208cfb40ce41c9bb674f14e1352c5069f23e))
* **mtls_certificates:** update generated types and methods ([24018ec](https://github.com/cloudflare/cloudflare-python/commit/24018ecf105522f6f89f54aa386bf9f385359d8e))
* **network_interconnects:** update generated types and methods ([41f7ad4](https://github.com/cloudflare/cloudflare-python/commit/41f7ad4adf210adcecc1d399ec428edbd1bee3b6))
* **organizations:** update generated types and methods ([b378c7b](https://github.com/cloudflare/cloudflare-python/commit/b378c7b4237088128e67acdba08b222d5a2aebe3))
* **origin_tls_client_auth:** update generated types and methods ([642de28](https://github.com/cloudflare/cloudflare-python/commit/642de28dc90e3210b9283087dbd1ba33e877f5dd))
* **page_shield:** update generated types and methods ([b2238d5](https://github.com/cloudflare/cloudflare-python/commit/b2238d59b9a8d0b5f9f6def092edf3ffd966fa04))
* **pages:** update generated types and methods ([b18193e](https://github.com/cloudflare/cloudflare-python/commit/b18193efba8ecd7a146218255c653978839558b3))
* **pipelines:** update generated types and methods ([e3eb9a6](https://github.com/cloudflare/cloudflare-python/commit/e3eb9a63da1491b9befc3f100cd7919705b39303))
* **queues:** update generated types and methods ([a247d9b](https://github.com/cloudflare/cloudflare-python/commit/a247d9b92186cba6d22e988d180fb6d2ba0d8d31))
* **r2_data_catalog:** update generated types and methods ([7b8e076](https://github.com/cloudflare/cloudflare-python/commit/7b8e076d07092a6db186e82428c858585a3a3983))
* **r2:** update generated types and methods ([56957ac](https://github.com/cloudflare/cloudflare-python/commit/56957ac938144745180e90543b0ea11b7edeaa0c))
* **radar:** Add Botnet Threat Feed endpoint ([ec3681f](https://github.com/cloudflare/cloudflare-python/commit/ec3681f12a7c0335a60b0778190c80b72f76422b))
* **radar:** update generated types and methods ([9f00441](https://github.com/cloudflare/cloudflare-python/commit/9f0044191dfc0ee76f5583f229e6ff27395ae0ef))
* **realtime_kit:** update generated types and methods ([4cfa1ce](https://github.com/cloudflare/cloudflare-python/commit/4cfa1cead752afbbba7861d17c6359595f75ccd2))
* **registrar:** update generated types and methods ([ad8ffc4](https://github.com/cloudflare/cloudflare-python/commit/ad8ffc441dc901734b749218b7cad5d3f0ee6970))
* **request_tracers:** update generated types and methods ([31e2a3e](https://github.com/cloudflare/cloudflare-python/commit/31e2a3e8d9aec07f4b09865a266852ccb8b669d9))
* **resource_sharing:** update generated types and methods ([457890b](https://github.com/cloudflare/cloudflare-python/commit/457890bc7a094a15aefc2ca95deb5ba14a5f7ba0))
* **resource_tagging:** update generated types and methods ([48e2e90](https://github.com/cloudflare/cloudflare-python/commit/48e2e9045a7e7838e0ad5f3dbed0832e2d20dbb5))
* **rules:** update generated types and methods ([235e7dc](https://github.com/cloudflare/cloudflare-python/commit/235e7dc0dc4524c96126aa240ed0c66f694827dd))
* **rum:** update generated types and methods ([b96c59e](https://github.com/cloudflare/cloudflare-python/commit/b96c59e50d4c0a83f94eac2619e4cbe4f6284c54))
* **schema_validation:** update generated types and methods ([8782ae0](https://github.com/cloudflare/cloudflare-python/commit/8782ae00d4ea2207da677e3edec98fe716a27d5c))
* **secrets_store:** update generated types and methods ([cb21d25](https://github.com/cloudflare/cloudflare-python/commit/cb21d254e78a74d3093cbf0311fccbd82daab2c2))
* **snippets:** update generated types and methods ([3ce6375](https://github.com/cloudflare/cloudflare-python/commit/3ce6375a4684cb495f8418d94c7bf536b35aaa32))
* **spectrum:** update generated types and methods ([7b5c34d](https://github.com/cloudflare/cloudflare-python/commit/7b5c34db2ed28f89366507a7b8e67fdaf3b82988))
* **speed:** update generated types and methods ([139a796](https://github.com/cloudflare/cloudflare-python/commit/139a79651f79c0f40198cb7231af366b75cecb57))
* **ssl:** update generated types and methods ([0728e37](https://github.com/cloudflare/cloudflare-python/commit/0728e372087f7ce5c0ed41573da37c78ecf7cec4))
* **stream:** update generated types and methods ([fc9fb2f](https://github.com/cloudflare/cloudflare-python/commit/fc9fb2f895c5de968f67c62bb599a6792be9fa8f))
* test: skip prism tests for endpoints with non-JSON content types ([631d664](https://github.com/cloudflare/cloudflare-python/commit/631d664d36c72148726a7261839ad0f6d24b7ac4))
* **token_validation:** update generated types and methods ([b15e58c](https://github.com/cloudflare/cloudflare-python/commit/b15e58cb25423185960f944e449460fb8436bd91))
* **turnstile:** update generated types and methods ([03fe8d7](https://github.com/cloudflare/cloudflare-python/commit/03fe8d79c012b80428ad3f03b4c4bd3a8740851d))
* **url_scanner:** update generated types and methods ([a5fd174](https://github.com/cloudflare/cloudflare-python/commit/a5fd174668de611e9b659f3181de298a67544966))
* **user:** update generated types and methods ([0f28133](https://github.com/cloudflare/cloudflare-python/commit/0f28133cd922e112ba3108d9bd01068cfa9db380))
* **vectorize:** update generated types and methods ([0bc5c7f](https://github.com/cloudflare/cloudflare-python/commit/0bc5c7fb7e5b107603445c7998a0cdaf7613fdf8))
* **vulnerability_scanner:** update generated types and methods ([0f7ca7d](https://github.com/cloudflare/cloudflare-python/commit/0f7ca7dc83e158daaabcde8ba7a3b67e566276b7))
* **waiting_rooms:** update generated types and methods ([f6b3214](https://github.com/cloudflare/cloudflare-python/commit/f6b3214449b2a1582e3912858d5a89c649155e4a))
* **web3:** update generated types and methods ([3f68dfa](https://github.com/cloudflare/cloudflare-python/commit/3f68dfa0ce70a5f77cdacebd6ece7fa3819a491e))
* **workers_for_platforms:** update generated types and methods ([ffafd5d](https://github.com/cloudflare/cloudflare-python/commit/ffafd5d23de76e278ae03bcb238ac9a72cafd270))
* **workers,registrar,custom_pages:** restore codegen updates previously excluded for test failures ([9227352](https://github.com/cloudflare/cloudflare-python/commit/92273529c938a0478e67e06cd87db60f74511a5a))
* **workers:** update generated types and methods ([441d30b](https://github.com/cloudflare/cloudflare-python/commit/441d30b91259a744e4b1d10e9a5fd6acdf1e2a73))
* **workflows:** update generated types and methods ([354ea78](https://github.com/cloudflare/cloudflare-python/commit/354ea7816d64622e2a11993e5112b1b17a5bd76a))
* **zaraz:** update generated types and methods ([a5950ae](https://github.com/cloudflare/cloudflare-python/commit/a5950ae06aa088b0df607da9972d761b100ae667))
* **zero_trust:** update generated types and methods ([7776375](https://github.com/cloudflare/cloudflare-python/commit/77763753c3a9832d9326235628ec3a73b48439dc))
* **zones:** update generated types and methods ([105f469](https://github.com/cloudflare/cloudflare-python/commit/105f469c7737ca449edfd061310f33899133cff9))


### Bug Fixes

* **custom_pages:** skip assets tests missing required zone_id argument ([e943a09](https://github.com/cloudflare/cloudflare-python/commit/e943a09894e2d6194aebde836ab1b9b483db3a8b))
* **dlp:** add missing model_rebuild/update_forward_refs for SharedEntryCustomEntry classes ([25ec10c](https://github.com/cloudflare/cloudflare-python/commit/25ec10c814d138f8dea08a79f9984b70abb58477))
* move type: ignore[call-arg] to _get_api_list call site in ai/to_markdown.py ([9f00441](https://github.com/cloudflare/cloudflare-python/commit/9f0044191dfc0ee76f5583f229e6ff27395ae0ef))
* move type: ignore[call-arg] to _get_api_list call site in to_markdown.py ([5a22559](https://github.com/cloudflare/cloudflare-python/commit/5a225597b00b5401da05629e8bb83a14745efa98))
* remove duplicate notification_url field in webhook response types ([fc9fb2f](https://github.com/cloudflare/cloudflare-python/commit/fc9fb2f895c5de968f67c62bb599a6792be9fa8f))
* **tests:** skip telemetry query and registrar edit tests failing against Prism ([31d87f3](https://github.com/cloudflare/cloudflare-python/commit/31d87f361f8248e43ff00729337ca90cda392131))
* **workers:** make RunQueryParametersNeedleValue a BaseModel with arbitrary_types_allowed ([6b7efbc](https://github.com/cloudflare/cloudflare-python/commit/6b7efbc51e6189ba18225c57637015f050060683))


### Chores

* **api:** update composite API spec ([c02d710](https://github.com/cloudflare/cloudflare-python/commit/c02d710e259ef33205b761c419f2b2b172157ad6))
* **api:** update composite API spec ([3e1d5c7](https://github.com/cloudflare/cloudflare-python/commit/3e1d5c778a5de33dc1ad2fd26aa78b732416c31c))
* **api:** update composite API spec ([9a30563](https://github.com/cloudflare/cloudflare-python/commit/9a305635bae85d74c1c6af97c759650bde736643))
* **api:** update composite API spec ([3d71f02](https://github.com/cloudflare/cloudflare-python/commit/3d71f02b020dc813bd1cce4d6c77388de351460d))
* **api:** update composite API spec ([4e8e589](https://github.com/cloudflare/cloudflare-python/commit/4e8e589a9969c6892baa2ff557773e1e912ca9e0))
* **api:** update composite API spec ([754ad7f](https://github.com/cloudflare/cloudflare-python/commit/754ad7f8184bf795d51919c487ef74a6e47e8dc5))
* **api:** update composite API spec ([d42da57](https://github.com/cloudflare/cloudflare-python/commit/d42da57b965971e800097ac308fbf682e2b7c3f5))
* **api:** update composite API spec ([95522e9](https://github.com/cloudflare/cloudflare-python/commit/95522e93b274c89217f02a261d115515d659f2c7))
* **api:** update composite API spec ([2ce3689](https://github.com/cloudflare/cloudflare-python/commit/2ce3689126c5e7bcfa6f3a11dc133f00f5387b4c))
* **api:** update composite API spec ([28d543f](https://github.com/cloudflare/cloudflare-python/commit/28d543f2f52bff8ac78808c756ccd3c541b82b90))
* **api:** update composite API spec ([8b72e87](https://github.com/cloudflare/cloudflare-python/commit/8b72e87eb8f0b09ffe197743a87e46b611ea9ec2))
* **api:** update composite API spec ([fdf5570](https://github.com/cloudflare/cloudflare-python/commit/fdf5570c0b9c3df1b513898ad59eb4c55a5ad30b))
* **api:** update composite API spec ([d1f482b](https://github.com/cloudflare/cloudflare-python/commit/d1f482be93944c05a78226686e832b24f9950c36))
* **api:** update composite API spec ([d75f3a2](https://github.com/cloudflare/cloudflare-python/commit/d75f3a2760630e7befd52bda2a92a2b74f5f2616))
* **api:** update composite API spec ([adeda00](https://github.com/cloudflare/cloudflare-python/commit/adeda00e8482cdf9e9d13e7bd4c34f4c7528d4e2))
* **api:** update composite API spec ([203088b](https://github.com/cloudflare/cloudflare-python/commit/203088b6a445eb8a013e3643b14e10ca4238232c))
* **api:** update composite API spec ([0086545](https://github.com/cloudflare/cloudflare-python/commit/008654589347eaa623eb8e3b313622022f030950))
* **api:** update composite API spec ([f4a0a19](https://github.com/cloudflare/cloudflare-python/commit/f4a0a19a41293845fe38358d6031a3731daaffb4))
* **api:** update composite API spec ([0369387](https://github.com/cloudflare/cloudflare-python/commit/0369387bbe584eb365eabbfe3392a093c86cbd66))
* **api:** update composite API spec ([5b6114b](https://github.com/cloudflare/cloudflare-python/commit/5b6114bc37980df58854f00724f170a33a5074e9))
* **api:** update composite API spec ([8f69d18](https://github.com/cloudflare/cloudflare-python/commit/8f69d182def57d624b846e04cff575c537d62eea))
* **api:** update composite API spec ([9796acc](https://github.com/cloudflare/cloudflare-python/commit/9796acc0c6df8b7c0ed81c856f13261f2ea1f791))
* **api:** update composite API spec ([25a89d1](https://github.com/cloudflare/cloudflare-python/commit/25a89d1811402419ae70fe78871ab8bb888b5e0f))
* **api:** update composite API spec ([e234d53](https://github.com/cloudflare/cloudflare-python/commit/e234d5343ad81d6905129e4c6ec3f07b0aeb8f82))
* **api:** update composite API spec ([c7719a0](https://github.com/cloudflare/cloudflare-python/commit/c7719a06dd0e9884723d7c98fa66055cb2eb62a4))
* **api:** update composite API spec ([45b3efc](https://github.com/cloudflare/cloudflare-python/commit/45b3efc4af265c81f4aea49d1e6ae03572980329))
* **api:** update composite API spec ([5afb2e7](https://github.com/cloudflare/cloudflare-python/commit/5afb2e763a97b79333ee365da0db5b903118071e))
* **api:** update composite API spec ([8150ef4](https://github.com/cloudflare/cloudflare-python/commit/8150ef4ad1fd337d854c5b5483dedcfbd2d069cc))
* **api:** update composite API spec ([9352ebc](https://github.com/cloudflare/cloudflare-python/commit/9352ebc561cb9661587c031751b8f42b85eab71c))
* **api:** update composite API spec ([0fe8dc4](https://github.com/cloudflare/cloudflare-python/commit/0fe8dc490fdde03280fe32dd5b75d9aeb9188db9))
* **api:** update composite API spec ([af117cb](https://github.com/cloudflare/cloudflare-python/commit/af117cb74283fab864e31f85a2ef8395af7d1adf))
* **api:** update composite API spec ([3904470](https://github.com/cloudflare/cloudflare-python/commit/3904470ef747c948691a83fdc476932a2ba0c5b8))
* **api:** update composite API spec ([f8c67c4](https://github.com/cloudflare/cloudflare-python/commit/f8c67c4c29c8dd7e7d94dabfbd612183ae78c01d))
* **api:** update composite API spec ([60894d8](https://github.com/cloudflare/cloudflare-python/commit/60894d8701f76c3a8e70abb629c4cd34bc444ac0))
* **api:** update composite API spec ([47ddd9a](https://github.com/cloudflare/cloudflare-python/commit/47ddd9a333531f7544753bfba970cd0012b31c01))
* **api:** update composite API spec ([3d240b0](https://github.com/cloudflare/cloudflare-python/commit/3d240b01604f05ca3c92bd363b020f27bd945528))
* **api:** update composite API spec ([44e1823](https://github.com/cloudflare/cloudflare-python/commit/44e1823f8feb0fb034769031f9d206e0421eb561))
* **api:** update composite API spec ([e5d5273](https://github.com/cloudflare/cloudflare-python/commit/e5d527368b23cf55ec1196d93b462f26cdc4b39c))
* **api:** update composite API spec ([49429f6](https://github.com/cloudflare/cloudflare-python/commit/49429f6e9bf3fe66115a8ae43b91a312a492dd45))
* **api:** update composite API spec ([fa3d248](https://github.com/cloudflare/cloudflare-python/commit/fa3d248e63b0b7c3e040cdcb8c1f274249e84c23))
* **api:** update composite API spec ([6afb257](https://github.com/cloudflare/cloudflare-python/commit/6afb257bcc35e6a38893979698f7a54c74b7cacb))
* **api:** update composite API spec ([0a18e81](https://github.com/cloudflare/cloudflare-python/commit/0a18e8185a721fa0149cc173a6fa2b02293e04a2))
* **api:** update composite API spec ([7f41ef1](https://github.com/cloudflare/cloudflare-python/commit/7f41ef1bbcf1bcd706e4f5a98cbaf284d67320d8))
* **api:** update composite API spec ([236f6c4](https://github.com/cloudflare/cloudflare-python/commit/236f6c4fe37bd13689b3df2a0dbebd8fc49b502c))
* **api:** update composite API spec ([f6cef98](https://github.com/cloudflare/cloudflare-python/commit/f6cef98c40e46c03fa300c918d20ee2ca700e6d8))
* **api:** update composite API spec ([5170136](https://github.com/cloudflare/cloudflare-python/commit/5170136a7b47a4e630c36427724d209a93bf5296))
* **api:** update composite API spec ([f5688fd](https://github.com/cloudflare/cloudflare-python/commit/f5688fd294dd002327e47155c598012d02fb55bd))
* **api:** update composite API spec ([a129f4c](https://github.com/cloudflare/cloudflare-python/commit/a129f4c84ae6d67d76651a1162dcc05733f80ce0))
* **api:** update composite API spec ([f2397ba](https://github.com/cloudflare/cloudflare-python/commit/f2397ba200da7f5174656239e2a1732847a09a5a))
* **api:** update composite API spec ([b9a8b40](https://github.com/cloudflare/cloudflare-python/commit/b9a8b405a35e989ef2e19f38c946858aa204c697))
* **api:** update composite API spec ([69b040b](https://github.com/cloudflare/cloudflare-python/commit/69b040bbc5547c2c748d986a349c1874ad4250bb))
* **api:** update composite API spec ([93a4c51](https://github.com/cloudflare/cloudflare-python/commit/93a4c51a8d0db3fdd2147e331d334fc4c6a5a9cb))
* **api:** update composite API spec ([09212fa](https://github.com/cloudflare/cloudflare-python/commit/09212fa7f6ad13b721082c29dce73dfe69ab98a6))
* **api:** update composite API spec ([9bbb013](https://github.com/cloudflare/cloudflare-python/commit/9bbb013c8d03c2899b68edb0d1d7a84a872efa01))
* **api:** update composite API spec ([b3c3741](https://github.com/cloudflare/cloudflare-python/commit/b3c37419ac2cb280c19a96733c955f2d2470af5d))
* **api:** update composite API spec ([41b73af](https://github.com/cloudflare/cloudflare-python/commit/41b73affcfc1d3542980b18917a9e6e621b7a77c))
* **api:** update composite API spec ([3b3b332](https://github.com/cloudflare/cloudflare-python/commit/3b3b3320068337d79fd87f276af4d2cce93065a5))
* **api:** update composite API spec ([1057e25](https://github.com/cloudflare/cloudflare-python/commit/1057e2589a57703baab6c4e71a3c43f41f127f0d))
* **api:** update composite API spec ([707a709](https://github.com/cloudflare/cloudflare-python/commit/707a70972d4f6cf9d9b122b691b148c0b2d9debf))
* **api:** update composite API spec ([c4576f7](https://github.com/cloudflare/cloudflare-python/commit/c4576f7b7e0a4f4f21daf76c983823374f7067b1))
* **api:** update composite API spec ([5075977](https://github.com/cloudflare/cloudflare-python/commit/5075977e2a9681c52f83e1fbf607a83e10baa49d))
* **api:** update composite API spec ([36b3662](https://github.com/cloudflare/cloudflare-python/commit/36b36626220b56978dadc67aef49cbf73ef4f1c2))
* **api:** update composite API spec ([1b205b5](https://github.com/cloudflare/cloudflare-python/commit/1b205b570a1904c93b6f1a6b3c754ea706e7c5c2))
* **api:** update composite API spec ([e05c02f](https://github.com/cloudflare/cloudflare-python/commit/e05c02fac47f9be9300477f002a61077fac988c0))
* **api:** update composite API spec ([d7fb232](https://github.com/cloudflare/cloudflare-python/commit/d7fb2328ee5e18376f162d5e36a41d2df4069f87))
* **api:** update composite API spec ([ce6abd1](https://github.com/cloudflare/cloudflare-python/commit/ce6abd173eadbad5ec8f07a946eea35ba9585da7))
* **api:** update composite API spec ([9dac694](https://github.com/cloudflare/cloudflare-python/commit/9dac69401712d457ac0b5bd01c215a033e84e529))
* **api:** update composite API spec ([9c384f3](https://github.com/cloudflare/cloudflare-python/commit/9c384f3e631356c5e279eda869fec3295251a53c))
* **api:** update composite API spec ([22abcb9](https://github.com/cloudflare/cloudflare-python/commit/22abcb99b9a961325ead049e3da68e4e9db502f2))
* **api:** update composite API spec ([df8b0db](https://github.com/cloudflare/cloudflare-python/commit/df8b0dbdf37cdab598a5054be9e106caae87d398))
* **api:** update composite API spec ([1c6ee63](https://github.com/cloudflare/cloudflare-python/commit/1c6ee6329d8c2e772f7e1d9199a9f386cfcd7590))
* **api:** update composite API spec ([160c7be](https://github.com/cloudflare/cloudflare-python/commit/160c7be3b3123ce5e18d4a6526c013ea960e277d))
* **api:** update composite API spec ([d0805c4](https://github.com/cloudflare/cloudflare-python/commit/d0805c4e4aafcd05da0ca2e91393a49544be2cfc))
* **api:** update composite API spec ([31cc167](https://github.com/cloudflare/cloudflare-python/commit/31cc1676eeeef320495c7527252e92e0a8d4f972))
* **api:** update composite API spec ([6d6d553](https://github.com/cloudflare/cloudflare-python/commit/6d6d5539bbcd680f4b7088ae907652f13654b293))
* **api:** update composite API spec ([7871f72](https://github.com/cloudflare/cloudflare-python/commit/7871f72d038e64e238a37208ed3b2b426502ae40))
* **api:** update composite API spec ([81877fb](https://github.com/cloudflare/cloudflare-python/commit/81877fbdfb72658e98d681562970c83a9726b965))
* **api:** update composite API spec ([dd86a6d](https://github.com/cloudflare/cloudflare-python/commit/dd86a6d78421df0c111d6890c28cd44e1b6ac9bc))
* **api:** update composite API spec ([4d0d80e](https://github.com/cloudflare/cloudflare-python/commit/4d0d80ec8abc912f36a3c903070d9b6bb3190b24))
* **api:** update composite API spec ([77984d0](https://github.com/cloudflare/cloudflare-python/commit/77984d017d5233928992070f2bb2053aba7bdc99))
* **api:** update composite API spec ([6135f31](https://github.com/cloudflare/cloudflare-python/commit/6135f31e65e5d7e4e3d0f2aad4061ffd9a1991b7))
* **api:** update composite API spec ([f05b011](https://github.com/cloudflare/cloudflare-python/commit/f05b0113c65d29cd633a391f4dc0e8cd3f77d7c4))
* **api:** update composite API spec ([d69da32](https://github.com/cloudflare/cloudflare-python/commit/d69da3279597672cfe526d542ebcf1fed45db06d))
* **api:** update composite API spec ([0f390d2](https://github.com/cloudflare/cloudflare-python/commit/0f390d2655e10178e65f5eb59ccf363d18144378))
* **api:** update composite API spec ([174f4ad](https://github.com/cloudflare/cloudflare-python/commit/174f4add3df8acfc85df10ad0d2cf1962c6de2e9))
* **api:** update composite API spec ([90d7acd](https://github.com/cloudflare/cloudflare-python/commit/90d7acdb5dc0cb0e27e1dde183b46cc579233f37))
* **api:** update composite API spec ([17bbdbb](https://github.com/cloudflare/cloudflare-python/commit/17bbdbb67606d49f7bfbc4979ec76ecb6b2e90ed))
* **api:** update composite API spec ([7b7407c](https://github.com/cloudflare/cloudflare-python/commit/7b7407ca94a413c23a0e68882c00d430174b8740))
* **api:** update composite API spec ([b0eb476](https://github.com/cloudflare/cloudflare-python/commit/b0eb476c790c319f7e2949d5f232bb726b3cd5bd))
* **api:** update composite API spec ([79a09b5](https://github.com/cloudflare/cloudflare-python/commit/79a09b5304a8733b5eff39931f5f3b26d92d7cc9))
* **api:** update composite API spec ([a0a0048](https://github.com/cloudflare/cloudflare-python/commit/a0a00481356d678ec42a357483e3da472a16d86d))
* **api:** update composite API spec ([2b950cf](https://github.com/cloudflare/cloudflare-python/commit/2b950cfd2456c31b7c85174f23605cb9e8a470c0))
* **api:** update composite API spec ([6e6f2f5](https://github.com/cloudflare/cloudflare-python/commit/6e6f2f55b1da2f39b4578fa86840f8687f5d4581))
* **api:** update composite API spec ([146459d](https://github.com/cloudflare/cloudflare-python/commit/146459da763b77bcd858d6550ed77e8477bc6e24))
* **api:** update composite API spec ([17a33ff](https://github.com/cloudflare/cloudflare-python/commit/17a33ff8bba4c8adceb155db74bc6a606a3a43cc))
* **api:** update composite API spec ([09e3fb1](https://github.com/cloudflare/cloudflare-python/commit/09e3fb14dfba4fdf088feaa2d567e63065c5960e))
* **api:** update composite API spec ([ad6565c](https://github.com/cloudflare/cloudflare-python/commit/ad6565c1373fc9c7fe70358fe1df4bbd4ef3f831))
* **api:** update composite API spec ([dd1052d](https://github.com/cloudflare/cloudflare-python/commit/dd1052dec57ca99a90848910908b05680428b9a8))
* **api:** update composite API spec ([20bfdf8](https://github.com/cloudflare/cloudflare-python/commit/20bfdf876f557f7b581728db112789cc583d7aa6))
* **api:** update composite API spec ([bb37db8](https://github.com/cloudflare/cloudflare-python/commit/bb37db8de6c2e0b289b0a7eb60fcabf178f43a50))
* **api:** update composite API spec ([e531924](https://github.com/cloudflare/cloudflare-python/commit/e531924080c7d5d184a0734932f08ee59b5d085f))
* **api:** update composite API spec ([4727ace](https://github.com/cloudflare/cloudflare-python/commit/4727acec0eb9ce14c6a1d8ded3d69a00a3bf22c9))
* exclude workers, registrar, custom_pages (pre-existing test failures) ([9e30fdc](https://github.com/cloudflare/cloudflare-python/commit/9e30fdccbd623a461cbc3d57e5f49dcd7650acd7))
* remove example for route that no longer exists ([492dc26](https://github.com/cloudflare/cloudflare-python/commit/492dc264f6f411876abe46a6da6e0203429dc9f2))
* sync shared codegen files from staging-next ([bb7b7b8](https://github.com/cloudflare/cloudflare-python/commit/bb7b7b8f23aa987bd24acb07dfd5ea36f34b9f64))

## 5.0.0-beta.1 (2026-02-13)

Full Changelog: [v4.3.1...v5.0.0-beta.1](https://github.com/cloudflare/cloudflare-python/compare/v4.3.1...v5.0.0-beta.1)

### Features

* chore: IAC-312 update Pages models to ref renamed components ([1f77935](https://github.com/cloudflare/cloudflare-python/commit/1f7793527f61ab9d02cea60b1cb4acce4316c6dd))
* chore: skip ai.tomarkdown prism tests ([42c44fb](https://github.com/cloudflare/cloudflare-python/commit/42c44fbe37f6f7aa6294c42e4fd8276682cf5f17))
* chore: skip unsupported auth tests ([322d3f1](https://github.com/cloudflare/cloudflare-python/commit/322d3f12f4ccbbb0c7bac84ac9857b7170593fa5))
* chore: use 'next' branch for go_sdk_version ([e311a42](https://github.com/cloudflare/cloudflare-python/commit/e311a428faedb698d15c2b898c9b0c65077f1158))
* chore(abuse_report): unsupported auth scheme ([8b51de3](https://github.com/cloudflare/cloudflare-python/commit/8b51de36d9e5ce5d82bfbae12d0c46f9182c0544))
* chore(abuse): rename path parameter ([dd0b6fb](https://github.com/cloudflare/cloudflare-python/commit/dd0b6fbd8042a4cde1625d945369b28d6e69bbb0))
* docs: Deprecate API Shield Schema Validation resources ([40082c2](https://github.com/cloudflare/cloudflare-python/commit/40082c20665a01b760c0ad0057af417c6e942c01))
* docs: WC-4152 Expose subdomain delete for workers ([fd04baa](https://github.com/cloudflare/cloudflare-python/commit/fd04baa03e03fe1601a0d3db991ddad1f4267f7d))
* docs(zero_trust_gateway_policy): add /rules/tenants endpoint to Gateway API docs ([3c18fd3](https://github.com/cloudflare/cloudflare-python/commit/3c18fd307d5cf804eb9d68c8474d5ecc5f481a3e))
* feat: add connectivity directory service APIs to openapi.stainless.yml ([fc06837](https://github.com/cloudflare/cloudflare-python/commit/fc06837d768b4291bbaa1d9a5e0d3303d0a82ba1))
* feat: Add token validation to stainless config ([a1ddf7e](https://github.com/cloudflare/cloudflare-python/commit/a1ddf7ef6249fb36530a787bfa5987d1ce488e7f))
* feat: DLP-3878 Switch DLP Predefined Profile endpoints ([43e4f93](https://github.com/cloudflare/cloudflare-python/commit/43e4f93b715142791c7fe39dd248e8592d978f34))
* feat(abuse_reports): add abuse mitigations in Client API ([ce4789c](https://github.com/cloudflare/cloudflare-python/commit/ce4789cabe80d5833e3393fcd93c92d191c8d5f5))
* feat(abuse_reports): Expose new abuse report endpoints. GET and LIST. ([b0fc29f](https://github.com/cloudflare/cloudflare-python/commit/b0fc29f708cd4c2fb4237dbe74959ff2b22dcac2))
* feat(api): add AI Gateway Dynamic Routing endpoints ([db75dd8](https://github.com/cloudflare/cloudflare-python/commit/db75dd838142adbec3d22d28a111574dfd476a2b))
* feat(api): add mcp portals endpoints ([70e068e](https://github.com/cloudflare/cloudflare-python/commit/70e068e9497013d0c8d8e7689ae87b3beafeeb46))
* feat(api): RAG-395: add AI Search endpoints ([43a4557](https://github.com/cloudflare/cloudflare-python/commit/43a45575096e189de0cf3009fdd3caaf36fdd20f))
* feat(api): RAG-586: enable terraform for AI Search instances and tokens ([f5c0d88](https://github.com/cloudflare/cloudflare-python/commit/f5c0d886a357bd3b5f8d565d0af62183edd5b0e2))
* feat(d1): Add time travel `get_bookmark` and `restore` endpoints ([f2464a6](https://github.com/cloudflare/cloudflare-python/commit/f2464a663b082db061da32a6a50126095099e0bb))
* feat(fraud): public docs for fraud API ([fd98170](https://github.com/cloudflare/cloudflare-python/commit/fd981700eda867a7bc37e087be5e68bb299963a3))
* feat(iam): Add SSO Connectors resource to SDKs ([77960c9](https://github.com/cloudflare/cloudflare-python/commit/77960c9620d293937886791fb8c72b43abc1e19e))
* feat(leaked_credentials_check): Add GET endpoint for leaked_credentials_check/detections ([2f1981a](https://github.com/cloudflare/cloudflare-python/commit/2f1981ab773104a1156e6d80b333274f955eb020))
* feat(mcp_portals): enable sdks generation ([6965762](https://github.com/cloudflare/cloudflare-python/commit/69657624f4f9f83a41de3f4e927a047d798ca89e))
* feat(pipelines): Configure SDKs/Terraform to use the new Pipelines, Streams, Sinks routes ([008556f](https://github.com/cloudflare/cloudflare-python/commit/008556f6aa27c2292c24c5ff368f37cce91e2e5b))
* feat(r2_data_catalog): Configure SDKs/Terraform to use R2 Data Catalog routes ([385fea6](https://github.com/cloudflare/cloudflare-python/commit/385fea63a0a62eefe791920a946d0704c7c790db))
* feat(radar): add BGP RPKI ASPA endpoints and fix SDK casings ([4146d0d](https://github.com/cloudflare/cloudflare-python/commit/4146d0dab88e791211bfd06c83129ebf8fc1835c))
* feat(radar): add new group by dimension endpoints; deprecate to_markdown endpoint ([845fba2](https://github.com/cloudflare/cloudflare-python/commit/845fba278d6d58c6b4b8de8fa54d02efdc4dddee))
* feat(silences): add a new alert silencing api ([1c555af](https://github.com/cloudflare/cloudflare-python/commit/1c555aff6759e40aeaf684ded92e51a2e4400345))
* feat(tomarkdown): add new markdown supported endpoint ([6a4f824](https://github.com/cloudflare/cloudflare-python/commit/6a4f824f942f35cc8467cdaf950cfb2af4017949))
* fix: Correctly reflect schema validation model &lt;-&gt; openapi mapping ([01fb118](https://github.com/cloudflare/cloudflare-python/commit/01fb1181dd1aedb409872013251a77912f00476b))
* fix: move wvpc ([c357dad](https://github.com/cloudflare/cloudflare-python/commit/c357dadc80540a78f7505bc8f8dbcd2f1da69070))
* fix: tabbing on realtime-kit api resources ([a4762dd](https://github.com/cloudflare/cloudflare-python/commit/a4762dd21ecf123322f80c7cba7f2caa5021efe2))
* fix: unsupported auth scheme ([292a780](https://github.com/cloudflare/cloudflare-python/commit/292a7807015f76384abe88b86034bc5d1796a51b))
* fix(ai_controls): incorrect use of standalone_api ([ebcb1d6](https://github.com/cloudflare/cloudflare-python/commit/ebcb1d6d9124a355b06ce80efb8869635bae5e3f))
* fix(kv): use cursor_limit_pagination for KV list keys endpoint ([fc39041](https://github.com/cloudflare/cloudflare-python/commit/fc39041cfc7c93f3f063b2a016347e043d30a60c))
* fix(total_tls): use upsert pattern for singleton zone setting ([f4f5156](https://github.com/cloudflare/cloudflare-python/commit/f4f51568c7bb95b99e92b5e867f98e4e96d4d538))
* refactor(terraform): restructure origin_tls_client_auth to peer subresources ([00a2dec](https://github.com/cloudflare/cloudflare-python/commit/00a2decaebf66b8303de8d2c1e92c2f899d1d50e))


### Bug Fixes

* addressing issues in error handling for example script upload ([e3ea504](https://github.com/cloudflare/cloudflare-python/commit/e3ea504c648e1655b51d746fa7030df154d52c87))
* lint ([b2cfe5e](https://github.com/cloudflare/cloudflare-python/commit/b2cfe5e773ebc2280795ad7e3ea3b5bac03891a2))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([5b81cac](https://github.com/cloudflare/cloudflare-python/commit/5b81cac7357d7699cd64425dc8ed983c3f5d6e21))


### Chores

* add missing docstrings ([f109470](https://github.com/cloudflare/cloudflare-python/commit/f1094708108fdc4fd20be9558da5a63791267746))
* **api:** update composite API spec ([8f3ac3d](https://github.com/cloudflare/cloudflare-python/commit/8f3ac3d78abd667f0f513026ada715145db53d97))
* **api:** update composite API spec ([f59a327](https://github.com/cloudflare/cloudflare-python/commit/f59a32729d5a0e3cc910bfbbce825365408d4f43))
* **api:** update composite API spec ([44ae23e](https://github.com/cloudflare/cloudflare-python/commit/44ae23e668d8e78733e0c790d3cdfa5d0b828456))
* **api:** update composite API spec ([2938b45](https://github.com/cloudflare/cloudflare-python/commit/2938b459e52c5fc3d3f90fbfbf7a25e86f2f8b4c))
* **api:** update composite API spec ([63a5a9b](https://github.com/cloudflare/cloudflare-python/commit/63a5a9b8927addd36909719ef2c37f43592fc717))
* **api:** update composite API spec ([3964451](https://github.com/cloudflare/cloudflare-python/commit/39644511ae930fe0654ed6c71367b2b2c0792690))
* **api:** update composite API spec ([7c35696](https://github.com/cloudflare/cloudflare-python/commit/7c35696aacd53eda55f7afed449614dc9051607f))
* **api:** update composite API spec ([ee266ad](https://github.com/cloudflare/cloudflare-python/commit/ee266ad2d14f1c00cc746e84bbe405cf2f71ffb9))
* **api:** update composite API spec ([1cfeef4](https://github.com/cloudflare/cloudflare-python/commit/1cfeef43b5baea7c9e82341236049332e0cab369))
* **api:** update composite API spec ([e4f787b](https://github.com/cloudflare/cloudflare-python/commit/e4f787b60357b0d9c91450378d6d8320effc8a68))
* **api:** update composite API spec ([3b3e2d5](https://github.com/cloudflare/cloudflare-python/commit/3b3e2d5fe6f0f1b2f5be2e2ff2f25e2d59832a1a))
* **api:** update composite API spec ([05e0e8a](https://github.com/cloudflare/cloudflare-python/commit/05e0e8a25f0c69e3f6475b70dd685886e4ff748a))
* **api:** update composite API spec ([716ad5a](https://github.com/cloudflare/cloudflare-python/commit/716ad5a10b16be431dd4e7f086e2609f3ddf3287))
* **api:** update composite API spec ([fdf3c53](https://github.com/cloudflare/cloudflare-python/commit/fdf3c53ebd686a638c148b594c40dbbc66878df6))
* **api:** update composite API spec ([c5f5b46](https://github.com/cloudflare/cloudflare-python/commit/c5f5b4689841964444568309925a75f7d44a7106))
* **api:** update composite API spec ([9468e7b](https://github.com/cloudflare/cloudflare-python/commit/9468e7b0127a3f42f699f9e8fa497883b5cbf667))
* **api:** update composite API spec ([249fdaa](https://github.com/cloudflare/cloudflare-python/commit/249fdaabf3eccd032b4585a2d529319b624e7009))
* **api:** update composite API spec ([19ae710](https://github.com/cloudflare/cloudflare-python/commit/19ae710f5a5be1fa2319377d6e311df8ac935b98))
* **api:** update composite API spec ([9c3c799](https://github.com/cloudflare/cloudflare-python/commit/9c3c799f1ef7ebec5027205d2e975f1bb01331f4))
* **api:** update composite API spec ([8462991](https://github.com/cloudflare/cloudflare-python/commit/84629915cdd6ed83dc4d4450701723e2cb227f15))
* **api:** update composite API spec ([a1a9301](https://github.com/cloudflare/cloudflare-python/commit/a1a93016fb248072b68f97d2c6b5c2dc1a36f870))
* **api:** update composite API spec ([7f435a6](https://github.com/cloudflare/cloudflare-python/commit/7f435a66ad6092c023bb9fa573ca7017b0732536))
* **api:** update composite API spec ([76513bf](https://github.com/cloudflare/cloudflare-python/commit/76513bfd2cd1a14c2afb3a65f650e1a0edf2749e))
* **api:** update composite API spec ([4540857](https://github.com/cloudflare/cloudflare-python/commit/4540857c66063e39e4629642d2b2917f40c73b20))
* **api:** update composite API spec ([640eb58](https://github.com/cloudflare/cloudflare-python/commit/640eb586205bfd8bf88d515ede14028dc2f9fff9))
* **api:** update composite API spec ([606e4de](https://github.com/cloudflare/cloudflare-python/commit/606e4de5f24a19a7e10fe8824319aa98fe439202))
* **api:** update composite API spec ([be9579e](https://github.com/cloudflare/cloudflare-python/commit/be9579e6ec8271281f8497e67ec1f7ab76109b3c))
* **api:** update composite API spec ([ef37bfc](https://github.com/cloudflare/cloudflare-python/commit/ef37bfc0eb3a5dd8f0bdb91d4e6bdf00f9a6b071))
* **api:** update composite API spec ([f4cc575](https://github.com/cloudflare/cloudflare-python/commit/f4cc575aa429651cf7141fb47f542f1d8cab9a72))
* **api:** update composite API spec ([0f87157](https://github.com/cloudflare/cloudflare-python/commit/0f8715705d70c0fe7f02f52ae605ce650486e6c5))
* **api:** update composite API spec ([ac247ff](https://github.com/cloudflare/cloudflare-python/commit/ac247fffebbcbfff58ef6862247f2b72ff74c6f8))
* **api:** update composite API spec ([3186483](https://github.com/cloudflare/cloudflare-python/commit/318648332d360503d6e0e1738d4ca87202535a96))
* **api:** update composite API spec ([7464286](https://github.com/cloudflare/cloudflare-python/commit/7464286b3544db010af78b14ebec2e02609ddc75))
* **api:** update composite API spec ([064478c](https://github.com/cloudflare/cloudflare-python/commit/064478cd35708cb0eb78b35abc5f4636bd514037))
* **api:** update composite API spec ([a59d1b6](https://github.com/cloudflare/cloudflare-python/commit/a59d1b68755b777fc8a17018cb062d1a33db723a))
* **api:** update composite API spec ([f5ca4cc](https://github.com/cloudflare/cloudflare-python/commit/f5ca4ccc70428b1e7614420defbde2a463091456))
* **api:** update composite API spec ([622f384](https://github.com/cloudflare/cloudflare-python/commit/622f38474dcf9bd9e433189ac0e168c66dbebd7d))
* **api:** update composite API spec ([64bc54f](https://github.com/cloudflare/cloudflare-python/commit/64bc54ff61983ffa129109dd013cf5bedd25d29d))
* **api:** update composite API spec ([cb197df](https://github.com/cloudflare/cloudflare-python/commit/cb197dfe45ce225e6d441680e11260cb4c39d24f))
* **api:** update composite API spec ([cd4f924](https://github.com/cloudflare/cloudflare-python/commit/cd4f924e73268c20f1af894dfd4707c8b18c955f))
* **api:** update composite API spec ([4e9deac](https://github.com/cloudflare/cloudflare-python/commit/4e9deac8efe75518e113cc4d681929c5a1ae1d7d))
* **api:** update composite API spec ([fee9ce0](https://github.com/cloudflare/cloudflare-python/commit/fee9ce09141ea3c314dfb6d746472e316e3b515d))
* **api:** update composite API spec ([315c8eb](https://github.com/cloudflare/cloudflare-python/commit/315c8eb85a3f17299cd81a16ac092e4c85a012a5))
* **api:** update composite API spec ([bb4311f](https://github.com/cloudflare/cloudflare-python/commit/bb4311fb705edab29746297b91f3478cd179afc8))
* **api:** update composite API spec ([7e1d8b7](https://github.com/cloudflare/cloudflare-python/commit/7e1d8b72aff2b087f5e3a395a445573b74f0a2f7))
* **api:** update composite API spec ([2cc2a3f](https://github.com/cloudflare/cloudflare-python/commit/2cc2a3fad9f2f1e9eeee0683a9cff9d330fd6357))
* **api:** update composite API spec ([2cb9ef9](https://github.com/cloudflare/cloudflare-python/commit/2cb9ef9a29a81faff8fa34ee4e4edbe40f50d507))
* **api:** update composite API spec ([7199aa3](https://github.com/cloudflare/cloudflare-python/commit/7199aa33f07a631aa066df6da6aa25a86bf3aca8))
* **api:** update composite API spec ([46ce19f](https://github.com/cloudflare/cloudflare-python/commit/46ce19f5f170aa5b74c6071569666dd59186e3e9))
* **api:** update composite API spec ([4900594](https://github.com/cloudflare/cloudflare-python/commit/49005943c184ab9f713e664434f05270ca97d619))
* **api:** update composite API spec ([a009bd0](https://github.com/cloudflare/cloudflare-python/commit/a009bd0251a96e2eafee9411bbc669b82dfba342))
* **api:** update composite API spec ([b07f0d6](https://github.com/cloudflare/cloudflare-python/commit/b07f0d6468e1cc1d8b5009b252b21a4d9bb0543d))
* **api:** update composite API spec ([353e11e](https://github.com/cloudflare/cloudflare-python/commit/353e11eba442b1d75b1d42549abb26db9fe9f2c7))
* **api:** update composite API spec ([b7c4b43](https://github.com/cloudflare/cloudflare-python/commit/b7c4b43635c91a1be5852d9542ca29362e80491b))
* **api:** update composite API spec ([b8d1c66](https://github.com/cloudflare/cloudflare-python/commit/b8d1c661b9b34b6db72d65ef82db61494013b3ba))
* **api:** update composite API spec ([93e3971](https://github.com/cloudflare/cloudflare-python/commit/93e39713d9e7d19cb67ec65a6fa9b5c9643d75ed))
* **api:** update composite API spec ([3d5d0e0](https://github.com/cloudflare/cloudflare-python/commit/3d5d0e0407dec974128bcbf09d8c3b789b2dbcf6))
* **api:** update composite API spec ([35670b1](https://github.com/cloudflare/cloudflare-python/commit/35670b1611cee8629a86f7e2795fac262dd3394f))
* **api:** update composite API spec ([5fdf07b](https://github.com/cloudflare/cloudflare-python/commit/5fdf07be01036fb1c08e19f31c05ff995d75e01c))
* **api:** update composite API spec ([2319591](https://github.com/cloudflare/cloudflare-python/commit/231959124ce85fd5cb6a2f639042459189f3626b))
* **api:** update composite API spec ([3b70a95](https://github.com/cloudflare/cloudflare-python/commit/3b70a9544c85c451ba277875e1f6cb6188d866f3))
* **api:** update composite API spec ([ea49058](https://github.com/cloudflare/cloudflare-python/commit/ea49058cc07ca8549b0b0e437af0bf80a92fc65a))
* **api:** update composite API spec ([6734e9b](https://github.com/cloudflare/cloudflare-python/commit/6734e9ba95be37e8abf917e8e034a4fe8403017f))
* **api:** update composite API spec ([5f5caef](https://github.com/cloudflare/cloudflare-python/commit/5f5caef1eed2c6a2c5cd80b77c2c7e01e19e57fc))
* **api:** update composite API spec ([5d19869](https://github.com/cloudflare/cloudflare-python/commit/5d1986964f7344c79285a47c9bd4ae6928805ed5))
* **api:** update composite API spec ([541c9fb](https://github.com/cloudflare/cloudflare-python/commit/541c9fb7974741641bcef74ba99f7b54f142e0b1))
* **api:** update composite API spec ([ba5b5fc](https://github.com/cloudflare/cloudflare-python/commit/ba5b5fcd1936b0cadb189ba4c2c674dc6ec956e3))
* **api:** update composite API spec ([7baa51c](https://github.com/cloudflare/cloudflare-python/commit/7baa51ccf00f66c8871156e674214504984dc066))
* **api:** update composite API spec ([53d59f4](https://github.com/cloudflare/cloudflare-python/commit/53d59f439ba34edaf2628d89c2a1d7363693a38d))
* **api:** update composite API spec ([25d603f](https://github.com/cloudflare/cloudflare-python/commit/25d603f8cb36473107bb739c1217a10becd82302))
* **api:** update composite API spec ([9fd6645](https://github.com/cloudflare/cloudflare-python/commit/9fd66450b998a9b0bea72a8f3ac9fdcb26edd88a))
* **api:** update composite API spec ([19d1d96](https://github.com/cloudflare/cloudflare-python/commit/19d1d96bae88d6af838574218fc09b541a94da81))
* **api:** update composite API spec ([f9160a4](https://github.com/cloudflare/cloudflare-python/commit/f9160a47dec2c31bc7f591bc73bc9dff420d10f4))
* **docs:** use environment variables for authentication in code snippets ([0d829a6](https://github.com/cloudflare/cloudflare-python/commit/0d829a65a46827fe7a69d0efc60af031791887f8))
* fix inconsequential lint errors ([bf1eac9](https://github.com/cloudflare/cloudflare-python/commit/bf1eac94295240daa425636c03dbbb8ce46c4d52))
* fix more inconsequential lint errors ([f280942](https://github.com/cloudflare/cloudflare-python/commit/f280942f4c95010c8387d5bff9c05de57ee293a6))
* **internal:** codegen related update ([0bd5559](https://github.com/cloudflare/cloudflare-python/commit/0bd5559954615d6ef7b18b265af44c27b25988d3))
* **internal:** codegen related update ([6e5b66f](https://github.com/cloudflare/cloudflare-python/commit/6e5b66f26b600dc345b0579264945fc3311f5269))
* **internal:** codegen related update ([9fcecd5](https://github.com/cloudflare/cloudflare-python/commit/9fcecd5e59f6b2527c5bd3da7415929f12db34fb))
* update lockfile ([bd43151](https://github.com/cloudflare/cloudflare-python/commit/bd431513e51b82bff2949adde8d5c1fbfd3cda81))


### Documentation

* add v5 migration guide ([9cf7252](https://github.com/cloudflare/cloudflare-python/commit/9cf725244aca719d2b130be1288341ab37085e84))

## 4.3.1 (2025-06-16)

Full Changelog: [v4.3.0...v4.3.1](https://github.com/cloudflare/cloudflare-python/compare/v4.3.0...v4.3.1)

### Bug Fixes

* **api:** Update zone subscription paths ([8917497](https://github.com/cloudflare/cloudflare-python/commit/8917497520e4a1fcc97681685175ab4107e3041c))


### Chores

* **internal:** update conftest.py ([c8ae1c4](https://github.com/cloudflare/cloudflare-python/commit/c8ae1c4a73cc8d5804dfcfb059b102eb2443ca86))

## 4.3.0 (2025-06-16)

Full Changelog: [v4.2.0...v4.3.0](https://github.com/cloudflare/cloudflare-python/compare/v4.2.0...v4.3.0)

### Features

* **api:** Add IAM User Groups and AutoRAG ([1cc4487](https://github.com/cloudflare/cloudflare-python/commit/1cc44875013c4f6e1b7629469972ddd130a4c244))
* **api:** Add new bulk deletion endpoint for ZT infra targets ([a5f7dc7](https://github.com/cloudflare/cloudflare-python/commit/a5f7dc7757ea94f17f8bed472fb7671d369ae6e1))
* **api:** api update ([eed581b](https://github.com/cloudflare/cloudflare-python/commit/eed581b90816807ee25b70fbe028f2dd9360b50b))
* **api:** api update ([98fee4a](https://github.com/cloudflare/cloudflare-python/commit/98fee4a2925e1894d3c87836ce63f22b0772f2d6))
* **api:** api update ([5b9ca58](https://github.com/cloudflare/cloudflare-python/commit/5b9ca588f552a6853f607f5162fcf025e577cc07))
* **api:** api update ([5824050](https://github.com/cloudflare/cloudflare-python/commit/5824050255ae3685193082ac8eda5e705b1246b3))
* **api:** api update ([666946a](https://github.com/cloudflare/cloudflare-python/commit/666946a5de14a0f79fec282673b994156f4b7ad4))
* **api:** api update ([bde7bba](https://github.com/cloudflare/cloudflare-python/commit/bde7bba347aa677babad2c52ff37183a0ccb47a1))
* **api:** api update ([638a408](https://github.com/cloudflare/cloudflare-python/commit/638a408467ca214e6210c0760fed7f886ef33f1d))
* **api:** api update ([e8a25d6](https://github.com/cloudflare/cloudflare-python/commit/e8a25d6857ddc301eccf70a4ff8728d2d8295d06))
* **api:** api update ([c6a8e46](https://github.com/cloudflare/cloudflare-python/commit/c6a8e46d6ab1b59728e97ed2e14ae7ed97d943bf))
* **api:** api update ([dcfb003](https://github.com/cloudflare/cloudflare-python/commit/dcfb0036e671ef9c492619003589a6bff1ed993a))
* **api:** api update ([c81d4ce](https://github.com/cloudflare/cloudflare-python/commit/c81d4cefa72e8e53e51f7b1e61f4ed4d101642bb))
* **api:** api update ([ad5aa87](https://github.com/cloudflare/cloudflare-python/commit/ad5aa879fdb1532745d8581d09ccdd3023486173))
* **api:** api update ([f0bc6f2](https://github.com/cloudflare/cloudflare-python/commit/f0bc6f2c1cc3cc716e61fe9af0600ce263f198b2))
* **api:** api update ([ff06097](https://github.com/cloudflare/cloudflare-python/commit/ff06097767b46ce05ce5b3fd6ce262c28338f08a))
* **api:** api update ([3cd208b](https://github.com/cloudflare/cloudflare-python/commit/3cd208b548b9c17b512998367c6c899007bd47f7))
* **api:** api update ([694e7bd](https://github.com/cloudflare/cloudflare-python/commit/694e7bdd1981b22ee7b0ddde79b0f2116585969a))
* **api:** api update ([63e9021](https://github.com/cloudflare/cloudflare-python/commit/63e9021ee79001b4c44d45cd0d56bd5270dc7409))
* **api:** api update ([784cbd8](https://github.com/cloudflare/cloudflare-python/commit/784cbd8a41b2899ea033f263795429821be9c367))
* **api:** api update ([c73f7da](https://github.com/cloudflare/cloudflare-python/commit/c73f7da0b97f7e3010dcd3bdc7df62f86f025b1c))
* **api:** api update ([1239774](https://github.com/cloudflare/cloudflare-python/commit/1239774eaeb2c3f7cc6fd283183ac5d16f196f22))
* **api:** api update ([70c6acb](https://github.com/cloudflare/cloudflare-python/commit/70c6acb46d69e637339c946cd22d8cacc52a26cb))
* **api:** api update ([f430026](https://github.com/cloudflare/cloudflare-python/commit/f430026e5b88c6291a5947847d353b01b57ef118))
* **api:** api update ([69d5705](https://github.com/cloudflare/cloudflare-python/commit/69d570549353c3103a925843e9e48918e39e270c))
* **api:** api update ([953ea46](https://github.com/cloudflare/cloudflare-python/commit/953ea469bc86a43620d460e94ca1fb2c7ced5d3f))
* **api:** api update ([ef0e953](https://github.com/cloudflare/cloudflare-python/commit/ef0e95365dae02d85d8fc62c1d68d43450c883e2))
* **api:** api update ([677bc09](https://github.com/cloudflare/cloudflare-python/commit/677bc09c92b3d955a4703d09a8efc60cd6291c09))
* **api:** api update ([1c06a6b](https://github.com/cloudflare/cloudflare-python/commit/1c06a6b21e1813f9721a842bbf66940fd14210d4))
* **api:** api update ([ad75922](https://github.com/cloudflare/cloudflare-python/commit/ad75922803ada5f04c2495989a5cb8d9c371abac))
* **api:** api update ([6fa8c01](https://github.com/cloudflare/cloudflare-python/commit/6fa8c01474d353c1f83436e54224e481b1106396))
* **api:** api update ([e0fa8ba](https://github.com/cloudflare/cloudflare-python/commit/e0fa8ba5d60f7960fb626a52c20fd3a5b05ca2cc))
* **api:** api update ([7ec9f75](https://github.com/cloudflare/cloudflare-python/commit/7ec9f75255ac5406c76af5d477c870f97e6522d8))
* **api:** fix account ID types ([41069fe](https://github.com/cloudflare/cloudflare-python/commit/41069fe111a574d243f63137e8e8670ca2a1b093))
* **client:** add follow_redirects request option ([88ec221](https://github.com/cloudflare/cloudflare-python/commit/88ec22171086bd1b87514daec0df62a0dcd01012))
* **infrastructure_targets:** swap DELETE handler to new endpoint ([eb08f59](https://github.com/cloudflare/cloudflare-python/commit/eb08f599d6788bbba580129605a31256bb1ba1df))


### Bug Fixes

* add back kv.namespaces bulk methods ([5d271a4](https://github.com/cloudflare/cloudflare-python/commit/5d271a4267343bc82c45dc60635cd28ca30ebf98))
* add missing properties ([5777e78](https://github.com/cloudflare/cloudflare-python/commit/5777e787d63491587c4eaf512e738cf49f5e70e5))
* **AI:** Add explicit variant names for union types ([332065c](https://github.com/cloudflare/cloudflare-python/commit/332065cd40e8809b82dc5d3c2d998d1f752546e3))
* **api:** 'name' and 'type' are required on dns_record ([d4795c5](https://github.com/cloudflare/cloudflare-python/commit/d4795c5d22c7b8ea28c3e9c1b6dcef59ac7285c2))
* **client:** correctly parse binary response | stream ([fceaf95](https://github.com/cloudflare/cloudflare-python/commit/fceaf952e4f834bec6dffe0c4d6a9a40952096a0))
* **config:** Diagnostic errors ([cb5769e](https://github.com/cloudflare/cloudflare-python/commit/cb5769e1395544547519f05995636b6e6001c414))
* **DLP:** Add explicit variant names ([490c4a7](https://github.com/cloudflare/cloudflare-python/commit/490c4a7cf1367d011e590ce7132132a96ad539ab))
* **docs/api:** remove references to nonexistent types ([e78bbed](https://github.com/cloudflare/cloudflare-python/commit/e78bbede6d92c10cd8de5df976a14d0a9de9ed07))
* **workers:** correctly use multipart while uploading scripts ([#2661](https://github.com/cloudflare/cloudflare-python/issues/2661)) ([756dc87](https://github.com/cloudflare/cloudflare-python/commit/756dc87dde3a42c8d4c860ff2239c920c22014ec))


### Chores

* **api:** Fix edge IPs variant names ([fa43851](https://github.com/cloudflare/cloudflare-python/commit/fa43851595ab2ce4556e292ab1009dc57a6d90cb))
* **api:** mark some methods as deprecated ([cc53052](https://github.com/cloudflare/cloudflare-python/commit/cc53052ce07fd4ae796ba897f143bbc76c4a5fc5))
* **docs:** remove reference to rye shell ([8781542](https://github.com/cloudflare/cloudflare-python/commit/87815427341c4418c2458d31df8c290671fbacf6))
* **docs:** remove unnecessary param examples ([07f3fd3](https://github.com/cloudflare/cloudflare-python/commit/07f3fd366edd14d22327fa351140df6561acc777))
* **internal:** codegen related update ([09930a5](https://github.com/cloudflare/cloudflare-python/commit/09930a5ad4c577f26c2832697b95988969d8fba8))
* **internal:** codegen related update ([5fdf1d6](https://github.com/cloudflare/cloudflare-python/commit/5fdf1d676b8ae8d13c20fa0044432326737fbd0d))
* **tests:** add tests for httpx client instantiation & proxies ([0291352](https://github.com/cloudflare/cloudflare-python/commit/0291352a035c150268b15424dedb9127d1833d71))
* **tests:** run tests in parallel ([cc4533e](https://github.com/cloudflare/cloudflare-python/commit/cc4533e3550032e8eecea3140411d7ff05ff9420))

## 4.2.0 (2025-05-21)

Full Changelog: [v4.1.0...v4.2.0](https://github.com/cloudflare/cloudflare-python/compare/v4.1.0...v4.2.0)

### Features

* **access_settings:** add CRUD support ([5c405ce](https://github.com/cloudflare/cloudflare-python/commit/5c405cef8664b45d6d85b3676db276e5712469b9))
* **api:** api update ([136a09b](https://github.com/cloudflare/cloudflare-python/commit/136a09be1f37d68344d02613e5c7ff1f50652edc))
* **api:** api update ([607deba](https://github.com/cloudflare/cloudflare-python/commit/607deba07aa95ad3085e1ecac99fc2421c0898e8))
* **api:** api update ([3a38efd](https://github.com/cloudflare/cloudflare-python/commit/3a38efda7b6d24ccb30a4809978f8c49db379aee))
* **api:** api update ([19c0409](https://github.com/cloudflare/cloudflare-python/commit/19c0409fbe8a77a61e69bbd7964169681b59bb07))
* **api:** api update ([3632e3d](https://github.com/cloudflare/cloudflare-python/commit/3632e3d656c1eda0c90987092087b64a9c18aba6))
* **api:** api update ([4ed10d9](https://github.com/cloudflare/cloudflare-python/commit/4ed10d942594c33d4359616f782a4198934b190f))
* **api:** api update ([542b143](https://github.com/cloudflare/cloudflare-python/commit/542b143d19eea09701796ca862dcefb790542f2e))
* **api:** api update ([26e2711](https://github.com/cloudflare/cloudflare-python/commit/26e271148bea672aae2424afa34d1bbe05d5586b))
* **api:** api update ([91316ee](https://github.com/cloudflare/cloudflare-python/commit/91316eea8a9d0a4780c65ad1680de3f357113d62))
* **api:** api update ([bc7133d](https://github.com/cloudflare/cloudflare-python/commit/bc7133dd7f5fe6845d885e7e6727bfe6682ea441))
* **api:** api update ([bb4bd21](https://github.com/cloudflare/cloudflare-python/commit/bb4bd218a1ae33d9dc4aea68975570a9c4255db0))
* **api:** api update ([2914707](https://github.com/cloudflare/cloudflare-python/commit/29147073fa048ad2758fb72f6190ef8b7cb0b7e7))
* **api:** api update ([03e79c1](https://github.com/cloudflare/cloudflare-python/commit/03e79c10da77b35afe7915ccb9eb560339841cae))
* **api:** api update ([edfddf3](https://github.com/cloudflare/cloudflare-python/commit/edfddf31cf1cbc233e90341c3786bbcd873a72ea))
* **api:** api update ([be32215](https://github.com/cloudflare/cloudflare-python/commit/be32215fc9f229ae6f61ab072bb4ebb3de4109f7))
* **api:** api update ([5901900](https://github.com/cloudflare/cloudflare-python/commit/59019001da4fe85b326000e37df0e5cb61375945))
* **api:** api update ([ba166b3](https://github.com/cloudflare/cloudflare-python/commit/ba166b369840ade49924dff938115976e3867a5c))
* **api:** api update ([d487232](https://github.com/cloudflare/cloudflare-python/commit/d487232e264c310345b3ea85822e550af252c0a4))
* **api:** api update ([17cb705](https://github.com/cloudflare/cloudflare-python/commit/17cb705744d081357d5f9c418ec3dfb45df60110))
* **api:** api update ([5ad6267](https://github.com/cloudflare/cloudflare-python/commit/5ad6267fc27d8b5bdba1b5dc570528517ab58b9f))
* **api:** api update ([f5d07b9](https://github.com/cloudflare/cloudflare-python/commit/f5d07b9dc10febfd488f5955b750820681b6ca33))
* **api:** api update ([ef764d4](https://github.com/cloudflare/cloudflare-python/commit/ef764d481e5d0f305e887218feb8ccbcdfe2d220))
* **api:** api update ([f381a98](https://github.com/cloudflare/cloudflare-python/commit/f381a9801f7adedb2738da815b891db8dcd3d26a))
* **api:** api update ([a45728a](https://github.com/cloudflare/cloudflare-python/commit/a45728adfa9f6048f93f97fe99c63fae8e2847d3))
* **api:** api update ([4f2fe11](https://github.com/cloudflare/cloudflare-python/commit/4f2fe11cd2be909af128e9d1d8278a96ff4a9456))
* **api:** api update ([7e458e7](https://github.com/cloudflare/cloudflare-python/commit/7e458e7669fb07b0987b7253ef7e010a52164e90))
* **api:** api update ([07074f1](https://github.com/cloudflare/cloudflare-python/commit/07074f15880e4ad944381ee7556740d34cb4de4d))
* **api:** api update ([04834e7](https://github.com/cloudflare/cloudflare-python/commit/04834e7b5f2c48f81df53ae502d57de5846b2fd0))
* **api:** api update ([ecc0b17](https://github.com/cloudflare/cloudflare-python/commit/ecc0b17e46459f45715591ab8a9c42fa53f58ae5))
* **api:** api update ([6750cf3](https://github.com/cloudflare/cloudflare-python/commit/6750cf364f95deae9cbfcf7755a5f470d11d82fb))
* **api:** api update ([0b00d97](https://github.com/cloudflare/cloudflare-python/commit/0b00d971c8df169d5c3985a70bd05f345339adea))
* **api:** api update ([0e950d6](https://github.com/cloudflare/cloudflare-python/commit/0e950d65a750fb3741d8728c980e804d658c0306))
* **api:** api update ([23d7f1c](https://github.com/cloudflare/cloudflare-python/commit/23d7f1ca8fda9c31fb1a5ce80ca815d01752e3d7))
* **api:** api update ([0c6f4a1](https://github.com/cloudflare/cloudflare-python/commit/0c6f4a1c252af1b1da345bea53d0d85939950b23))
* **api:** api update ([20295df](https://github.com/cloudflare/cloudflare-python/commit/20295df8880c0b22da4ba89d845fcb3d99490021))
* **api:** api update ([ba2b47a](https://github.com/cloudflare/cloudflare-python/commit/ba2b47ac123e37d4043fe2d74a510ad3202bac7f))
* **api:** api update ([676ac08](https://github.com/cloudflare/cloudflare-python/commit/676ac089f6b52fc9d26785684e88b74ae74dceb9))
* **api:** api update ([9ca549e](https://github.com/cloudflare/cloudflare-python/commit/9ca549e242e8e5f537b951c4c24189491928e9f4))
* **api:** api update ([71efbfa](https://github.com/cloudflare/cloudflare-python/commit/71efbfaf56891305d123d4078f48101fb0c608fe))
* **api:** api update ([af68ef6](https://github.com/cloudflare/cloudflare-python/commit/af68ef6ac477d9305391318ea5e033f6e111c00e))
* **api:** api update ([e749879](https://github.com/cloudflare/cloudflare-python/commit/e749879ab0abb0e2383c07efb2f0f546682d9ce7))
* **api:** manual updates ([6fa22ed](https://github.com/cloudflare/cloudflare-python/commit/6fa22edc2ef43217056a5b0675753cb2341554aa))
* **api:** manual updates ([e4d4ff5](https://github.com/cloudflare/cloudflare-python/commit/e4d4ff5267aade48da6bddfece3b6d52fb473c26))
* **api:** update path placeholders ([d2d1c24](https://github.com/cloudflare/cloudflare-python/commit/d2d1c246d0c650e565057f1b98c40054aa693f12))
* **device_settings:** swap list to get endpoint ([977d5c7](https://github.com/cloudflare/cloudflare-python/commit/977d5c72013c3c55bc235512ec619f90efa7bfc2))
* **schema_validation:** add mapped endpoints ([7b3a51b](https://github.com/cloudflare/cloudflare-python/commit/7b3a51bc157feccbaee5b22dff61469849bcbf3f))
* **threat_events:** add list support ([4beeff9](https://github.com/cloudflare/cloudflare-python/commit/4beeff9c87058ce7cb972b2f3826d127775d21eb))


### Bug Fixes

* **api:** fix path placeholders ([c8a0db8](https://github.com/cloudflare/cloudflare-python/commit/c8a0db8796322dc391619b9a76c8ce3f551eba2a))
* **client:** fix bug in Python SDK when subresource has the same name as its parent ([c18a098](https://github.com/cloudflare/cloudflare-python/commit/c18a098640fd597a1fc12db31b40b923dc89101a))
* **package:** support direct resource imports ([7e46269](https://github.com/cloudflare/cloudflare-python/commit/7e4626961b5c2a425cdee53a2062dcc1fe14f7cd))
* **urlscanner:** don't unwwrap scan response ([5fe7ea9](https://github.com/cloudflare/cloudflare-python/commit/5fe7ea9b5b31ace57ed670a65c4b276fba5eee18))


### Chores

* **ci:** fix installation instructions ([a9bc47f](https://github.com/cloudflare/cloudflare-python/commit/a9bc47fb44bcaf750eb579c327f6a86bf18c6395))
* **ci:** upload sdks to package manager ([c8af26d](https://github.com/cloudflare/cloudflare-python/commit/c8af26d72d6e0c48acdd9518c42fbfb28809dd45))
* **internal:** avoid errors for isinstance checks on proxies ([7b734a1](https://github.com/cloudflare/cloudflare-python/commit/7b734a186d2ca69066a75956fcc47ccbe02df0b1))
* **internal:** codegen related update ([b1fdd11](https://github.com/cloudflare/cloudflare-python/commit/b1fdd1187e9179cb3fd7c92779140d9b6bdc08fd))

## 4.1.0 (2025-03-18)

Full Changelog: [v4.0.0...v4.1.0](https://github.com/cloudflare/cloudflare-python/compare/v4.0.0...v4.1.0)

### Features

* **ai_gateway:** add urls support ([#2539](https://github.com/cloudflare/cloudflare-python/issues/2539)) ([650366e](https://github.com/cloudflare/cloudflare-python/commit/650366eb7f562d7ff3f9cdcdc713a0dac4eef742))
* **api:** api update ([#2472](https://github.com/cloudflare/cloudflare-python/issues/2472)) ([6b81c50](https://github.com/cloudflare/cloudflare-python/commit/6b81c502a95ebe8973614434039e87fbf7c59bcb))
* **api:** api update ([#2473](https://github.com/cloudflare/cloudflare-python/issues/2473)) ([eb8ac49](https://github.com/cloudflare/cloudflare-python/commit/eb8ac49d7eed6aa5c5a6ff45aaa8b582013976ea))
* **api:** api update ([#2474](https://github.com/cloudflare/cloudflare-python/issues/2474)) ([f7a03e2](https://github.com/cloudflare/cloudflare-python/commit/f7a03e224765a2162b5f74ab8ea36eef76fa7237))
* **api:** api update ([#2476](https://github.com/cloudflare/cloudflare-python/issues/2476)) ([48bdd22](https://github.com/cloudflare/cloudflare-python/commit/48bdd220c6b7ab8ea54853cf6ef7862de9e89e56))
* **api:** api update ([#2477](https://github.com/cloudflare/cloudflare-python/issues/2477)) ([da2ce0d](https://github.com/cloudflare/cloudflare-python/commit/da2ce0dcaf3806da245f6a9b040d8b5d17d992d3))
* **api:** api update ([#2478](https://github.com/cloudflare/cloudflare-python/issues/2478)) ([94e997a](https://github.com/cloudflare/cloudflare-python/commit/94e997ac4f6ccf4eeb97726f67139790b6477a95))
* **api:** api update ([#2479](https://github.com/cloudflare/cloudflare-python/issues/2479)) ([b49f05d](https://github.com/cloudflare/cloudflare-python/commit/b49f05d2186c4166171570236b639f7e77aabd2e))
* **api:** api update ([#2480](https://github.com/cloudflare/cloudflare-python/issues/2480)) ([b27f1bb](https://github.com/cloudflare/cloudflare-python/commit/b27f1bbc27264c0fe8ee683052e0b698deb91a58))
* **api:** api update ([#2489](https://github.com/cloudflare/cloudflare-python/issues/2489)) ([7f6d335](https://github.com/cloudflare/cloudflare-python/commit/7f6d33530f1cec482662ad53611ef62d63bcad25))
* **api:** api update ([#2492](https://github.com/cloudflare/cloudflare-python/issues/2492)) ([12d3ff5](https://github.com/cloudflare/cloudflare-python/commit/12d3ff52795e5da6c30f90ce659f8d4d0bacab18))
* **api:** api update ([#2493](https://github.com/cloudflare/cloudflare-python/issues/2493)) ([9061b65](https://github.com/cloudflare/cloudflare-python/commit/9061b659bcae3340e18e75eb8178e654a39361a0))
* **api:** api update ([#2495](https://github.com/cloudflare/cloudflare-python/issues/2495)) ([28d11c6](https://github.com/cloudflare/cloudflare-python/commit/28d11c6027d2ff4546b4f48f929a1140da015740))
* **api:** api update ([#2496](https://github.com/cloudflare/cloudflare-python/issues/2496)) ([538f71d](https://github.com/cloudflare/cloudflare-python/commit/538f71df81d2181e7724a73b86c181ce3f9b479d))
* **api:** api update ([#2497](https://github.com/cloudflare/cloudflare-python/issues/2497)) ([e826a02](https://github.com/cloudflare/cloudflare-python/commit/e826a024ab9bad3105cde190ab1e8717ebda80bb))
* **api:** api update ([#2500](https://github.com/cloudflare/cloudflare-python/issues/2500)) ([b8f02a0](https://github.com/cloudflare/cloudflare-python/commit/b8f02a087be93011eb24532eea5a4c5c0c61dbd1))
* **api:** api update ([#2501](https://github.com/cloudflare/cloudflare-python/issues/2501)) ([b8b3891](https://github.com/cloudflare/cloudflare-python/commit/b8b3891a42db6f5a1631ceddf5ab581d224e0b40))
* **api:** api update ([#2502](https://github.com/cloudflare/cloudflare-python/issues/2502)) ([345ac45](https://github.com/cloudflare/cloudflare-python/commit/345ac45b5700bc3d80005c61d716792e39fa4c99))
* **api:** api update ([#2503](https://github.com/cloudflare/cloudflare-python/issues/2503)) ([80fdb8f](https://github.com/cloudflare/cloudflare-python/commit/80fdb8f78726e093afbfb6e966df4a5b74ded3c9))
* **api:** api update ([#2516](https://github.com/cloudflare/cloudflare-python/issues/2516)) ([b6adc14](https://github.com/cloudflare/cloudflare-python/commit/b6adc142da1c6f6693c6c41ff3fde485aedd588d))
* **api:** api update ([#2517](https://github.com/cloudflare/cloudflare-python/issues/2517)) ([401b717](https://github.com/cloudflare/cloudflare-python/commit/401b717505df1746f6ffbbf7f111e7c93e6fae4a))
* **api:** api update ([#2518](https://github.com/cloudflare/cloudflare-python/issues/2518)) ([e1a2474](https://github.com/cloudflare/cloudflare-python/commit/e1a2474555a21af53b67e13be76d4c99dfbe4814))
* **api:** api update ([#2520](https://github.com/cloudflare/cloudflare-python/issues/2520)) ([151a44a](https://github.com/cloudflare/cloudflare-python/commit/151a44a584d21d4acbf2459513c585ef937eb984))
* **api:** api update ([#2522](https://github.com/cloudflare/cloudflare-python/issues/2522)) ([fc6d9d6](https://github.com/cloudflare/cloudflare-python/commit/fc6d9d6359390476e531499034ab114baeb1bcfe))
* **api:** api update ([#2523](https://github.com/cloudflare/cloudflare-python/issues/2523)) ([43ebeee](https://github.com/cloudflare/cloudflare-python/commit/43ebeee56dea63a55d23665e70ae2a0391d9e66b))
* **api:** api update ([#2528](https://github.com/cloudflare/cloudflare-python/issues/2528)) ([cc14467](https://github.com/cloudflare/cloudflare-python/commit/cc14467fce380ffe7d1baddb678415b319d48e22))
* **api:** api update ([#2530](https://github.com/cloudflare/cloudflare-python/issues/2530)) ([4def3c7](https://github.com/cloudflare/cloudflare-python/commit/4def3c7bb1f0fa1189fb0d0e644f54e6453f27ad))
* **api:** api update ([#2531](https://github.com/cloudflare/cloudflare-python/issues/2531)) ([4aef71e](https://github.com/cloudflare/cloudflare-python/commit/4aef71e490884d29a3e3d8f5cdd97101a464bc3b))
* **api:** api update ([#2533](https://github.com/cloudflare/cloudflare-python/issues/2533)) ([d231762](https://github.com/cloudflare/cloudflare-python/commit/d23176293003e4788c907ff0417f5470aaa4a31b))
* **api:** api update ([#2534](https://github.com/cloudflare/cloudflare-python/issues/2534)) ([6bae2c2](https://github.com/cloudflare/cloudflare-python/commit/6bae2c2223a2047270110c8d1cd934e69ef306a9))
* **api:** api update ([#2535](https://github.com/cloudflare/cloudflare-python/issues/2535)) ([d3821d2](https://github.com/cloudflare/cloudflare-python/commit/d3821d225922bf8bae3484c498e440d4e90dc194))
* **api:** api update ([#2537](https://github.com/cloudflare/cloudflare-python/issues/2537)) ([7cace87](https://github.com/cloudflare/cloudflare-python/commit/7cace874090689ada3ea6b099e7f304e6b7da6a1))
* **api:** api update ([#2544](https://github.com/cloudflare/cloudflare-python/issues/2544)) ([7ea429d](https://github.com/cloudflare/cloudflare-python/commit/7ea429d47d7741d1062eded3374c25f6f5965868))
* **api:** api update ([#2547](https://github.com/cloudflare/cloudflare-python/issues/2547)) ([7b0ce60](https://github.com/cloudflare/cloudflare-python/commit/7b0ce60f9a2ea2b7b7560cbc7da733247f31d63b))
* **api:** api update ([#2549](https://github.com/cloudflare/cloudflare-python/issues/2549)) ([aca2b76](https://github.com/cloudflare/cloudflare-python/commit/aca2b76e0daa7bef7936aee794b9cbf173ac4e4d))
* **api:** manual updates ([#2491](https://github.com/cloudflare/cloudflare-python/issues/2491)) ([e93ce12](https://github.com/cloudflare/cloudflare-python/commit/e93ce12a62dc48376a2fafba968a2eeff7f83345))
* **api:** manual updates ([#2513](https://github.com/cloudflare/cloudflare-python/issues/2513)) ([71e522b](https://github.com/cloudflare/cloudflare-python/commit/71e522b756012338f5909c2644b18c62b430cc0f))
* **api:** manual updates ([#2526](https://github.com/cloudflare/cloudflare-python/issues/2526)) ([f0b7af9](https://github.com/cloudflare/cloudflare-python/commit/f0b7af9d7cbad933520d3e50657d4762c2ca156d))
* **api:** manual updates ([#2527](https://github.com/cloudflare/cloudflare-python/issues/2527)) ([aa892cc](https://github.com/cloudflare/cloudflare-python/commit/aa892cc55f7fb177521c2b2010bf760a9975c7cd))
* **api:** rename browsing_rendering to browser_rendering ([#2488](https://github.com/cloudflare/cloudflare-python/issues/2488)) ([6b3425f](https://github.com/cloudflare/cloudflare-python/commit/6b3425fe978466d1536f77212c4ac36c93aa6105))
* **browser_rendering:** move methods to top level ([#2490](https://github.com/cloudflare/cloudflare-python/issues/2490)) ([19e4cb0](https://github.com/cloudflare/cloudflare-python/commit/19e4cb01cff0811129fbac3e0f474f04532be483))
* **browsing_rendering:** add support for subresources ([#2484](https://github.com/cloudflare/cloudflare-python/issues/2484)) ([6739a41](https://github.com/cloudflare/cloudflare-python/commit/6739a4123bcf82fe58143ac51e69f590be8c1822))
* **cloudforce_one:** fix scans model ([#2504](https://github.com/cloudflare/cloudflare-python/issues/2504)) ([23e94c9](https://github.com/cloudflare/cloudflare-python/commit/23e94c9ee7ae82bc2931d077874a9a17dd8bfec3))
* **dns_settings:** fix hierarchy ([#2514](https://github.com/cloudflare/cloudflare-python/issues/2514)) ([a95d254](https://github.com/cloudflare/cloudflare-python/commit/a95d254cf22932f9f22e3e27171ae7efe35e6abd))
* **dns:** split account and zone DNS settings ([#2507](https://github.com/cloudflare/cloudflare-python/issues/2507)) ([6a80948](https://github.com/cloudflare/cloudflare-python/commit/6a809488ff2fd32ef13ad1dc37c1d9a052b79b98))
* **internal:** group browser rendering ([#2508](https://github.com/cloudflare/cloudflare-python/issues/2508)) ([349e280](https://github.com/cloudflare/cloudflare-python/commit/349e280cd359544242e6c78cacce97f437cf9125))
* **magic_cloud_networking:** add endpoint mappings ([#2550](https://github.com/cloudflare/cloudflare-python/issues/2550)) ([f0a6a21](https://github.com/cloudflare/cloudflare-python/commit/f0a6a21ceb592b32ea1079abfd42278f1da3d392))
* **radar:** add compromised credential endpoints ([#2552](https://github.com/cloudflare/cloudflare-python/issues/2552)) ([99c9845](https://github.com/cloudflare/cloudflare-python/commit/99c9845e2548528a5ea0fc1099d3b5c39a165dae))
* **radar:** add DNS endpoint ([#2487](https://github.com/cloudflare/cloudflare-python/issues/2487)) ([a5d4c51](https://github.com/cloudflare/cloudflare-python/commit/a5d4c51312ec12691f9fa4aa1e5ff3721d927d0a))
* **threat_events:** fix create endpoint ([#2532](https://github.com/cloudflare/cloudflare-python/issues/2532)) ([0a45fe8](https://github.com/cloudflare/cloudflare-python/commit/0a45fe8002fa64e2dda4fb7e91badb43e0436bcc))
* **threat_events:** shuffle endpoints from POST =&gt; PATCH ([#2525](https://github.com/cloudflare/cloudflare-python/issues/2525)) ([dc037a9](https://github.com/cloudflare/cloudflare-python/commit/dc037a9b9385fc979e11f64e5b576bef3d2a2d0a))
* **vpc_flows:** add token support ([#2485](https://github.com/cloudflare/cloudflare-python/issues/2485)) ([904614f](https://github.com/cloudflare/cloudflare-python/commit/904614f85526fa63f3eee05532f6285c2c5d0cdd))
* **waiting_rooms:** add account level list API ([#2524](https://github.com/cloudflare/cloudflare-python/issues/2524)) ([d10fb45](https://github.com/cloudflare/cloudflare-python/commit/d10fb45195b6b6d4b689bc5629877a7dee91a74b))
* **workers:** add in secrets endpoints ([#2540](https://github.com/cloudflare/cloudflare-python/issues/2540)) ([0f3127d](https://github.com/cloudflare/cloudflare-python/commit/0f3127d57e8675a30f10caf8ba052651e5f75954))
* **workflows:** add `bulk` support ([#2551](https://github.com/cloudflare/cloudflare-python/issues/2551)) ([45d91e2](https://github.com/cloudflare/cloudflare-python/commit/45d91e2a032aac5b4d1471027dbcd50e873dd0c8))


### Bug Fixes

* **api:** missing union discriminator naming ([#2548](https://github.com/cloudflare/cloudflare-python/issues/2548)) ([8c842a3](https://github.com/cloudflare/cloudflare-python/commit/8c842a3fc5e1fb641bb1cb279f5b143ed980bbed))
* **ci:** ensure pip is always available ([#2543](https://github.com/cloudflare/cloudflare-python/issues/2543)) ([5ab256e](https://github.com/cloudflare/cloudflare-python/commit/5ab256eb4d93222012a808fde8a119a60a4a8bc3))
* **ci:** remove publishing patch ([#2546](https://github.com/cloudflare/cloudflare-python/issues/2546)) ([2316376](https://github.com/cloudflare/cloudflare-python/commit/2316376a75b6a6ff41e1d1d7510206aa050ece09))
* **internal:** remove port scans pending path fixes ([#2498](https://github.com/cloudflare/cloudflare-python/issues/2498)) ([f3c8131](https://github.com/cloudflare/cloudflare-python/commit/f3c81313a8878f84abdfcd6b6f9af48126ece4c5))
* **r2_custom_domain:** update path placeholders to de-duplicate internal values ([#2506](https://github.com/cloudflare/cloudflare-python/issues/2506)) ([1288828](https://github.com/cloudflare/cloudflare-python/commit/1288828790c8cb3ddc38e81fb4e870406a0caab9))
* **workers_for_platforms:** remove cyclic import due to model ([#2542](https://github.com/cloudflare/cloudflare-python/issues/2542)) ([7d9d338](https://github.com/cloudflare/cloudflare-python/commit/7d9d3381eacc52694d477b388165a26f77bde9b5))


### Chores

* **docs:** update client docstring ([#2483](https://github.com/cloudflare/cloudflare-python/issues/2483)) ([e98bd28](https://github.com/cloudflare/cloudflare-python/commit/e98bd2880f1f33083e0ce1e585bcaa635eda4176))
* **internal:** bump rye to 0.44.0 ([#2536](https://github.com/cloudflare/cloudflare-python/issues/2536)) ([b1a4155](https://github.com/cloudflare/cloudflare-python/commit/b1a4155e83b067684f202159ad4b6f2b1d3c5283))
* **internal:** codegen related update ([#2475](https://github.com/cloudflare/cloudflare-python/issues/2475)) ([329c314](https://github.com/cloudflare/cloudflare-python/commit/329c314d1756618ef5434817f1077173041a0ebc))
* **internal:** codegen related update ([#2505](https://github.com/cloudflare/cloudflare-python/issues/2505)) ([ea4d061](https://github.com/cloudflare/cloudflare-python/commit/ea4d06178fa05d7907edd1d2869d566c80a1a567))
* **internal:** codegen related update ([#2511](https://github.com/cloudflare/cloudflare-python/issues/2511)) ([d8e67ed](https://github.com/cloudflare/cloudflare-python/commit/d8e67ede7ad1363353b09e93d29951df62b87ed5))
* **internal:** codegen related update ([#2512](https://github.com/cloudflare/cloudflare-python/issues/2512)) ([ee0fa76](https://github.com/cloudflare/cloudflare-python/commit/ee0fa7627138689a4115a9a54e3c504d9ef2d7a9))
* **internal:** mark VPC and PDF as initialisms ([#2486](https://github.com/cloudflare/cloudflare-python/issues/2486)) ([f0b00be](https://github.com/cloudflare/cloudflare-python/commit/f0b00beeebe149cc989e6c398b5f9ccfd2dce33b))
* **internal:** remove extra empty newlines ([#2529](https://github.com/cloudflare/cloudflare-python/issues/2529)) ([b1cabe6](https://github.com/cloudflare/cloudflare-python/commit/b1cabe63a9238d0e00cbde50b1a8d1843e26b03b))
* **internal:** remove unused http client options forwarding ([#2494](https://github.com/cloudflare/cloudflare-python/issues/2494)) ([db37526](https://github.com/cloudflare/cloudflare-python/commit/db375269cd6e68fc5b184384d15f5290e6b63cb7))


### Documentation

* update URLs from stainlessapi.com to stainless.com ([#2481](https://github.com/cloudflare/cloudflare-python/issues/2481)) ([fe98b1d](https://github.com/cloudflare/cloudflare-python/commit/fe98b1da5bed21d62ff14cb1c84f8f89da4a03ac))

## 4.0.0 (2025-01-13)

Full Changelog: [v3.1.1...v4.0.0](https://github.com/cloudflare/cloudflare-python/compare/v3.1.1...v4.0.0)

### ⚠ BREAKING CHANGES

* **addressing:** reshuffle relationship in the namespace to align with the product ([#2322](https://github.com/cloudflare/cloudflare-python/issues/2322))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2310](https://github.com/cloudflare/cloudflare-python/issues/2310))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2309](https://github.com/cloudflare/cloudflare-python/issues/2309))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2308](https://github.com/cloudflare/cloudflare-python/issues/2308))
* **loa_documents:** move download subresource into parent as `get` ([#2304](https://github.com/cloudflare/cloudflare-python/issues/2304))
* **addressing:** move service bindings to dedicated namespace  ([#2303](https://github.com/cloudflare/cloudflare-python/issues/2303))
* **ai:** move to dedicated namespace ([#2269](https://github.com/cloudflare/cloudflare-python/issues/2269))
* **kv:** move analytics under existing namespace ([#2239](https://github.com/cloudflare/cloudflare-python/issues/2239))
* **zone_transfers:** move under DNS namespace ([#2234](https://github.com/cloudflare/cloudflare-python/issues/2234))
* **dnssec:** move under DNS namespace ([#2233](https://github.com/cloudflare/cloudflare-python/issues/2233))
* **url_scanner:** swap all methods to be v2 only ([#2231](https://github.com/cloudflare/cloudflare-python/issues/2231))
* **warp_connector:** move under zero trust namespace ([#2220](https://github.com/cloudflare/cloudflare-python/issues/2220))

### Features

* **addressing:** move service bindings to dedicated namespace  ([#2303](https://github.com/cloudflare/cloudflare-python/issues/2303)) ([b9a842b](https://github.com/cloudflare/cloudflare-python/commit/b9a842b5a8d4351337422919805d0baf1ec1660d))
* **addressing:** reshuffle relationship in the namespace to align with the product ([#2322](https://github.com/cloudflare/cloudflare-python/issues/2322)) ([e6a1bfa](https://github.com/cloudflare/cloudflare-python/commit/e6a1bfad0b9885222c8dbec059dd132ba1a21e30))
* **ai:** add support for search endpoints and finetunes ([#2305](https://github.com/cloudflare/cloudflare-python/issues/2305)) ([4493d6c](https://github.com/cloudflare/cloudflare-python/commit/4493d6c280dae6cfc3ed1c4cb798e51a81061485))
* **ai:** move AI back to dedicated namespace ([#2277](https://github.com/cloudflare/cloudflare-python/issues/2277)) ([674c2ce](https://github.com/cloudflare/cloudflare-python/commit/674c2cec279102aa762e31ac6407e41a03f40352))
* **ai:** move to dedicated namespace ([#2269](https://github.com/cloudflare/cloudflare-python/issues/2269)) ([90d0608](https://github.com/cloudflare/cloudflare-python/commit/90d0608e7aaef397b418be05e847c9c4baf41eb8))
* **api:** Add new Aegis zone setting ([#2319](https://github.com/cloudflare/cloudflare-python/issues/2319)) ([dce9437](https://github.com/cloudflare/cloudflare-python/commit/dce94373dcd139a5fb4d77708f5b4a8a23716438))
* **api:** Add PATCH zone hold update method ([#2268](https://github.com/cloudflare/cloudflare-python/issues/2268)) ([f21869f](https://github.com/cloudflare/cloudflare-python/commit/f21869ffa917b954d9d35c451942fca34fd1284a))
* **api:** api shield operations updates; rename discovery resource ([#2296](https://github.com/cloudflare/cloudflare-python/issues/2296)) ([e7936f6](https://github.com/cloudflare/cloudflare-python/commit/e7936f6b3d285bc4243641a66b1c1d7404eb1328))
* **api:** api update ([#2124](https://github.com/cloudflare/cloudflare-python/issues/2124)) ([e03ce04](https://github.com/cloudflare/cloudflare-python/commit/e03ce048f9686baf14fca16b30d9a20278257f59))
* **api:** api update ([#2125](https://github.com/cloudflare/cloudflare-python/issues/2125)) ([798b1a0](https://github.com/cloudflare/cloudflare-python/commit/798b1a044e3042346af9c8d301586fa59c67aedf))
* **api:** api update ([#2126](https://github.com/cloudflare/cloudflare-python/issues/2126)) ([fe787a3](https://github.com/cloudflare/cloudflare-python/commit/fe787a344a1c5f06ceaef8ff8805e7c8072feb19))
* **api:** api update ([#2127](https://github.com/cloudflare/cloudflare-python/issues/2127)) ([eef643f](https://github.com/cloudflare/cloudflare-python/commit/eef643fdd935224ade161660b54b1758710948d5))
* **api:** api update ([#2129](https://github.com/cloudflare/cloudflare-python/issues/2129)) ([ff2f5dc](https://github.com/cloudflare/cloudflare-python/commit/ff2f5dc939fc3b3799c875a765a91ee11bdcbd83))
* **api:** api update ([#2130](https://github.com/cloudflare/cloudflare-python/issues/2130)) ([f57867d](https://github.com/cloudflare/cloudflare-python/commit/f57867db827b54228dd31bf1054fadd1ea808460))
* **api:** api update ([#2131](https://github.com/cloudflare/cloudflare-python/issues/2131)) ([e077e34](https://github.com/cloudflare/cloudflare-python/commit/e077e34c2219779e808540d268e90f1298b6334f))
* **api:** api update ([#2132](https://github.com/cloudflare/cloudflare-python/issues/2132)) ([f0898d4](https://github.com/cloudflare/cloudflare-python/commit/f0898d4b3752c6e035f91eb22555a0cc112c8026))
* **api:** api update ([#2133](https://github.com/cloudflare/cloudflare-python/issues/2133)) ([22d878b](https://github.com/cloudflare/cloudflare-python/commit/22d878bc6dfebc68e65dae946330f01b79b380b7))
* **api:** api update ([#2135](https://github.com/cloudflare/cloudflare-python/issues/2135)) ([29e0389](https://github.com/cloudflare/cloudflare-python/commit/29e038971efe26a45daaa9b0ac5eab248922f0a7))
* **api:** api update ([#2136](https://github.com/cloudflare/cloudflare-python/issues/2136)) ([b132a0d](https://github.com/cloudflare/cloudflare-python/commit/b132a0d47fa5b9bdf74271df8be5e9b36095a444))
* **api:** api update ([#2140](https://github.com/cloudflare/cloudflare-python/issues/2140)) ([385c772](https://github.com/cloudflare/cloudflare-python/commit/385c77263a4515a9c587302d1d94f4a714c9d031))
* **api:** api update ([#2142](https://github.com/cloudflare/cloudflare-python/issues/2142)) ([0b5a5d0](https://github.com/cloudflare/cloudflare-python/commit/0b5a5d0f0b62f5b9a21e50cb7b4209315a9cb7df))
* **api:** api update ([#2143](https://github.com/cloudflare/cloudflare-python/issues/2143)) ([2f10d9c](https://github.com/cloudflare/cloudflare-python/commit/2f10d9cc4c1c7d74b011da95e8c94971dccc4a0b))
* **api:** api update ([#2146](https://github.com/cloudflare/cloudflare-python/issues/2146)) ([c1e8143](https://github.com/cloudflare/cloudflare-python/commit/c1e8143d4fa54667933c9ab50c80b7ee12f0f872))
* **api:** api update ([#2147](https://github.com/cloudflare/cloudflare-python/issues/2147)) ([abbd9f7](https://github.com/cloudflare/cloudflare-python/commit/abbd9f710f32647ae8987b5cd370c1b1eda158a3))
* **api:** api update ([#2148](https://github.com/cloudflare/cloudflare-python/issues/2148)) ([178ca7e](https://github.com/cloudflare/cloudflare-python/commit/178ca7e20f6350a13a37b23451ddafc3d77a4a6b))
* **api:** api update ([#2149](https://github.com/cloudflare/cloudflare-python/issues/2149)) ([b6ca4bd](https://github.com/cloudflare/cloudflare-python/commit/b6ca4bd513190d7b1af48e24cee69340a6158ebd))
* **api:** api update ([#2150](https://github.com/cloudflare/cloudflare-python/issues/2150)) ([99d9133](https://github.com/cloudflare/cloudflare-python/commit/99d91330f715e705244cc698978cd2ab8548966a))
* **api:** api update ([#2151](https://github.com/cloudflare/cloudflare-python/issues/2151)) ([0ac8d45](https://github.com/cloudflare/cloudflare-python/commit/0ac8d45b16a19d823b1e04bc2417f6e2a3461cc2))
* **api:** api update ([#2159](https://github.com/cloudflare/cloudflare-python/issues/2159)) ([1629b7f](https://github.com/cloudflare/cloudflare-python/commit/1629b7f549d9f66bb92b0f6d39e204a164431447))
* **api:** api update ([#2160](https://github.com/cloudflare/cloudflare-python/issues/2160)) ([bc2b5c4](https://github.com/cloudflare/cloudflare-python/commit/bc2b5c431ad0ad27f107f5ba766ea0c07dfd0177))
* **api:** api update ([#2161](https://github.com/cloudflare/cloudflare-python/issues/2161)) ([441bcec](https://github.com/cloudflare/cloudflare-python/commit/441bcecde63c193c9e08800ce6ad6f43c022282b))
* **api:** api update ([#2162](https://github.com/cloudflare/cloudflare-python/issues/2162)) ([5244425](https://github.com/cloudflare/cloudflare-python/commit/5244425b52f1f512931708f879270cd7d287f1d0))
* **api:** api update ([#2163](https://github.com/cloudflare/cloudflare-python/issues/2163)) ([c2770ee](https://github.com/cloudflare/cloudflare-python/commit/c2770eec423f26d1ecad8a1f836ed5001acce4b1))
* **api:** api update ([#2167](https://github.com/cloudflare/cloudflare-python/issues/2167)) ([44c9de7](https://github.com/cloudflare/cloudflare-python/commit/44c9de7f4e4f1d294960ef892fe90ba1ed1c65b6))
* **api:** api update ([#2168](https://github.com/cloudflare/cloudflare-python/issues/2168)) ([86eff89](https://github.com/cloudflare/cloudflare-python/commit/86eff892d605f019f725d914670f442057d8f3fc))
* **api:** api update ([#2169](https://github.com/cloudflare/cloudflare-python/issues/2169)) ([94403aa](https://github.com/cloudflare/cloudflare-python/commit/94403aa020be977db4313269f5faaaa9a6119a00))
* **api:** api update ([#2170](https://github.com/cloudflare/cloudflare-python/issues/2170)) ([bfd27f8](https://github.com/cloudflare/cloudflare-python/commit/bfd27f86e196194e3e05330391574cb1d60ff46c))
* **api:** api update ([#2171](https://github.com/cloudflare/cloudflare-python/issues/2171)) ([f704605](https://github.com/cloudflare/cloudflare-python/commit/f70460538170f4af2d320fe0f46417afba060a0b))
* **api:** api update ([#2172](https://github.com/cloudflare/cloudflare-python/issues/2172)) ([abbdc97](https://github.com/cloudflare/cloudflare-python/commit/abbdc97e686c637f0479816fc4c1fd158edadc4f))
* **api:** api update ([#2173](https://github.com/cloudflare/cloudflare-python/issues/2173)) ([9e7ca11](https://github.com/cloudflare/cloudflare-python/commit/9e7ca11b0d9bac42d697b89bb021fd0010aa32cc))
* **api:** api update ([#2175](https://github.com/cloudflare/cloudflare-python/issues/2175)) ([d22a2de](https://github.com/cloudflare/cloudflare-python/commit/d22a2debd32f0b14a7587317d9a7a8e26e4065d9))
* **api:** api update ([#2179](https://github.com/cloudflare/cloudflare-python/issues/2179)) ([d39c7b5](https://github.com/cloudflare/cloudflare-python/commit/d39c7b51908c22ed91b2e7f68cb64ebf05bfabb9))
* **api:** api update ([#2180](https://github.com/cloudflare/cloudflare-python/issues/2180)) ([90be13d](https://github.com/cloudflare/cloudflare-python/commit/90be13db56fb6d1ae93dfa11c80580efc7f98d1c))
* **api:** api update ([#2181](https://github.com/cloudflare/cloudflare-python/issues/2181)) ([f3c2bb4](https://github.com/cloudflare/cloudflare-python/commit/f3c2bb42b357660881be9cce0dad1b2651e8f3de))
* **api:** api update ([#2188](https://github.com/cloudflare/cloudflare-python/issues/2188)) ([09acf0a](https://github.com/cloudflare/cloudflare-python/commit/09acf0aba6d4a44ba3ccd8ef3ebcd06bfd10c21a))
* **api:** api update ([#2197](https://github.com/cloudflare/cloudflare-python/issues/2197)) ([8fb8e8b](https://github.com/cloudflare/cloudflare-python/commit/8fb8e8b2abb398b42890d0dd11590e646e29184b))
* **api:** api update ([#2198](https://github.com/cloudflare/cloudflare-python/issues/2198)) ([1cad830](https://github.com/cloudflare/cloudflare-python/commit/1cad8304d05e4eee21adb38dde942a27b93b17cc))
* **api:** api update ([#2199](https://github.com/cloudflare/cloudflare-python/issues/2199)) ([2d5cecb](https://github.com/cloudflare/cloudflare-python/commit/2d5cecb75287ac39d04f04f6ffdcb982f080ff6d))
* **api:** api update ([#2200](https://github.com/cloudflare/cloudflare-python/issues/2200)) ([5be5fe6](https://github.com/cloudflare/cloudflare-python/commit/5be5fe6c91b8e8ef2fee80ef96eefcbb37f901ac))
* **api:** api update ([#2201](https://github.com/cloudflare/cloudflare-python/issues/2201)) ([dc752c1](https://github.com/cloudflare/cloudflare-python/commit/dc752c1096a02d869d6cd66f08c180fbfcd92989))
* **api:** api update ([#2202](https://github.com/cloudflare/cloudflare-python/issues/2202)) ([ace26df](https://github.com/cloudflare/cloudflare-python/commit/ace26df932afdff7531a4797aff9e38563fa3bb0))
* **api:** api update ([#2203](https://github.com/cloudflare/cloudflare-python/issues/2203)) ([1c97b11](https://github.com/cloudflare/cloudflare-python/commit/1c97b11edd92b89f75685022c95adf0c8167bb0c))
* **api:** api update ([#2205](https://github.com/cloudflare/cloudflare-python/issues/2205)) ([291389c](https://github.com/cloudflare/cloudflare-python/commit/291389c5d24ff8040ad88143cf76591b71464706))
* **api:** api update ([#2206](https://github.com/cloudflare/cloudflare-python/issues/2206)) ([546cb1c](https://github.com/cloudflare/cloudflare-python/commit/546cb1c67c6cff1bb71f1df9ecbcc8752f9cce00))
* **api:** api update ([#2209](https://github.com/cloudflare/cloudflare-python/issues/2209)) ([458a4a5](https://github.com/cloudflare/cloudflare-python/commit/458a4a57c8ef88b19fdacd6e63c24ab1c9191ecc))
* **api:** api update ([#2211](https://github.com/cloudflare/cloudflare-python/issues/2211)) ([51a0005](https://github.com/cloudflare/cloudflare-python/commit/51a00052d14453eaabd073d7d2fa44f012e5174c))
* **api:** api update ([#2212](https://github.com/cloudflare/cloudflare-python/issues/2212)) ([19d7551](https://github.com/cloudflare/cloudflare-python/commit/19d7551f7918da44de4d6ac0631655bfcca4a9f5))
* **api:** api update ([#2216](https://github.com/cloudflare/cloudflare-python/issues/2216)) ([272e71c](https://github.com/cloudflare/cloudflare-python/commit/272e71cf393077037e2098dcedf13e6999fc0a6a))
* **api:** api update ([#2219](https://github.com/cloudflare/cloudflare-python/issues/2219)) ([88819fc](https://github.com/cloudflare/cloudflare-python/commit/88819fcc48e653a284c6df579b6786276ef83ded))
* **api:** api update ([#2221](https://github.com/cloudflare/cloudflare-python/issues/2221)) ([0f01824](https://github.com/cloudflare/cloudflare-python/commit/0f018249fc22949f98487b7cc9689fe45646572a))
* **api:** api update ([#2223](https://github.com/cloudflare/cloudflare-python/issues/2223)) ([2e9734b](https://github.com/cloudflare/cloudflare-python/commit/2e9734b0e74ebf65e1da9e8eadab28947015c786))
* **api:** api update ([#2227](https://github.com/cloudflare/cloudflare-python/issues/2227)) ([ace3716](https://github.com/cloudflare/cloudflare-python/commit/ace371689884dc6d1e494776aa5960c71c59e2aa))
* **api:** api update ([#2237](https://github.com/cloudflare/cloudflare-python/issues/2237)) ([adc6f6b](https://github.com/cloudflare/cloudflare-python/commit/adc6f6bc433fe077c51a2f4700eaa541fed9a587))
* **api:** api update ([#2238](https://github.com/cloudflare/cloudflare-python/issues/2238)) ([84bc37c](https://github.com/cloudflare/cloudflare-python/commit/84bc37c6caabf0e22cb9e09f0c12e3a86c82135a))
* **api:** api update ([#2243](https://github.com/cloudflare/cloudflare-python/issues/2243)) ([86ca907](https://github.com/cloudflare/cloudflare-python/commit/86ca907944e3d48bdd2c929295f5ccaca3371fd1))
* **api:** api update ([#2244](https://github.com/cloudflare/cloudflare-python/issues/2244)) ([0978d14](https://github.com/cloudflare/cloudflare-python/commit/0978d147d0022c95225976d5e457fd49eddbd5b2))
* **api:** api update ([#2245](https://github.com/cloudflare/cloudflare-python/issues/2245)) ([c12dfc0](https://github.com/cloudflare/cloudflare-python/commit/c12dfc071a9e2307c27dd5e9b81444754a1f3646))
* **api:** api update ([#2247](https://github.com/cloudflare/cloudflare-python/issues/2247)) ([38a93e7](https://github.com/cloudflare/cloudflare-python/commit/38a93e757989c56d759debf0f9767a1f0b3049ce))
* **api:** api update ([#2266](https://github.com/cloudflare/cloudflare-python/issues/2266)) ([e738082](https://github.com/cloudflare/cloudflare-python/commit/e738082ba761fadc1648e5fec4d85c3bcf113bc7))
* **api:** api update ([#2273](https://github.com/cloudflare/cloudflare-python/issues/2273)) ([fcf96f7](https://github.com/cloudflare/cloudflare-python/commit/fcf96f73182777bd9242d6fa55d8921ba001cb59))
* **api:** api update ([#2276](https://github.com/cloudflare/cloudflare-python/issues/2276)) ([d77a47e](https://github.com/cloudflare/cloudflare-python/commit/d77a47e7ecccfeb3dd045e6759b7ccc9f1250ef1))
* **api:** api update ([#2284](https://github.com/cloudflare/cloudflare-python/issues/2284)) ([982f95a](https://github.com/cloudflare/cloudflare-python/commit/982f95ad5ff7f0271c47f65517ab98bd45dd81ce))
* **api:** api update ([#2285](https://github.com/cloudflare/cloudflare-python/issues/2285)) ([9cae1f0](https://github.com/cloudflare/cloudflare-python/commit/9cae1f099fde4204821ce3d1cf53f823d340b9ed))
* **api:** api update ([#2286](https://github.com/cloudflare/cloudflare-python/issues/2286)) ([efa8fcb](https://github.com/cloudflare/cloudflare-python/commit/efa8fcb9241f5dc73d020ba959b5b5c9914362d6))
* **api:** api update ([#2288](https://github.com/cloudflare/cloudflare-python/issues/2288)) ([52ec839](https://github.com/cloudflare/cloudflare-python/commit/52ec8391c9efe608740ce3118fdd5b6f4fc1e0c7))
* **api:** api update ([#2290](https://github.com/cloudflare/cloudflare-python/issues/2290)) ([db76849](https://github.com/cloudflare/cloudflare-python/commit/db7684993cff9cde91b0ad21637801cda763e5d7))
* **api:** api update ([#2291](https://github.com/cloudflare/cloudflare-python/issues/2291)) ([17a3ce1](https://github.com/cloudflare/cloudflare-python/commit/17a3ce1057e0e3b2392fe9131cad1dd75511bfc3))
* **api:** api update ([#2292](https://github.com/cloudflare/cloudflare-python/issues/2292)) ([5408013](https://github.com/cloudflare/cloudflare-python/commit/5408013619994ba4cc5559774e09a6d42d9abe82))
* **api:** api update ([#2293](https://github.com/cloudflare/cloudflare-python/issues/2293)) ([f2cdcdc](https://github.com/cloudflare/cloudflare-python/commit/f2cdcdc4d6b545df85cd2f1f0b5de6889d787221))
* **api:** api update ([#2294](https://github.com/cloudflare/cloudflare-python/issues/2294)) ([17db44d](https://github.com/cloudflare/cloudflare-python/commit/17db44d1b1a346c9e4fcb098a18133cc96a2b4de))
* **api:** api update ([#2297](https://github.com/cloudflare/cloudflare-python/issues/2297)) ([1d4bea4](https://github.com/cloudflare/cloudflare-python/commit/1d4bea4918fedf83c7e3d23237130767c448f58c))
* **api:** api update ([#2298](https://github.com/cloudflare/cloudflare-python/issues/2298)) ([2085a9e](https://github.com/cloudflare/cloudflare-python/commit/2085a9ea0312b66a6d354c0ccbfb167339ce43ba))
* **api:** api update ([#2299](https://github.com/cloudflare/cloudflare-python/issues/2299)) ([429c4ee](https://github.com/cloudflare/cloudflare-python/commit/429c4ee023eeeaf05139c7cf98719686d44d0417))
* **api:** api update ([#2313](https://github.com/cloudflare/cloudflare-python/issues/2313)) ([6c97352](https://github.com/cloudflare/cloudflare-python/commit/6c97352fd404cffb799f6862d7f00860ad93493d))
* **api:** api update ([#2315](https://github.com/cloudflare/cloudflare-python/issues/2315)) ([09f456c](https://github.com/cloudflare/cloudflare-python/commit/09f456c084a2ac37f19adcc41b3807256d1ae6f7))
* **api:** api update ([#2317](https://github.com/cloudflare/cloudflare-python/issues/2317)) ([c6cf3dc](https://github.com/cloudflare/cloudflare-python/commit/c6cf3dc770cff467edcc5d2f6a408bb66be11c7a))
* **api:** api update ([#2318](https://github.com/cloudflare/cloudflare-python/issues/2318)) ([9229d53](https://github.com/cloudflare/cloudflare-python/commit/9229d539d1e8c2872af176744cabe7c1604fb93f))
* **api:** api update ([#2320](https://github.com/cloudflare/cloudflare-python/issues/2320)) ([bdb21a5](https://github.com/cloudflare/cloudflare-python/commit/bdb21a52db862066a29a86e2a38477cc9ed9e040))
* **api:** api update ([#2343](https://github.com/cloudflare/cloudflare-python/issues/2343)) ([1bd37b9](https://github.com/cloudflare/cloudflare-python/commit/1bd37b9d644696f4b5181791810fe39c57654796))
* **api:** api update ([#2344](https://github.com/cloudflare/cloudflare-python/issues/2344)) ([4423d8f](https://github.com/cloudflare/cloudflare-python/commit/4423d8f45b52ba3cf221c995e066e5d0cff67e9e))
* **api:** api update ([#2347](https://github.com/cloudflare/cloudflare-python/issues/2347)) ([8225a83](https://github.com/cloudflare/cloudflare-python/commit/8225a833982b22e8d5ef3a9bbe725a97fca7b7e3))
* **api:** api update ([#2355](https://github.com/cloudflare/cloudflare-python/issues/2355)) ([1dedfa9](https://github.com/cloudflare/cloudflare-python/commit/1dedfa998d98b9dd8cde54f23f01fb65a0fe93bd))
* **api:** clean up indirect models ([#2155](https://github.com/cloudflare/cloudflare-python/issues/2155)) ([503ab54](https://github.com/cloudflare/cloudflare-python/commit/503ab54a5afff1d832a1f9243bda27ad982e3451))
* **api:** clean up missing model references ([#2138](https://github.com/cloudflare/cloudflare-python/issues/2138)) ([74f433a](https://github.com/cloudflare/cloudflare-python/commit/74f433a9e010471cfa87af98c2586195fb764c5d))
* **api:** clean up missing models ([#2178](https://github.com/cloudflare/cloudflare-python/issues/2178)) ([bd94126](https://github.com/cloudflare/cloudflare-python/commit/bd94126a86d0cf376a8856a9c8077600285f2b70))
* **api:** fix internal URL mappings ([#2267](https://github.com/cloudflare/cloudflare-python/issues/2267)) ([165bc8c](https://github.com/cloudflare/cloudflare-python/commit/165bc8c274b7f6688b95f018fd86d312a5de0a17))
* **api:** introduce bulk operation methods ([#2177](https://github.com/cloudflare/cloudflare-python/issues/2177)) ([3fd5de2](https://github.com/cloudflare/cloudflare-python/commit/3fd5de24f338955457a1b47fa0fea3d7bfc796cc))
* **api:** manual updates ([#2164](https://github.com/cloudflare/cloudflare-python/issues/2164)) ([3f20b98](https://github.com/cloudflare/cloudflare-python/commit/3f20b98dee636ed17903cff36351c66e97ac1795))
* **api:** manual updates ([#2195](https://github.com/cloudflare/cloudflare-python/issues/2195)) ([2de0fb0](https://github.com/cloudflare/cloudflare-python/commit/2de0fb0b3f46aefd97d06e22b6441a573ee228a2))
* **api:** manual updates ([#2207](https://github.com/cloudflare/cloudflare-python/issues/2207)) ([d40b099](https://github.com/cloudflare/cloudflare-python/commit/d40b09962fc1e3d0f96c2cace0a29a81ff4b026c))
* **api:** manual updates ([#2226](https://github.com/cloudflare/cloudflare-python/issues/2226)) ([7065932](https://github.com/cloudflare/cloudflare-python/commit/70659321d956ea2512f2a0f7e33c4c198c34ee91))
* **api:** manual updates ([#2255](https://github.com/cloudflare/cloudflare-python/issues/2255)) ([f70b142](https://github.com/cloudflare/cloudflare-python/commit/f70b142bfe940e4e6566e9e1f815ecda7b5dbe99))
* **api:** manual updates ([#2295](https://github.com/cloudflare/cloudflare-python/issues/2295)) ([a3043d4](https://github.com/cloudflare/cloudflare-python/commit/a3043d4a8cc00e9c63597e5a6baabd6d207ceb63))
* **api:** manual updates ([#2301](https://github.com/cloudflare/cloudflare-python/issues/2301)) ([91253c2](https://github.com/cloudflare/cloudflare-python/commit/91253c2a7c5245101caa220f8f44833d8a937008))
* **api:** manual updates ([#2302](https://github.com/cloudflare/cloudflare-python/issues/2302)) ([df84d3a](https://github.com/cloudflare/cloudflare-python/commit/df84d3a36679693d2bed6ee4f8a73d82fb7fa8ef))
* **api:** manual updates ([#2312](https://github.com/cloudflare/cloudflare-python/issues/2312)) ([f7ca287](https://github.com/cloudflare/cloudflare-python/commit/f7ca287ebc2001eb8e2c153fbf72561d05a5da63))
* **api:** manual updates ([#2325](https://github.com/cloudflare/cloudflare-python/issues/2325)) ([2a2e199](https://github.com/cloudflare/cloudflare-python/commit/2a2e1991f7d1831ccd1010fedb699df1f91c89a9))
* **api:** manual updates ([#2326](https://github.com/cloudflare/cloudflare-python/issues/2326)) ([7e80cb8](https://github.com/cloudflare/cloudflare-python/commit/7e80cb872d94c564f1eef0c8db3f141bcd864259))
* **api:** manual updates ([#2349](https://github.com/cloudflare/cloudflare-python/issues/2349)) ([878ae25](https://github.com/cloudflare/cloudflare-python/commit/878ae25e6b05626f0b9fc97ecb37728cb54279fd))
* **api:** manual updates ([#2351](https://github.com/cloudflare/cloudflare-python/issues/2351)) ([85fd586](https://github.com/cloudflare/cloudflare-python/commit/85fd5868a8e6b38f6ba46f06bd7688678892e106))
* **api:** map in new endpoints for account owned tokens, dns setting views and worker assets ([#2144](https://github.com/cloudflare/cloudflare-python/issues/2144)) ([6e79a67](https://github.com/cloudflare/cloudflare-python/commit/6e79a67fbf36ca0f2325356f7d1137d84f5cb1fc))
* **api:** map more endpoints ([#2287](https://github.com/cloudflare/cloudflare-python/issues/2287)) ([ce7f872](https://github.com/cloudflare/cloudflare-python/commit/ce7f87207e24de6804309af06b84dfc11c9dded2))
* **api:** mark JSON as initialism ([#2324](https://github.com/cloudflare/cloudflare-python/issues/2324)) ([da91e21](https://github.com/cloudflare/cloudflare-python/commit/da91e219eda9065b5703aa70bbbcc9340cacf5de))
* **api:** remap models for magic visibility ([#2128](https://github.com/cloudflare/cloudflare-python/issues/2128)) ([dae1150](https://github.com/cloudflare/cloudflare-python/commit/dae115058bdea915f5aa5b386a68c4387b356ef6))
* **api:** remove unneeded DNS transforms ([#2341](https://github.com/cloudflare/cloudflare-python/issues/2341)) ([11683b6](https://github.com/cloudflare/cloudflare-python/commit/11683b6141096c18d14e01d11892bd177bdd3040))
* **api:** skip authorization failures in prism ([#2323](https://github.com/cloudflare/cloudflare-python/issues/2323)) ([cc90fdc](https://github.com/cloudflare/cloudflare-python/commit/cc90fdc42244a7110a6365c66c10bbc1ca9ea46b))
* **api:** update api shield operation endpoint ([#2348](https://github.com/cloudflare/cloudflare-python/issues/2348)) ([61a852b](https://github.com/cloudflare/cloudflare-python/commit/61a852b624877c54705bb5b5e7648e424cfe9a57))
* **api:** Update verb on PATCH zone hold method ([#2275](https://github.com/cloudflare/cloudflare-python/issues/2275)) ([5c57d32](https://github.com/cloudflare/cloudflare-python/commit/5c57d32bf17901ec1e258cdbefad49f0f3e2ed06))
* **api:** update via SDK Studio ([#2182](https://github.com/cloudflare/cloudflare-python/issues/2182)) ([660adfd](https://github.com/cloudflare/cloudflare-python/commit/660adfde851b2e4110bd98070ac7dd684ba009cc))
* **api:** update via SDK Studio ([#2183](https://github.com/cloudflare/cloudflare-python/issues/2183)) ([cda5a42](https://github.com/cloudflare/cloudflare-python/commit/cda5a42a9ed789b99ae168e52e99255bbf1d946f))
* **api:** update via SDK Studio ([#2184](https://github.com/cloudflare/cloudflare-python/issues/2184)) ([838f684](https://github.com/cloudflare/cloudflare-python/commit/838f684bb71ddb6f9fc0a8b4830340a14421f15c))
* **api:** update via SDK Studio ([#2185](https://github.com/cloudflare/cloudflare-python/issues/2185)) ([e727768](https://github.com/cloudflare/cloudflare-python/commit/e727768f549e968b5f906f768a46a7930d59ab4f))
* **api:** update via SDK Studio ([#2187](https://github.com/cloudflare/cloudflare-python/issues/2187)) ([4e1d81a](https://github.com/cloudflare/cloudflare-python/commit/4e1d81a1640edbde3a58fa79451c0d4287c8abd9))
* **api:** update via SDK Studio ([#2189](https://github.com/cloudflare/cloudflare-python/issues/2189)) ([93cfe28](https://github.com/cloudflare/cloudflare-python/commit/93cfe2870ad304ba87c7a055685f12121a470b53))
* **api:** update via SDK Studio ([#2190](https://github.com/cloudflare/cloudflare-python/issues/2190)) ([4b59193](https://github.com/cloudflare/cloudflare-python/commit/4b5919334b2d9d758c1d48e3aca466322c061752))
* **api:** update via SDK Studio ([#2191](https://github.com/cloudflare/cloudflare-python/issues/2191)) ([b480965](https://github.com/cloudflare/cloudflare-python/commit/b48096544baf31b65ec0a2a7f2279eee8716110f))
* **api:** update via SDK Studio ([#2192](https://github.com/cloudflare/cloudflare-python/issues/2192)) ([f1b6c86](https://github.com/cloudflare/cloudflare-python/commit/f1b6c86ef5d49e369db6d6edd33527cf06796110))
* **api:** update via SDK Studio ([#2193](https://github.com/cloudflare/cloudflare-python/issues/2193)) ([d4deaed](https://github.com/cloudflare/cloudflare-python/commit/d4deaed06b6f87c079b07c8b2d00dbe7c857be5c))
* **api:** update via SDK Studio ([#2194](https://github.com/cloudflare/cloudflare-python/issues/2194)) ([9949651](https://github.com/cloudflare/cloudflare-python/commit/9949651a0667f934d1de17a4ee564a82e313b42f))
* **cloud_connector:** define body param name ([#2314](https://github.com/cloudflare/cloudflare-python/issues/2314)) ([b04ba76](https://github.com/cloudflare/cloudflare-python/commit/b04ba760dcdc0f7f47edc48613f3f8ee26ba7dc4))
* **content_scanning:** introduce support ([#2254](https://github.com/cloudflare/cloudflare-python/issues/2254)) ([39bd39c](https://github.com/cloudflare/cloudflare-python/commit/39bd39c5446fe5e7861577fd60a33bbf47ab0459))
* Delete examples/.keep ([ebd0a3a](https://github.com/cloudflare/cloudflare-python/commit/ebd0a3af400c8a5581c536ec33c2cdaa8c47c230))
* **dex:** add commands support ([#2248](https://github.com/cloudflare/cloudflare-python/issues/2248)) ([8b5316e](https://github.com/cloudflare/cloudflare-python/commit/8b5316e41c3f991f3d00e8056d6fcc6691ebd315))
* **dlp:** disable problematic test ([#2261](https://github.com/cloudflare/cloudflare-python/issues/2261)) ([560801e](https://github.com/cloudflare/cloudflare-python/commit/560801e9823b6d14b0fcc81f0dae6a01bf803fdc))
* **dlp:** skip tests for `entries` update due to HTTP 422 in prism ([#2331](https://github.com/cloudflare/cloudflare-python/issues/2331)) ([0a952c0](https://github.com/cloudflare/cloudflare-python/commit/0a952c0532b30863206e11482f4bca004376012d))
* **dns_firewall:** break out into standalone package ([#2235](https://github.com/cloudflare/cloudflare-python/issues/2235)) ([34e5a29](https://github.com/cloudflare/cloudflare-python/commit/34e5a2986d27893aad15ba1a5fb2b52b906b742e))
* **dns:** add models for batch operations and response ([#2339](https://github.com/cloudflare/cloudflare-python/issues/2339)) ([645adba](https://github.com/cloudflare/cloudflare-python/commit/645adba8004c7d1331534c1929cedcd78f990341))
* **dns:** fix model oneOf ([#2278](https://github.com/cloudflare/cloudflare-python/issues/2278)) ([e5c69df](https://github.com/cloudflare/cloudflare-python/commit/e5c69df85f4b6fb713998a9637b2cec4bf736103))
* **dns:** remove `delta` model ([#2242](https://github.com/cloudflare/cloudflare-python/issues/2242)) ([571fe0e](https://github.com/cloudflare/cloudflare-python/commit/571fe0eafb49c9354dd72c8108deec22f6e7cced))
* **dnssec:** move under DNS namespace ([#2233](https://github.com/cloudflare/cloudflare-python/issues/2233)) ([40cb3e1](https://github.com/cloudflare/cloudflare-python/commit/40cb3e10a7f55565fcdeacc7a72541c8ad995f26))
* **examples:** update paths to reflect namespace changes ([#2334](https://github.com/cloudflare/cloudflare-python/issues/2334)) ([7af6c00](https://github.com/cloudflare/cloudflare-python/commit/7af6c0025b2560a9360a7db24d22e39855c5162d))
* fix(project): constrain incompatible httpx and pydantic versions ([cb5fbad](https://github.com/cloudflare/cloudflare-python/commit/cb5fbad85238e1d69486c5b0f462bbb2dfc4a196))
* **fleet_status:** update path placeholders to match conventions ([#2153](https://github.com/cloudflare/cloudflare-python/issues/2153)) ([66d6d48](https://github.com/cloudflare/cloudflare-python/commit/66d6d48e74d138083aaeaa23f3ffd61421cea0e5))
* generate more types that are used as request bodies ([#2263](https://github.com/cloudflare/cloudflare-python/issues/2263)) ([acbdc24](https://github.com/cloudflare/cloudflare-python/commit/acbdc24863007e8325b9418442177b4c8c8872f7))
* **iam:** fix model mappings ([#2154](https://github.com/cloudflare/cloudflare-python/issues/2154)) ([354f6d2](https://github.com/cloudflare/cloudflare-python/commit/354f6d28d063a98f23f0164d8d2f52077f541f3f))
* **infrastructure_targets:** add bulk endpoints ([#2246](https://github.com/cloudflare/cloudflare-python/issues/2246)) ([e2f5e1b](https://github.com/cloudflare/cloudflare-python/commit/e2f5e1b186e276930e96fb0c6abe3367769a1c38))
* **internal:** update path placeholders ([#2224](https://github.com/cloudflare/cloudflare-python/issues/2224)) ([2cad4a0](https://github.com/cloudflare/cloudflare-python/commit/2cad4a00e9468813e3c41bf22e7bac67e7abdcd3))
* **kv:** move analytics under existing namespace ([#2239](https://github.com/cloudflare/cloudflare-python/issues/2239)) ([375bc8c](https://github.com/cloudflare/cloudflare-python/commit/375bc8c56e744bc1dfaefc9a508b263d40298c8d))
* **leaked_credential_check:** add terraform resource ([#2229](https://github.com/cloudflare/cloudflare-python/issues/2229)) ([2b35234](https://github.com/cloudflare/cloudflare-python/commit/2b35234067d54ac83fcf2936cda096ebc00326c9))
* **list_item:** remove duplicated `anyOf` properties from component ([#2342](https://github.com/cloudflare/cloudflare-python/issues/2342)) ([2a3b8c5](https://github.com/cloudflare/cloudflare-python/commit/2a3b8c5c9564a4fed1ec85e2be1347d0e9dc324a))
* **loa_documents:** move download subresource into parent as `get` ([#2304](https://github.com/cloudflare/cloudflare-python/issues/2304)) ([c10d3b7](https://github.com/cloudflare/cloudflare-python/commit/c10d3b7485614eb6db9095970cfde190d2d04f26))
* **origin_post_quantum_encryption:** swap PUT for PATCH operation ([#2321](https://github.com/cloudflare/cloudflare-python/issues/2321)) ([f6b6e83](https://github.com/cloudflare/cloudflare-python/commit/f6b6e83986b80b1efdc20a5cac129d7690f8ce0b))
* **pagerules:** rename namespace to page_rules ([#2262](https://github.com/cloudflare/cloudflare-python/issues/2262)) ([72b7def](https://github.com/cloudflare/cloudflare-python/commit/72b7defac7788d481c84975c2fdd78a94a0692f1))
* **python:** expand `model_type` rename to paths as well ([#2156](https://github.com/cloudflare/cloudflare-python/issues/2156)) ([9abf6d5](https://github.com/cloudflare/cloudflare-python/commit/9abf6d52c26439bf77583070e71b0826df8d424d))
* **r2_bucket:** add `cors` support ([#2196](https://github.com/cloudflare/cloudflare-python/issues/2196)) ([8ed5f71](https://github.com/cloudflare/cloudflare-python/commit/8ed5f71bba52a6946622b7f5067beaea27ccc39e))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2308](https://github.com/cloudflare/cloudflare-python/issues/2308)) ([5dfdcbd](https://github.com/cloudflare/cloudflare-python/commit/5dfdcbd6e17515a4aca686e85b16c49e1149640f))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2309](https://github.com/cloudflare/cloudflare-python/issues/2309)) ([fd63955](https://github.com/cloudflare/cloudflare-python/commit/fd6395586b30e623f1bab71ac00fea7357411e14))
* **r2:** rename `cf-r2-jurisdiction` to more usable `jurisdiction` parameter ([#2310](https://github.com/cloudflare/cloudflare-python/issues/2310)) ([a1ef1be](https://github.com/cloudflare/cloudflare-python/commit/a1ef1be8af3964536e101ad12a6f93016dc301da))
* release: 3.1.1 ([6a4602a](https://github.com/cloudflare/cloudflare-python/commit/6a4602abc1823f5736310de65b31ea2e61150966))
* swap DNS example to A ([792e093](https://github.com/cloudflare/cloudflare-python/commit/792e09384144e5dd93f95ac3698d4d43446172f0))
* **tokens:** move condition and policy to shared models ([#2158](https://github.com/cloudflare/cloudflare-python/issues/2158)) ([f92d492](https://github.com/cloudflare/cloudflare-python/commit/f92d4929376afd516df711cf1c924f6271968e02))
* **tokens:** move token value model to shared ([#2157](https://github.com/cloudflare/cloudflare-python/issues/2157)) ([8c246c1](https://github.com/cloudflare/cloudflare-python/commit/8c246c1361c13e2b1fb113c60ce53a136be44c64))
* **url_scanner:** swap all methods to be v2 only ([#2231](https://github.com/cloudflare/cloudflare-python/issues/2231)) ([3823729](https://github.com/cloudflare/cloudflare-python/commit/3823729022c9ca725dcedde6aa63c219fa995ee5))
* **urlscanner:** swap to v2 create ([#2225](https://github.com/cloudflare/cloudflare-python/issues/2225)) ([c04d762](https://github.com/cloudflare/cloudflare-python/commit/c04d762fc05726d68830b088d7fbfd84894fbf32))
* **warp_connector:** move under zero trust namespace ([#2220](https://github.com/cloudflare/cloudflare-python/issues/2220)) ([de07ba2](https://github.com/cloudflare/cloudflare-python/commit/de07ba24fc81f72885d59f10b4c8e7eef9826944))
* **workers:** add routes support ([#2279](https://github.com/cloudflare/cloudflare-python/issues/2279)) ([0991241](https://github.com/cloudflare/cloudflare-python/commit/0991241905ea11aa4a19918ec1bce63ce7600202))
* **zero_trust_device_certificates:** update path placeholders ([#2204](https://github.com/cloudflare/cloudflare-python/issues/2204)) ([f43f392](https://github.com/cloudflare/cloudflare-python/commit/f43f3928ec1abb15151cfb82934de2d20a8e3fed))
* **zero_trust_device:** reshuffle structure to allow use of custom and default ([#2137](https://github.com/cloudflare/cloudflare-python/issues/2137)) ([e323e62](https://github.com/cloudflare/cloudflare-python/commit/e323e62645bbaac3203bf0119217834683babfef))
* **zero_trust_organization:** swap to upsert for creation ([#2186](https://github.com/cloudflare/cloudflare-python/issues/2186)) ([eeb6d8e](https://github.com/cloudflare/cloudflare-python/commit/eeb6d8eeb3a39e1a86b557a29a161ff92fd047fe))
* **zone_settings:** update `origin_max_http_version` model ([#2311](https://github.com/cloudflare/cloudflare-python/issues/2311)) ([20fbd7d](https://github.com/cloudflare/cloudflare-python/commit/20fbd7d260eb6b14adf3b2529aa4b2614eaaabec))
* **zone_transfers:** move under DNS namespace ([#2234](https://github.com/cloudflare/cloudflare-python/issues/2234)) ([c3cd782](https://github.com/cloudflare/cloudflare-python/commit/c3cd782dea8308b6a4586f596a535ef740369d67))


### Bug Fixes

* **api:** better support union schemas with common properties ([#2340](https://github.com/cloudflare/cloudflare-python/issues/2340)) ([e6ff06c](https://github.com/cloudflare/cloudflare-python/commit/e6ff06cb56f6b79e789064217e7ee50f6644ce82))
* **client:** compat with new httpx 0.28.0 release ([#2228](https://github.com/cloudflare/cloudflare-python/issues/2228)) ([a369813](https://github.com/cloudflare/cloudflare-python/commit/a3698135b838d03f700276109276727471b76ecf))
* **client:** only call .close() when needed ([#2330](https://github.com/cloudflare/cloudflare-python/issues/2330)) ([349d7af](https://github.com/cloudflare/cloudflare-python/commit/349d7af56845d29df10a1f6666c303e6169e2620))
* correctly handle deserialising `cls` fields ([#2350](https://github.com/cloudflare/cloudflare-python/issues/2350)) ([a1e865f](https://github.com/cloudflare/cloudflare-python/commit/a1e865f0270d6ee3381b03d1c6d37c2bbbf218dd))
* **example:** update example to reflect new structure ([d723b37](https://github.com/cloudflare/cloudflare-python/commit/d723b3769b26da7e6110fe831b8b83c6da492cd1))
* **internal:** add cleaner handling of DNS unions ([#2270](https://github.com/cloudflare/cloudflare-python/issues/2270)) ([582142f](https://github.com/cloudflare/cloudflare-python/commit/582142f123d8a0558f692a2ebd7d611565ce7a98))
* **project:** constrain incompatible httpx and pydantic versions ([00f4d23](https://github.com/cloudflare/cloudflare-python/commit/00f4d2345834d04ddd3bb343360b2edccc5ca060))
* **types:** correct forward usage ([41a2158](https://github.com/cloudflare/cloudflare-python/commit/41a215873a52150ce039f36e8733abca5725b030))
* **types:** work around cyclical import error ([10e2b12](https://github.com/cloudflare/cloudflare-python/commit/10e2b1241cf85c916a60db52fc1707bd88535eff))
* **urlscanner:** fix invalid schema definition for plain text ([#2256](https://github.com/cloudflare/cloudflare-python/issues/2256)) ([db72d31](https://github.com/cloudflare/cloudflare-python/commit/db72d31b7cc2e4ca249e71c36603a3393c61f093))
* **waiting_room_rules:** define `body_param_name` for bulk rules endpoint  ([#2139](https://github.com/cloudflare/cloudflare-python/issues/2139)) ([a88b77d](https://github.com/cloudflare/cloudflare-python/commit/a88b77db25873cf057bece8a86e3a6b64746caf4))


### Reverts

* fix(project): constrain incompatible httpx and pydantic versions ([4823b68](https://github.com/cloudflare/cloudflare-python/commit/4823b68243dc8c0b26b3c479a08ee607115f8108))


### Chores

* add missing isclass check ([#2316](https://github.com/cloudflare/cloudflare-python/issues/2316)) ([a271105](https://github.com/cloudflare/cloudflare-python/commit/a271105854ad21137adef848f77bcb71f8083e77))
* **examples:** fix DNS record example ([520a260](https://github.com/cloudflare/cloudflare-python/commit/520a260515f5bc041ae3ac81351665d3aceee7ed))
* fix cyclical imports ([#2353](https://github.com/cloudflare/cloudflare-python/issues/2353)) ([7f83adf](https://github.com/cloudflare/cloudflare-python/commit/7f83adf1533becfec870dd0da2082a0d4c28cec9))
* **internal:** add support for TypeAliasType ([#2265](https://github.com/cloudflare/cloudflare-python/issues/2265)) ([f68f721](https://github.com/cloudflare/cloudflare-python/commit/f68f721a33eaa613afd35659b2ab597fe4fa6330))
* **internal:** bump httpx dependency ([#2328](https://github.com/cloudflare/cloudflare-python/issues/2328)) ([799c954](https://github.com/cloudflare/cloudflare-python/commit/799c954083db83726ed5be6a7b0b53713f258f3f))
* **internal:** bump pydantic dependency ([#2251](https://github.com/cloudflare/cloudflare-python/issues/2251)) ([ff3807c](https://github.com/cloudflare/cloudflare-python/commit/ff3807c96489abd5a16254e242ee51be7e72696d))
* **internal:** bump pyright ([#2232](https://github.com/cloudflare/cloudflare-python/issues/2232)) ([7d503e6](https://github.com/cloudflare/cloudflare-python/commit/7d503e6c363aa6f78603c9df0bce20edb33a9d50))
* **internal:** bump pyright ([#2264](https://github.com/cloudflare/cloudflare-python/issues/2264)) ([72e5f89](https://github.com/cloudflare/cloudflare-python/commit/72e5f89f7dec1bb5d37dc374f16858373250ff5b))
* **internal:** codegen related update ([#2176](https://github.com/cloudflare/cloudflare-python/issues/2176)) ([c810755](https://github.com/cloudflare/cloudflare-python/commit/c810755564d385aceab09b2d3afb6b2186a0a19c))
* **internal:** codegen related update ([#2213](https://github.com/cloudflare/cloudflare-python/issues/2213)) ([5bf1ef5](https://github.com/cloudflare/cloudflare-python/commit/5bf1ef5e81c43c69294d9c230fb730ebfbee1174))
* **internal:** codegen related update ([#2214](https://github.com/cloudflare/cloudflare-python/issues/2214)) ([515e68c](https://github.com/cloudflare/cloudflare-python/commit/515e68c5bd6ca9215e35e4d118a0bf9d4dff3e31))
* **internal:** codegen related update ([#2217](https://github.com/cloudflare/cloudflare-python/issues/2217)) ([09de961](https://github.com/cloudflare/cloudflare-python/commit/09de961772df5289817225b381b41a39073e3037))
* **internal:** codegen related update ([#2218](https://github.com/cloudflare/cloudflare-python/issues/2218)) ([55b8cff](https://github.com/cloudflare/cloudflare-python/commit/55b8cff543096383728c16394cd10af26c2736ee))
* **internal:** codegen related update ([#2230](https://github.com/cloudflare/cloudflare-python/issues/2230)) ([1156419](https://github.com/cloudflare/cloudflare-python/commit/1156419c4db1c9cbdc155e0c9a655bda7f16cfea))
* **internal:** codegen related update ([#2253](https://github.com/cloudflare/cloudflare-python/issues/2253)) ([89e9982](https://github.com/cloudflare/cloudflare-python/commit/89e9982bc2c713aa32c4f39dfd4fe8f02fa6cee8))
* **internal:** codegen related update ([#2282](https://github.com/cloudflare/cloudflare-python/issues/2282)) ([712c994](https://github.com/cloudflare/cloudflare-python/commit/712c9942761fcae1277545d7814ae07d88a3191e))
* **internal:** codegen related update ([#2289](https://github.com/cloudflare/cloudflare-python/issues/2289)) ([9cb1e41](https://github.com/cloudflare/cloudflare-python/commit/9cb1e41da92e3610e53562529c702b4cc4a51935))
* **internal:** codegen related update ([#2300](https://github.com/cloudflare/cloudflare-python/issues/2300)) ([73ec2ba](https://github.com/cloudflare/cloudflare-python/commit/73ec2ba285e5b6693234649f595acae1ed3cda52))
* **internal:** codegen related update ([#2327](https://github.com/cloudflare/cloudflare-python/issues/2327)) ([ff79b8b](https://github.com/cloudflare/cloudflare-python/commit/ff79b8b6b1ff0fa3c6bb78095e661da4ef89ef6d))
* **internal:** codegen related update ([#2337](https://github.com/cloudflare/cloudflare-python/issues/2337)) ([e0e0068](https://github.com/cloudflare/cloudflare-python/commit/e0e006853574be398ffa3d3d052b5be42148b1cf))
* **internal:** exclude mypy from running on tests ([#2222](https://github.com/cloudflare/cloudflare-python/issues/2222)) ([ee088e9](https://github.com/cloudflare/cloudflare-python/commit/ee088e9f998ac5ea8e1e0b2f307c8840c4650580))
* **internal:** fix formatting ([a824f1b](https://github.com/cloudflare/cloudflare-python/commit/a824f1b1ea42835c2e997410497b93bc4534db04))
* **internal:** fix some typos ([#2283](https://github.com/cloudflare/cloudflare-python/issues/2283)) ([6b98f7a](https://github.com/cloudflare/cloudflare-python/commit/6b98f7a14e94290f6d289395d1317d6764221a0f))
* **internal:** remove some duplicated imports ([#2272](https://github.com/cloudflare/cloudflare-python/issues/2272)) ([2fe9a70](https://github.com/cloudflare/cloudflare-python/commit/2fe9a7082bce51ad786821210d444dfa17594dfa))
* **internal:** skip broken tests ([#2345](https://github.com/cloudflare/cloudflare-python/issues/2345)) ([9228d48](https://github.com/cloudflare/cloudflare-python/commit/9228d480c3839e95ad5bfeb70758ce4db9befa74))
* **internal:** updated imports ([#2274](https://github.com/cloudflare/cloudflare-python/issues/2274)) ([352b69d](https://github.com/cloudflare/cloudflare-python/commit/352b69df4352df21f9259eced108f9f93ffcd82b))
* make the `Omit` type public ([#2241](https://github.com/cloudflare/cloudflare-python/issues/2241)) ([4b2bf34](https://github.com/cloudflare/cloudflare-python/commit/4b2bf34d7bd2e0e12b8af49e0347b404c73e44e6))
* rebuild project due to codegen change ([#2134](https://github.com/cloudflare/cloudflare-python/issues/2134)) ([fdc0bb6](https://github.com/cloudflare/cloudflare-python/commit/fdc0bb6474d791e8fc51adf31e1d2fa8997367e9))
* rebuild project due to codegen change ([#2141](https://github.com/cloudflare/cloudflare-python/issues/2141)) ([1914be1](https://github.com/cloudflare/cloudflare-python/commit/1914be19fb8b7a98ebda76a3199520acb48a57f2))
* rebuild project due to codegen change ([#2145](https://github.com/cloudflare/cloudflare-python/issues/2145)) ([6473ee6](https://github.com/cloudflare/cloudflare-python/commit/6473ee69bc6eeaa8b03084a8b0f80420acf1cbc2))
* rebuild project due to codegen change ([#2165](https://github.com/cloudflare/cloudflare-python/issues/2165)) ([877e8c2](https://github.com/cloudflare/cloudflare-python/commit/877e8c2484c620c3f2b9ac70e26732ef7fcb9afa))
* rebuild project due to codegen change ([#2174](https://github.com/cloudflare/cloudflare-python/issues/2174)) ([dbebda3](https://github.com/cloudflare/cloudflare-python/commit/dbebda3f4635aed4452e12ff11ea3af2c89f33f2))
* remove now unused `cached-property` dep ([#2208](https://github.com/cloudflare/cloudflare-python/issues/2208)) ([9218b3b](https://github.com/cloudflare/cloudflare-python/commit/9218b3b48b37ee5d40681aa1395382da18d45862))
* small refactors ([#2306](https://github.com/cloudflare/cloudflare-python/issues/2306)) ([8edd6d6](https://github.com/cloudflare/cloudflare-python/commit/8edd6d6cbd12b34c420ef2e8b8f2db87390ceb50))
* switch to TypeAliasType for request tracer ([332f48d](https://github.com/cloudflare/cloudflare-python/commit/332f48d846b2af88a4133e71248ee0d69f5d68b1))
* updates ([#2260](https://github.com/cloudflare/cloudflare-python/issues/2260)) ([d2f86b6](https://github.com/cloudflare/cloudflare-python/commit/d2f86b69e9268d2151638115b3fdbc3af3094eb9))
* updates ([#2352](https://github.com/cloudflare/cloudflare-python/issues/2352)) ([b241f5b](https://github.com/cloudflare/cloudflare-python/commit/b241f5b4f5b5607462169164a376bc66c368775b))
* use TypeAliasType for Pydantic v2 only ([da884ff](https://github.com/cloudflare/cloudflare-python/commit/da884ff78bc24160254501c427d5fac838f0aafc))
* workaround circular import error ([#2210](https://github.com/cloudflare/cloudflare-python/issues/2210)) ([eb4ca16](https://github.com/cloudflare/cloudflare-python/commit/eb4ca167049be8517da3a422ca80696733550116))


### Documentation

* **api.md:** fix return type annotations ([#2215](https://github.com/cloudflare/cloudflare-python/issues/2215)) ([ce08157](https://github.com/cloudflare/cloudflare-python/commit/ce08157eefb2cee486cee2e4e0551e849daca7bf))
* fix typos ([#2336](https://github.com/cloudflare/cloudflare-python/issues/2336)) ([5a0030a](https://github.com/cloudflare/cloudflare-python/commit/5a0030a63d92763c38338682b6fc91ea4ac5a381))
* **readme:** example snippet for client context manager ([#2280](https://github.com/cloudflare/cloudflare-python/issues/2280)) ([54e1a34](https://github.com/cloudflare/cloudflare-python/commit/54e1a34f48a56f8403e7bd55722a2023894d91a1))
* **readme:** fix http client proxies example ([#2252](https://github.com/cloudflare/cloudflare-python/issues/2252)) ([3f9fd35](https://github.com/cloudflare/cloudflare-python/commit/3f9fd35d891c13d409dca89c1d640d73db0a3b01))

## 3.1.0 (2024-07-16)

Full Changelog: [v3.0.1...v3.1.0](https://github.com/cloudflare/cloudflare-python/compare/v3.0.1...v3.1.0)

### Features

* **api:** add hash to url_scanner ([28c06a7](https://github.com/cloudflare/cloudflare-python/commit/28c06a7fd33c143e5da9b368b70262677d8c5fb4))
* **api:** OpenAPI spec update via Stainless API ([f0c26a0](https://github.com/cloudflare/cloudflare-python/commit/f0c26a0b5378ab1e6fb945f9a6cec077d75d8542))
* **api:** OpenAPI spec update via Stainless API ([7850e20](https://github.com/cloudflare/cloudflare-python/commit/7850e2040cc1268e175e5ba99385178fa4af153b))
* **api:** OpenAPI spec update via Stainless API ([e91b45b](https://github.com/cloudflare/cloudflare-python/commit/e91b45b7f35070dfbb431b7090fb5bd3b23cf6ff))
* **api:** OpenAPI spec update via Stainless API ([a2433f4](https://github.com/cloudflare/cloudflare-python/commit/a2433f41c70667e2029dc46fa437fc88634a5ed8))
* **api:** OpenAPI spec update via Stainless API ([598836d](https://github.com/cloudflare/cloudflare-python/commit/598836dfda80bf10c4ca73b257aeb977eb08bc34))
* **api:** OpenAPI spec update via Stainless API ([512203e](https://github.com/cloudflare/cloudflare-python/commit/512203e85899be0c4ccc8190541335079b2bdca2))
* **api:** OpenAPI spec update via Stainless API ([cf3b8d9](https://github.com/cloudflare/cloudflare-python/commit/cf3b8d925d286f7c34aeb01e93c42eb7eabcbe57))
* **api:** OpenAPI spec update via Stainless API ([cf6bd06](https://github.com/cloudflare/cloudflare-python/commit/cf6bd06c4cf2d58b4ac796653f8dd75390ea068c))
* **api:** OpenAPI spec update via Stainless API ([ccaeebb](https://github.com/cloudflare/cloudflare-python/commit/ccaeebb547d93eb510b712ef69e34bbd65f5b337))
* **api:** OpenAPI spec update via Stainless API ([4346909](https://github.com/cloudflare/cloudflare-python/commit/434690974d3bdaaa34565ba7a26bfe750d16cb9b))
* **api:** OpenAPI spec update via Stainless API ([20e4aff](https://github.com/cloudflare/cloudflare-python/commit/20e4aff929e766d279507d97489f5059d5d2b770))
* **api:** OpenAPI spec update via Stainless API ([9c895b4](https://github.com/cloudflare/cloudflare-python/commit/9c895b4f42765ea9cc36239c55a3cc3cb59ceac4))
* **api:** OpenAPI spec update via Stainless API ([90c3186](https://github.com/cloudflare/cloudflare-python/commit/90c31867607cacc0df92c7522cb87ab0cb1cff5f))
* **api:** OpenAPI spec update via Stainless API ([25951ee](https://github.com/cloudflare/cloudflare-python/commit/25951eeb48ae88ce35f9f86116d3cbacc45bc1b2))
* **api:** OpenAPI spec update via Stainless API ([ca2bde2](https://github.com/cloudflare/cloudflare-python/commit/ca2bde239b915b466b12771884e89b280dd3065a))
* **api:** OpenAPI spec update via Stainless API ([c2e0647](https://github.com/cloudflare/cloudflare-python/commit/c2e0647bafd5baa13fdb71f379978e59d38aabbf))
* **api:** OpenAPI spec update via Stainless API ([74cd67c](https://github.com/cloudflare/cloudflare-python/commit/74cd67c1d52e37daae3c56d32c93a3a4de6365d0))
* **api:** OpenAPI spec update via Stainless API ([83cd3fd](https://github.com/cloudflare/cloudflare-python/commit/83cd3fdb839de792fe43191b6f5ff9dfff28bd0e))
* **api:** OpenAPI spec update via Stainless API ([86075bb](https://github.com/cloudflare/cloudflare-python/commit/86075bbe47a78093139791c627604aa58772c1a1))
* **api:** OpenAPI spec update via Stainless API ([7b4ad6e](https://github.com/cloudflare/cloudflare-python/commit/7b4ad6eb4aaba4f17d146dd848f67d9dcdcba159))
* **api:** OpenAPI spec update via Stainless API ([11cfe41](https://github.com/cloudflare/cloudflare-python/commit/11cfe41b8e80ae2405fa01ab1d7dd1893f2cbb2c))
* **api:** OpenAPI spec update via Stainless API ([c3abf89](https://github.com/cloudflare/cloudflare-python/commit/c3abf890c1575e305cb0bfb8db5573f372460526))
* **api:** OpenAPI spec update via Stainless API ([1729a2c](https://github.com/cloudflare/cloudflare-python/commit/1729a2cdd4171289500c8c335196177e3cd0dcff))
* **api:** OpenAPI spec update via Stainless API ([2516664](https://github.com/cloudflare/cloudflare-python/commit/25166648100df6ea94d8d7c5ccdddf3354870599))
* **api:** OpenAPI spec update via Stainless API ([2dce4af](https://github.com/cloudflare/cloudflare-python/commit/2dce4afe424da4476ba095c6d8ae93dc88377b5a))
* **api:** OpenAPI spec update via Stainless API ([c08fb0d](https://github.com/cloudflare/cloudflare-python/commit/c08fb0db23befef2db80f531c8a12d2f607cb562))
* **api:** OpenAPI spec update via Stainless API ([2fdfcf5](https://github.com/cloudflare/cloudflare-python/commit/2fdfcf5572dfb167a5292f6dc15ed0eb28ff941a))
* **api:** OpenAPI spec update via Stainless API ([c94a743](https://github.com/cloudflare/cloudflare-python/commit/c94a7430a205e7d855a63b20b94728f46a97942b))
* **api:** OpenAPI spec update via Stainless API ([87d6d49](https://github.com/cloudflare/cloudflare-python/commit/87d6d49d65697be7bfb046a3b26f4e765af3e463))
* **api:** OpenAPI spec update via Stainless API ([7fcc030](https://github.com/cloudflare/cloudflare-python/commit/7fcc030e0b825047f3e9d230b686489e1dd144b0))
* **api:** OpenAPI spec update via Stainless API ([64a4acd](https://github.com/cloudflare/cloudflare-python/commit/64a4acd3f11453eaf7bd817324f32410c7e2eefc))
* **api:** OpenAPI spec update via Stainless API ([8607159](https://github.com/cloudflare/cloudflare-python/commit/86071592bef075f2d0934fb87d009a948297fa38))
* **api:** OpenAPI spec update via Stainless API ([e75f499](https://github.com/cloudflare/cloudflare-python/commit/e75f49950ef8916ae747d51f8811f3e0a4b2a35a))
* **api:** OpenAPI spec update via Stainless API ([8e5a9db](https://github.com/cloudflare/cloudflare-python/commit/8e5a9db1035e89e25e96023a9a37c673c9f83020))
* **api:** OpenAPI spec update via Stainless API ([53f952b](https://github.com/cloudflare/cloudflare-python/commit/53f952b0cacf7f2fb3bb07ef3c2244774058f90b))
* **api:** OpenAPI spec update via Stainless API ([9aae738](https://github.com/cloudflare/cloudflare-python/commit/9aae738690c7f728835e2a883f7cd485582bc0c6))
* **api:** OpenAPI spec update via Stainless API ([17f284a](https://github.com/cloudflare/cloudflare-python/commit/17f284ac3d485d7e5849225f2a8d03bb951c94e2))
* **api:** OpenAPI spec update via Stainless API ([1238133](https://github.com/cloudflare/cloudflare-python/commit/12381332af5e19131244ec7de5497afb29925a2c))
* **api:** OpenAPI spec update via Stainless API ([b80c95a](https://github.com/cloudflare/cloudflare-python/commit/b80c95a5acf45b0a74fdfb079d5b4b2ba29f4889))
* **api:** OpenAPI spec update via Stainless API ([1cba5a7](https://github.com/cloudflare/cloudflare-python/commit/1cba5a7c0dc808b4c9159441fb8cc92aa2bcbfb4))
* **api:** OpenAPI spec update via Stainless API ([852b7dc](https://github.com/cloudflare/cloudflare-python/commit/852b7dc358f64d43b4f582c1bdb419982297d381))
* **api:** OpenAPI spec update via Stainless API ([cf7cc16](https://github.com/cloudflare/cloudflare-python/commit/cf7cc163606391bd6f31a63fba6b9a35886e3655))
* **api:** OpenAPI spec update via Stainless API ([009cfad](https://github.com/cloudflare/cloudflare-python/commit/009cfadeaadda6369a5a54b411ad49eb1c8080e6))
* **api:** OpenAPI spec update via Stainless API ([cfa4415](https://github.com/cloudflare/cloudflare-python/commit/cfa44153bb98e1d5de4f6c5b40e829393dcc0fee))
* **api:** OpenAPI spec update via Stainless API ([c174dc7](https://github.com/cloudflare/cloudflare-python/commit/c174dc7973c277aa6311f8abf57c82029171b05a))
* **api:** OpenAPI spec update via Stainless API ([89d49a9](https://github.com/cloudflare/cloudflare-python/commit/89d49a90268b05872114ca2e5d36b57478033aae))
* **api:** OpenAPI spec update via Stainless API ([f60b165](https://github.com/cloudflare/cloudflare-python/commit/f60b1656d2761b02fe3c83ee06b055ec37a2bb28))
* **api:** OpenAPI spec update via Stainless API ([93bdfad](https://github.com/cloudflare/cloudflare-python/commit/93bdfad87e3d6384d300305293eb2a2338c2bcb1))
* **api:** OpenAPI spec update via Stainless API ([8110894](https://github.com/cloudflare/cloudflare-python/commit/8110894e0b2ab5cce47c00a6abbb88921deb3836))
* **api:** OpenAPI spec update via Stainless API ([74958bd](https://github.com/cloudflare/cloudflare-python/commit/74958bdef6ca704ccb6a6f526ec6f94013f29240))
* **api:** OpenAPI spec update via Stainless API ([fba0e37](https://github.com/cloudflare/cloudflare-python/commit/fba0e374dce1386b26e218a688de14356e75f6d2))
* **api:** OpenAPI spec update via Stainless API ([23722cc](https://github.com/cloudflare/cloudflare-python/commit/23722cc37209e138c5d791194c336a9f104616f6))
* **api:** OpenAPI spec update via Stainless API ([8236e8b](https://github.com/cloudflare/cloudflare-python/commit/8236e8bf6764880e4347bc855d5e26ce1b506f63))
* **api:** OpenAPI spec update via Stainless API ([5cf1dde](https://github.com/cloudflare/cloudflare-python/commit/5cf1ddeaa0181abab3c87e5d5bf19d92232c065b))
* **api:** OpenAPI spec update via Stainless API ([a8cad59](https://github.com/cloudflare/cloudflare-python/commit/a8cad592935bbd685e0f504573cf7c8fb191951c))
* **api:** OpenAPI spec update via Stainless API ([6134898](https://github.com/cloudflare/cloudflare-python/commit/6134898fdd4e64d8b2c30122c45fe7e2f2793523))
* **api:** OpenAPI spec update via Stainless API ([d1df920](https://github.com/cloudflare/cloudflare-python/commit/d1df920f4ba8d8e8557acf250995a7f635487fd7))
* **api:** OpenAPI spec update via Stainless API ([03f1cd5](https://github.com/cloudflare/cloudflare-python/commit/03f1cd5d2303dfbfa7460086b8d027063b05aa09))
* **api:** OpenAPI spec update via Stainless API ([6fa0258](https://github.com/cloudflare/cloudflare-python/commit/6fa02583cb95bd6797de771dc7ac82ecd022c75a))
* **api:** OpenAPI spec update via Stainless API ([bacd1bf](https://github.com/cloudflare/cloudflare-python/commit/bacd1bf46e8cf159240a1cd3590163f0858c6151))
* **api:** OpenAPI spec update via Stainless API ([3ada1c7](https://github.com/cloudflare/cloudflare-python/commit/3ada1c7b2e2b51847586471734d036cabaac9837))
* **api:** OpenAPI spec update via Stainless API ([fe70845](https://github.com/cloudflare/cloudflare-python/commit/fe708458268bd1167e770658ccb1a4a1bb5078f8))
* **api:** OpenAPI spec update via Stainless API ([040b023](https://github.com/cloudflare/cloudflare-python/commit/040b023072f9b261933e0ec719fe540def306324))
* **api:** OpenAPI spec update via Stainless API ([7e83029](https://github.com/cloudflare/cloudflare-python/commit/7e830293c537f6732dae17e45738061f705749cf))
* **api:** OpenAPI spec update via Stainless API ([c5a2737](https://github.com/cloudflare/cloudflare-python/commit/c5a273734ac08b4144c3f3cf6491f8241e4ac4ba))
* **api:** OpenAPI spec update via Stainless API ([2eb03dd](https://github.com/cloudflare/cloudflare-python/commit/2eb03dd982a840ccfbc411f4074b592ed453455d))
* **api:** OpenAPI spec update via Stainless API ([0ce4b26](https://github.com/cloudflare/cloudflare-python/commit/0ce4b26ad021bef18defee002e53c9a6772d44b1))
* **api:** OpenAPI spec update via Stainless API ([d91fe49](https://github.com/cloudflare/cloudflare-python/commit/d91fe49512b9fbaef063537ac83e046abdab9321))
* **api:** OpenAPI spec update via Stainless API ([6995660](https://github.com/cloudflare/cloudflare-python/commit/69956609dd8e4d3b49f12d26f281732d094da463))
* **api:** OpenAPI spec update via Stainless API ([3a7046c](https://github.com/cloudflare/cloudflare-python/commit/3a7046c27a857c08af086cc6decd77e16e5b728d))
* **api:** OpenAPI spec update via Stainless API ([67e6f18](https://github.com/cloudflare/cloudflare-python/commit/67e6f18c0d39967f2dfb019c8d4304efffad9da3))
* **api:** OpenAPI spec update via Stainless API ([04048c5](https://github.com/cloudflare/cloudflare-python/commit/04048c52c00d1c4c1838c67c6fd141adaa5f5d31))
* **api:** OpenAPI spec update via Stainless API ([e9ed855](https://github.com/cloudflare/cloudflare-python/commit/e9ed855708d7d4bd33671b789075a7f762091fa6))
* **api:** OpenAPI spec update via Stainless API ([befbb9c](https://github.com/cloudflare/cloudflare-python/commit/befbb9c64aedc39c185eb7cb360177633f1632f4))
* **api:** OpenAPI spec update via Stainless API ([2294aab](https://github.com/cloudflare/cloudflare-python/commit/2294aabf9704cff988b7f3ae914276a1957e0ee8))
* **api:** OpenAPI spec update via Stainless API ([eaa8e72](https://github.com/cloudflare/cloudflare-python/commit/eaa8e7251d7e8e0ef28440c93e0b9f395e89a208))
* **api:** OpenAPI spec update via Stainless API ([2d1fd82](https://github.com/cloudflare/cloudflare-python/commit/2d1fd82a25085ec8af0f15159219499f3a777512))
* **api:** OpenAPI spec update via Stainless API ([b7bf288](https://github.com/cloudflare/cloudflare-python/commit/b7bf288769f4e9711f109cab5b231cf97ee436b3))
* **api:** OpenAPI spec update via Stainless API ([46698df](https://github.com/cloudflare/cloudflare-python/commit/46698df8041fa91f1d7dc1cf66ee6b34c5e5550d))
* **api:** OpenAPI spec update via Stainless API ([58191cb](https://github.com/cloudflare/cloudflare-python/commit/58191cba252056dc906a63d41bf99388919d9b91))
* **api:** OpenAPI spec update via Stainless API ([e0c241a](https://github.com/cloudflare/cloudflare-python/commit/e0c241ae0c09686f564fae01f23f03fbeb091ae0))
* **api:** OpenAPI spec update via Stainless API ([5baa2fc](https://github.com/cloudflare/cloudflare-python/commit/5baa2fc8fd2c2c433389e78d59d5b0904ee92652))
* **api:** OpenAPI spec update via Stainless API ([80601e2](https://github.com/cloudflare/cloudflare-python/commit/80601e266d77d18e058e0b251bf24eb8139d73e1))
* **api:** OpenAPI spec update via Stainless API ([68138db](https://github.com/cloudflare/cloudflare-python/commit/68138db1b04b75f831ceb188ebe3e91e805c6615))
* **api:** OpenAPI spec update via Stainless API ([25ddd22](https://github.com/cloudflare/cloudflare-python/commit/25ddd22e8ebc516a280afd656bea3338de60b92c))
* **api:** OpenAPI spec update via Stainless API ([06a3d17](https://github.com/cloudflare/cloudflare-python/commit/06a3d17164bbb3bbde5f6c34fe50a9c1f6487c46))
* **api:** OpenAPI spec update via Stainless API ([ec24a52](https://github.com/cloudflare/cloudflare-python/commit/ec24a52f7f0dc3f0eea7ae905dcffa0aada85366))
* **api:** OpenAPI spec update via Stainless API ([15aabc4](https://github.com/cloudflare/cloudflare-python/commit/15aabc46d6cdce0e93ef9a52ed8acb644a1a21b4))
* **api:** OpenAPI spec update via Stainless API ([c723bde](https://github.com/cloudflare/cloudflare-python/commit/c723bde8ca43b8c64a78700ffafd208d12ac5967))
* **api:** OpenAPI spec update via Stainless API ([d8f38c6](https://github.com/cloudflare/cloudflare-python/commit/d8f38c68efbc4b1cf8b9f80e81f32adf971ab56b))
* **api:** OpenAPI spec update via Stainless API ([915c1d7](https://github.com/cloudflare/cloudflare-python/commit/915c1d761dde3485d3aca5f4b3ddb530a15a25ee))
* **api:** OpenAPI spec update via Stainless API ([2842572](https://github.com/cloudflare/cloudflare-python/commit/284257253d7f203f4483c1a4e555879e92c77751))
* **api:** OpenAPI spec update via Stainless API ([da4b888](https://github.com/cloudflare/cloudflare-python/commit/da4b88885af11c8cdaa24f6df47f62474af6472b))
* **api:** OpenAPI spec update via Stainless API ([cd05b30](https://github.com/cloudflare/cloudflare-python/commit/cd05b30c88c7c4950159a0d1c35ea41787e89b8b))
* **api:** OpenAPI spec update via Stainless API ([0c67313](https://github.com/cloudflare/cloudflare-python/commit/0c67313053090532785b8df4be37150d586ef25e))
* **api:** OpenAPI spec update via Stainless API ([2c0ff7d](https://github.com/cloudflare/cloudflare-python/commit/2c0ff7dee26669a155639a3cc9b68de1e6592ddb))
* **api:** OpenAPI spec update via Stainless API ([61f2012](https://github.com/cloudflare/cloudflare-python/commit/61f20128d4257abc0216c14cc39781116addeaac))
* **api:** OpenAPI spec update via Stainless API ([a72ac5b](https://github.com/cloudflare/cloudflare-python/commit/a72ac5b5a6fbbdb1a2345f6199a68755fa1f87fc))
* **api:** OpenAPI spec update via Stainless API ([f4ca9d1](https://github.com/cloudflare/cloudflare-python/commit/f4ca9d12410b0fba30b69bbbba811ba60b9967e7))
* **api:** OpenAPI spec update via Stainless API ([2bad5b9](https://github.com/cloudflare/cloudflare-python/commit/2bad5b93a901a1ee89b35891e05d7bbf05d1589e))
* **api:** OpenAPI spec update via Stainless API ([5825940](https://github.com/cloudflare/cloudflare-python/commit/582594017ebd9426b7d7c64e258bff1835ead53c))
* **api:** OpenAPI spec update via Stainless API ([9bc3a45](https://github.com/cloudflare/cloudflare-python/commit/9bc3a4555aabcf97d43435d75f355de45e96e168))
* **api:** OpenAPI spec update via Stainless API ([0575db6](https://github.com/cloudflare/cloudflare-python/commit/0575db6f08ac4c85283eedd75d1038e09e084e59))
* **api:** OpenAPI spec update via Stainless API ([81164f1](https://github.com/cloudflare/cloudflare-python/commit/81164f1641408ec586c6f93b01b72702a4288f11))
* **api:** OpenAPI spec update via Stainless API ([82449b1](https://github.com/cloudflare/cloudflare-python/commit/82449b15512f4926d4c125fdfeaf48829cf0ba3f))
* **api:** OpenAPI spec update via Stainless API ([d56dc7a](https://github.com/cloudflare/cloudflare-python/commit/d56dc7a474b8e2ae1d475bbfecb84d0f613afdd4))
* **api:** OpenAPI spec update via Stainless API ([ef6f32c](https://github.com/cloudflare/cloudflare-python/commit/ef6f32cf5d3936c61de034445acb08661f2ffdfa))
* **api:** OpenAPI spec update via Stainless API ([e14765e](https://github.com/cloudflare/cloudflare-python/commit/e14765ee80efb3ba48a30152cc11e7ea05957995))
* **api:** OpenAPI spec update via Stainless API ([b37a4a9](https://github.com/cloudflare/cloudflare-python/commit/b37a4a952c5d474c52d80c86e95232c843c8c4ff))
* **api:** OpenAPI spec update via Stainless API ([b4c773e](https://github.com/cloudflare/cloudflare-python/commit/b4c773eca520228865aff15b602889f233db07a3))
* **api:** OpenAPI spec update via Stainless API ([8d53838](https://github.com/cloudflare/cloudflare-python/commit/8d53838110ffb81f9df3a9ff2c077bf40bce3803))
* **api:** OpenAPI spec update via Stainless API ([a9193f3](https://github.com/cloudflare/cloudflare-python/commit/a9193f3efd37c3ba952f5fc1bd9716109a2f6038))
* **api:** OpenAPI spec update via Stainless API ([114bb6b](https://github.com/cloudflare/cloudflare-python/commit/114bb6b322e7fdd0481be424dea91fa9f13c1221))
* **api:** OpenAPI spec update via Stainless API ([b39b42a](https://github.com/cloudflare/cloudflare-python/commit/b39b42a37f4e218c0c5b82cb99ef848e77d50972))
* **api:** OpenAPI spec update via Stainless API ([070918f](https://github.com/cloudflare/cloudflare-python/commit/070918f0d2abab1766b0d0a0b12cc3a2f738922f))
* **api:** OpenAPI spec update via Stainless API ([a138322](https://github.com/cloudflare/cloudflare-python/commit/a138322698b7398a94541bf47ef931088a54a63c))
* **api:** OpenAPI spec update via Stainless API ([ed59500](https://github.com/cloudflare/cloudflare-python/commit/ed595005439f2820450795575b37f5a9fafaf1ae))
* **api:** OpenAPI spec update via Stainless API ([15ad935](https://github.com/cloudflare/cloudflare-python/commit/15ad9355e6cb8a6171954a4c3660dc45bbde134d))
* **api:** OpenAPI spec update via Stainless API ([15ef09d](https://github.com/cloudflare/cloudflare-python/commit/15ef09d211715e102a7230463291f842c86c455d))
* **api:** OpenAPI spec update via Stainless API ([647cd3e](https://github.com/cloudflare/cloudflare-python/commit/647cd3ebbcb92abd2bd19a3c845d9ad3f1da86b2))
* **api:** OpenAPI spec update via Stainless API ([65df83b](https://github.com/cloudflare/cloudflare-python/commit/65df83ba6d8e81fb1c8285548952ec522a76fbfb))
* **api:** OpenAPI spec update via Stainless API ([bb11a58](https://github.com/cloudflare/cloudflare-python/commit/bb11a58e22404b7901bf03be2c0abeb78d15ddd3))
* **api:** OpenAPI spec update via Stainless API ([0354780](https://github.com/cloudflare/cloudflare-python/commit/03547804fcf6ef2ec07093dbcadf81be21db528e))
* **api:** OpenAPI spec update via Stainless API ([8116c69](https://github.com/cloudflare/cloudflare-python/commit/8116c69364aefac196fc53103868d3830dc3ee74))
* **api:** OpenAPI spec update via Stainless API ([f81ecdd](https://github.com/cloudflare/cloudflare-python/commit/f81ecdddbe0e69bc001dde77b5766a6d84ec337a))
* **api:** OpenAPI spec update via Stainless API ([da7d675](https://github.com/cloudflare/cloudflare-python/commit/da7d67586ad2cc617d3f2e67f0e68e6669571330))
* **api:** OpenAPI spec update via Stainless API ([4a1eec8](https://github.com/cloudflare/cloudflare-python/commit/4a1eec886c9d1117dda13769dc34450101aaef79))
* **api:** OpenAPI spec update via Stainless API ([bb2a07e](https://github.com/cloudflare/cloudflare-python/commit/bb2a07e35bb62f7778af00a539c45b100250b9ab))
* **api:** OpenAPI spec update via Stainless API ([b8411a9](https://github.com/cloudflare/cloudflare-python/commit/b8411a93631256d3e60260fb1d085b5a2fc61059))
* **api:** OpenAPI spec update via Stainless API ([f4d0dc7](https://github.com/cloudflare/cloudflare-python/commit/f4d0dc713833de606438f5b991c5217919c8858c))
* **api:** OpenAPI spec update via Stainless API ([491a775](https://github.com/cloudflare/cloudflare-python/commit/491a77520bc9c998b2ebf235fcef1d493259bfbd))
* **api:** OpenAPI spec update via Stainless API ([dced7fc](https://github.com/cloudflare/cloudflare-python/commit/dced7fcf3365bff044541ba43d2d1909f3093483))
* **api:** OpenAPI spec update via Stainless API ([6a16a58](https://github.com/cloudflare/cloudflare-python/commit/6a16a5856041fc52cad561b36c6757a5fb229b60))
* **api:** OpenAPI spec update via Stainless API ([e3a3b62](https://github.com/cloudflare/cloudflare-python/commit/e3a3b6208066f7b58700c4007300a92d337e744d))
* **api:** OpenAPI spec update via Stainless API ([aaa21da](https://github.com/cloudflare/cloudflare-python/commit/aaa21da3219f12a4be884547b5ab81a2fd1bfbac))
* **api:** OpenAPI spec update via Stainless API ([d5bb6f8](https://github.com/cloudflare/cloudflare-python/commit/d5bb6f83628aabfcd1db493fcc6eb76e22de5f68))
* **api:** OpenAPI spec update via Stainless API ([9de375b](https://github.com/cloudflare/cloudflare-python/commit/9de375beef2488972cacd318bfd27a49f3973e02))
* **api:** OpenAPI spec update via Stainless API ([1865527](https://github.com/cloudflare/cloudflare-python/commit/18655278398f9763c94a71cdfe9313bc6b0a5abc))
* **api:** OpenAPI spec update via Stainless API ([688c4f0](https://github.com/cloudflare/cloudflare-python/commit/688c4f037826f4300d8be2c7a770daa33bfdd2f4))
* **api:** OpenAPI spec update via Stainless API ([8176af1](https://github.com/cloudflare/cloudflare-python/commit/8176af1d6cde5c1cde27a48f135cdd3d91f955d2))
* **api:** OpenAPI spec update via Stainless API ([6e6f0e3](https://github.com/cloudflare/cloudflare-python/commit/6e6f0e325b4234ff4b84f86f6a2af2c9a7727b31))
* **api:** OpenAPI spec update via Stainless API ([b4e9e71](https://github.com/cloudflare/cloudflare-python/commit/b4e9e71ad85e18a3aacdcd1afdfa481ce63fad20))
* **api:** OpenAPI spec update via Stainless API ([bfd6950](https://github.com/cloudflare/cloudflare-python/commit/bfd6950cfc776a23d60f7bca40667b41bf235e2b))
* **api:** OpenAPI spec update via Stainless API ([c32f164](https://github.com/cloudflare/cloudflare-python/commit/c32f16418b56b29a1a21896930423b0a9de31e89))
* **api:** OpenAPI spec update via Stainless API ([ff6a875](https://github.com/cloudflare/cloudflare-python/commit/ff6a8754280633d21d15f55861adc4cea3d8708c))
* **api:** OpenAPI spec update via Stainless API ([8b94b8d](https://github.com/cloudflare/cloudflare-python/commit/8b94b8dd763f1c4688ad27e6a36c138e6cf27052))
* **api:** OpenAPI spec update via Stainless API ([4f48f34](https://github.com/cloudflare/cloudflare-python/commit/4f48f341129c396bdc50dafe7bc6781f6b077877))
* **api:** OpenAPI spec update via Stainless API ([32a6d2d](https://github.com/cloudflare/cloudflare-python/commit/32a6d2dcd9e3381c3d3e0c345e377f82a46f5352))
* **api:** OpenAPI spec update via Stainless API ([3339305](https://github.com/cloudflare/cloudflare-python/commit/33393052922c358ff090b879c254539d6479f9b7))
* **api:** OpenAPI spec update via Stainless API ([e7ece70](https://github.com/cloudflare/cloudflare-python/commit/e7ece7099ae716de17b421d5b9905fe52b19dc80))
* **api:** OpenAPI spec update via Stainless API ([f621e07](https://github.com/cloudflare/cloudflare-python/commit/f621e070f2e3ad28b0770aebd595ff65ad445089))
* **api:** OpenAPI spec update via Stainless API ([c4ec251](https://github.com/cloudflare/cloudflare-python/commit/c4ec2518e7031bc83aa21508f647f104424da4ce))
* **api:** OpenAPI spec update via Stainless API ([f3d27bd](https://github.com/cloudflare/cloudflare-python/commit/f3d27bd774f90ae72b41547f7db2487ada600973))
* **api:** OpenAPI spec update via Stainless API ([398428c](https://github.com/cloudflare/cloudflare-python/commit/398428cde69f0953309c5142d56949cc55b5f3a1))
* **api:** OpenAPI spec update via Stainless API ([cf5b13e](https://github.com/cloudflare/cloudflare-python/commit/cf5b13e5271c63012a21520dc168ed64a1696225))
* **api:** OpenAPI spec update via Stainless API ([9e8d867](https://github.com/cloudflare/cloudflare-python/commit/9e8d867e3e9c4043366b0934900b96d63aedd83a))
* **api:** OpenAPI spec update via Stainless API ([2ebf3ae](https://github.com/cloudflare/cloudflare-python/commit/2ebf3aedd935784cbd7463980ce8b19400136d14))
* **api:** OpenAPI spec update via Stainless API ([be954f1](https://github.com/cloudflare/cloudflare-python/commit/be954f1f8df7965f71180d994464286455dff31e))
* **api:** OpenAPI spec update via Stainless API ([209d91d](https://github.com/cloudflare/cloudflare-python/commit/209d91db43837a3bc759fa6ba0f6ad03e7bd1c22))
* **api:** OpenAPI spec update via Stainless API ([0648b00](https://github.com/cloudflare/cloudflare-python/commit/0648b00bc8893394882a6198a86f2775aeffa265))
* **api:** OpenAPI spec update via Stainless API ([8728546](https://github.com/cloudflare/cloudflare-python/commit/87285467021bc607827c284359a09900592417ec))
* **api:** OpenAPI spec update via Stainless API ([d086f8e](https://github.com/cloudflare/cloudflare-python/commit/d086f8e4065dedb7117027d5d1dab45b08d8b83f))
* **api:** OpenAPI spec update via Stainless API ([b4ccd6a](https://github.com/cloudflare/cloudflare-python/commit/b4ccd6ae626bd333ba9a29476c54f2c49f5871c8))
* **api:** OpenAPI spec update via Stainless API ([b3aea3b](https://github.com/cloudflare/cloudflare-python/commit/b3aea3b33e283f9bfc69f15f583d3ca91f9c1c16))
* **api:** OpenAPI spec update via Stainless API ([22b306f](https://github.com/cloudflare/cloudflare-python/commit/22b306f9f32baeb01fc591bab5e7eb055b8f7866))
* **api:** OpenAPI spec update via Stainless API ([6474698](https://github.com/cloudflare/cloudflare-python/commit/64746987f3b1d510fdb01d0224a06d22c90de7fb))
* **api:** OpenAPI spec update via Stainless API ([2adff4f](https://github.com/cloudflare/cloudflare-python/commit/2adff4fa8c4a1d2d16f79b4942344cdf0bb14365))
* **api:** OpenAPI spec update via Stainless API ([6599b89](https://github.com/cloudflare/cloudflare-python/commit/6599b894084c7049ad8bd2990c32e5ba6064d896))
* **api:** OpenAPI spec update via Stainless API ([ca8df49](https://github.com/cloudflare/cloudflare-python/commit/ca8df49cac11b03f631243f2b5bc61033260d72b))
* **api:** OpenAPI spec update via Stainless API ([811809e](https://github.com/cloudflare/cloudflare-python/commit/811809ea7819adb8ac0d7193d8381804b7414780))
* **api:** OpenAPI spec update via Stainless API ([5417100](https://github.com/cloudflare/cloudflare-python/commit/541710005f476704c47c3521d248003fc9779029))
* **api:** OpenAPI spec update via Stainless API ([b8641ba](https://github.com/cloudflare/cloudflare-python/commit/b8641babb0bdfe6fe7a95a9e483dfd92c44ec77f))
* **api:** OpenAPI spec update via Stainless API ([85ea74c](https://github.com/cloudflare/cloudflare-python/commit/85ea74c4a37b5194290c8209516a362b59750cb4))
* **api:** OpenAPI spec update via Stainless API ([3f6b017](https://github.com/cloudflare/cloudflare-python/commit/3f6b0175cfdcdc991232c1a42361ef7d2873a7d4))
* **api:** OpenAPI spec update via Stainless API ([99bcb73](https://github.com/cloudflare/cloudflare-python/commit/99bcb73398dfc64dfa6f5983de458835156e2b92))
* **api:** OpenAPI spec update via Stainless API ([98d6d68](https://github.com/cloudflare/cloudflare-python/commit/98d6d681f0ad9668ce3fdedd534fbf1ba8f8507d))
* **api:** OpenAPI spec update via Stainless API ([878b526](https://github.com/cloudflare/cloudflare-python/commit/878b526a9d376b2a3fceaefc7223388436f8c31c))
* **api:** OpenAPI spec update via Stainless API ([52fcb9b](https://github.com/cloudflare/cloudflare-python/commit/52fcb9bf6988bd59bed933efd942ac8a35825fb9))
* **api:** OpenAPI spec update via Stainless API ([24610ee](https://github.com/cloudflare/cloudflare-python/commit/24610ee1243535917235fe9ba04c3e80580c1c1c))
* **api:** OpenAPI spec update via Stainless API ([1de091b](https://github.com/cloudflare/cloudflare-python/commit/1de091bc1ba4baf0e2bea21d0f2222a89c4edf69))
* **api:** OpenAPI spec update via Stainless API ([a1855ad](https://github.com/cloudflare/cloudflare-python/commit/a1855ad6ee34f84f89450f911184b6f7eed4413d))
* **api:** OpenAPI spec update via Stainless API ([c540a6b](https://github.com/cloudflare/cloudflare-python/commit/c540a6bc15c3853b7c24cf7ab0b76442ccdbe2b5))
* **api:** OpenAPI spec update via Stainless API ([46fe427](https://github.com/cloudflare/cloudflare-python/commit/46fe427595b0c1580dfe6918782883cb8aa60007))
* **api:** OpenAPI spec update via Stainless API ([6b898d6](https://github.com/cloudflare/cloudflare-python/commit/6b898d6f100b09f5f2366aa80ef9aba6d908f916))
* **api:** OpenAPI spec update via Stainless API ([2a1cb4b](https://github.com/cloudflare/cloudflare-python/commit/2a1cb4b5eebeeaa93b5001123a694925e76fbd87))
* **api:** OpenAPI spec update via Stainless API ([f44b8d9](https://github.com/cloudflare/cloudflare-python/commit/f44b8d9ac90e52945dccdd5daf59db6d6fa8adc0))
* **api:** OpenAPI spec update via Stainless API ([e8f0de5](https://github.com/cloudflare/cloudflare-python/commit/e8f0de59269f9b97a1b55a70cffeac08b6f8e86f))
* **api:** OpenAPI spec update via Stainless API ([bbc84f8](https://github.com/cloudflare/cloudflare-python/commit/bbc84f8a0376b069b8518941feca9f7fd9d94a66))
* **api:** OpenAPI spec update via Stainless API ([e54a57e](https://github.com/cloudflare/cloudflare-python/commit/e54a57e258d36ed6b1054af8e90637c6aa66be0d))
* **api:** OpenAPI spec update via Stainless API ([96735b7](https://github.com/cloudflare/cloudflare-python/commit/96735b72824d5e8e23c4806bed46dde469caa036))
* **api:** OpenAPI spec update via Stainless API ([bc04ae8](https://github.com/cloudflare/cloudflare-python/commit/bc04ae8b528ec86c035981138e99ea648cfb5290))
* **api:** OpenAPI spec update via Stainless API ([1273d3f](https://github.com/cloudflare/cloudflare-python/commit/1273d3fcc43ab553dc5224195a446a7d9bef6c81))
* **api:** OpenAPI spec update via Stainless API ([291e099](https://github.com/cloudflare/cloudflare-python/commit/291e099c3e37e5db5143c3aae020326a24385de8))
* **api:** OpenAPI spec update via Stainless API ([258cab1](https://github.com/cloudflare/cloudflare-python/commit/258cab107d7116f1dabd7fc7d97e9074a8ab9d90))
* **api:** OpenAPI spec update via Stainless API ([c4770ee](https://github.com/cloudflare/cloudflare-python/commit/c4770ee743c448a7bb8a3dabbc24f6354144d225))
* **api:** OpenAPI spec update via Stainless API ([a511f0e](https://github.com/cloudflare/cloudflare-python/commit/a511f0e2cbb2a61e96f3cb589415fe80a9704434))
* **api:** OpenAPI spec update via Stainless API ([af263ca](https://github.com/cloudflare/cloudflare-python/commit/af263cad7303d31ac949456b5505d0c8b52f09e4))
* **api:** OpenAPI spec update via Stainless API ([d2e2b28](https://github.com/cloudflare/cloudflare-python/commit/d2e2b28b9866b565cd6886de51c1e1dd822a1d01))
* **api:** OpenAPI spec update via Stainless API ([821bb59](https://github.com/cloudflare/cloudflare-python/commit/821bb593a9de0164e50d82333139ae710d5335ea))
* **api:** OpenAPI spec update via Stainless API ([e78475a](https://github.com/cloudflare/cloudflare-python/commit/e78475a10ec7076dc4f2aa17ee022474ae2adf23))
* **api:** OpenAPI spec update via Stainless API ([b6be122](https://github.com/cloudflare/cloudflare-python/commit/b6be1224977894d2e22f15a2351d32ab762c92a8))
* **api:** OpenAPI spec update via Stainless API ([3995ced](https://github.com/cloudflare/cloudflare-python/commit/3995ced50250d1c2064d211d417646b96412dfd0))
* **api:** OpenAPI spec update via Stainless API ([2f1d0e0](https://github.com/cloudflare/cloudflare-python/commit/2f1d0e0668fbb75bf7bc2f8b0b9352a344282a52))
* **api:** OpenAPI spec update via Stainless API ([75500a8](https://github.com/cloudflare/cloudflare-python/commit/75500a82528ea4719f465ea829d5859bd6cd7753))
* **api:** OpenAPI spec update via Stainless API ([8fb0b19](https://github.com/cloudflare/cloudflare-python/commit/8fb0b193fc2229cedddaa58788bc99266e08b2bf))
* **api:** OpenAPI spec update via Stainless API ([522bc46](https://github.com/cloudflare/cloudflare-python/commit/522bc467ebdd2dbcacb8bfce715df6395c9cd8e8))
* **api:** OpenAPI spec update via Stainless API ([8a429e3](https://github.com/cloudflare/cloudflare-python/commit/8a429e35b8473e54ea071bd28394d946069451fc))
* **api:** OpenAPI spec update via Stainless API ([38feb38](https://github.com/cloudflare/cloudflare-python/commit/38feb387f4ae465c94934daf211a0f4ea365653e))
* **api:** OpenAPI spec update via Stainless API ([3c4078f](https://github.com/cloudflare/cloudflare-python/commit/3c4078f9df62341cb4eb203db869e7e14a15a43f))
* **api:** OpenAPI spec update via Stainless API ([60f53e5](https://github.com/cloudflare/cloudflare-python/commit/60f53e5336ccba89198c2b82ed0783b658903f78))
* **api:** OpenAPI spec update via Stainless API ([1282d20](https://github.com/cloudflare/cloudflare-python/commit/1282d2095fc72b2a0d9a89109ad61826229bad92))
* **api:** OpenAPI spec update via Stainless API ([1551969](https://github.com/cloudflare/cloudflare-python/commit/1551969f22447c6c58eb751601e585361585a393))
* **api:** OpenAPI spec update via Stainless API ([a90da01](https://github.com/cloudflare/cloudflare-python/commit/a90da01d76b191ca8db4864f41f1161c6a418ea9))
* **api:** OpenAPI spec update via Stainless API ([17c6455](https://github.com/cloudflare/cloudflare-python/commit/17c6455a40f4ca9030d05229b31d3f72ed9b03f7))
* **api:** OpenAPI spec update via Stainless API ([f7a6ca1](https://github.com/cloudflare/cloudflare-python/commit/f7a6ca119d87ca95d169ea216086a162486e2d58))
* **api:** OpenAPI spec update via Stainless API ([34706fd](https://github.com/cloudflare/cloudflare-python/commit/34706fdbe82f48e7d8465bd7ce0214b87dea5e41))
* **api:** OpenAPI spec update via Stainless API ([9094b4e](https://github.com/cloudflare/cloudflare-python/commit/9094b4e4b237a6b0576810f33fe0067a9f0945b8))
* **api:** OpenAPI spec update via Stainless API ([4a0644f](https://github.com/cloudflare/cloudflare-python/commit/4a0644f309e82a517c9f28f770b13392736fc4b2))
* **api:** OpenAPI spec update via Stainless API ([17c2b78](https://github.com/cloudflare/cloudflare-python/commit/17c2b78eab91e1e0bb5cefcae5108861dc112cec))
* **api:** OpenAPI spec update via Stainless API ([5584fca](https://github.com/cloudflare/cloudflare-python/commit/5584fca47ee8029453960542574421c2bfe1f713))
* **api:** OpenAPI spec update via Stainless API ([6c8b53a](https://github.com/cloudflare/cloudflare-python/commit/6c8b53a499c856886e6eda6db3c1f22e6969e966))
* **api:** OpenAPI spec update via Stainless API ([0dbf0f5](https://github.com/cloudflare/cloudflare-python/commit/0dbf0f5382d744ac2eff3ca183d31ba1e331cd8f))
* **api:** OpenAPI spec update via Stainless API ([6949c20](https://github.com/cloudflare/cloudflare-python/commit/6949c20c1eaf29453ffc04182c116f58918ac01d))
* **api:** OpenAPI spec update via Stainless API ([eba86e8](https://github.com/cloudflare/cloudflare-python/commit/eba86e853d1dae984993f2538d3dac1650390dae))
* **api:** OpenAPI spec update via Stainless API ([f43166b](https://github.com/cloudflare/cloudflare-python/commit/f43166b9914feba22ea46f44f9d12900992c4798))
* **api:** OpenAPI spec update via Stainless API ([ee81fba](https://github.com/cloudflare/cloudflare-python/commit/ee81fba8a8ca57e53dda82d3bfdb4492707e4ba6))
* **api:** OpenAPI spec update via Stainless API ([a897b66](https://github.com/cloudflare/cloudflare-python/commit/a897b665cfbbd37d57e62eaa791d2a91e8a45559))
* **api:** OpenAPI spec update via Stainless API ([ffc17e9](https://github.com/cloudflare/cloudflare-python/commit/ffc17e958c1c3601f1c70a18021283bf37225948))
* **api:** OpenAPI spec update via Stainless API ([aeaa56c](https://github.com/cloudflare/cloudflare-python/commit/aeaa56cf6fcba32181047a63b209cfb61b8f5a3b))
* **api:** OpenAPI spec update via Stainless API ([64819e5](https://github.com/cloudflare/cloudflare-python/commit/64819e531dd5134571a0b55ed963dfa3d1a9cc77))
* **api:** OpenAPI spec update via Stainless API ([9ec6e88](https://github.com/cloudflare/cloudflare-python/commit/9ec6e8880449858c46ffa8b962d33108aa7ac69d))
* **api:** OpenAPI spec update via Stainless API ([8f24c0d](https://github.com/cloudflare/cloudflare-python/commit/8f24c0d53839d2601d4e1bd52d7617f58086926c))
* **api:** OpenAPI spec update via Stainless API ([9a14329](https://github.com/cloudflare/cloudflare-python/commit/9a143298564b586a3655a15249fb6198c72d29ea))
* **api:** OpenAPI spec update via Stainless API ([6e0e19f](https://github.com/cloudflare/cloudflare-python/commit/6e0e19f4f078d3dd11872cb41177686526f442fb))
* **api:** OpenAPI spec update via Stainless API ([21c0d21](https://github.com/cloudflare/cloudflare-python/commit/21c0d21b766566cdb99a2b260a71f7ee19dd610f))
* **api:** OpenAPI spec update via Stainless API ([d064f1a](https://github.com/cloudflare/cloudflare-python/commit/d064f1a0f41bc13e123b30f96d18450c592cccf5))
* **api:** OpenAPI spec update via Stainless API ([d666576](https://github.com/cloudflare/cloudflare-python/commit/d666576e60ec7a24ceb89aa0280b1c91de1aea03))
* **api:** OpenAPI spec update via Stainless API ([634a302](https://github.com/cloudflare/cloudflare-python/commit/634a302bfc49250984f90381f9e1a4998031cfa4))
* **api:** OpenAPI spec update via Stainless API ([aa12f3c](https://github.com/cloudflare/cloudflare-python/commit/aa12f3c9b2b094e7be72997ebc8dfe103117af4d))
* **api:** OpenAPI spec update via Stainless API ([0559f40](https://github.com/cloudflare/cloudflare-python/commit/0559f4076e51d9f25526c0e1d8394c958930b89d))
* **api:** OpenAPI spec update via Stainless API ([30e1a06](https://github.com/cloudflare/cloudflare-python/commit/30e1a06a3dbd613a1ab782e003729b456f630404))
* **api:** OpenAPI spec update via Stainless API ([741afd2](https://github.com/cloudflare/cloudflare-python/commit/741afd294103d244e6397c85d55214a957c1b406))
* **api:** OpenAPI spec update via Stainless API ([a1b659c](https://github.com/cloudflare/cloudflare-python/commit/a1b659ca93641feef1b21e5ddc470672d55e7b6a))
* **api:** OpenAPI spec update via Stainless API ([1c9534a](https://github.com/cloudflare/cloudflare-python/commit/1c9534a37a227e6c349246f2b93881c245047282))
* **api:** OpenAPI spec update via Stainless API ([213c7f0](https://github.com/cloudflare/cloudflare-python/commit/213c7f0519da8b2f0aa373710644a44850dae529))
* **api:** OpenAPI spec update via Stainless API ([d265388](https://github.com/cloudflare/cloudflare-python/commit/d265388717ce46986b3f3206e03a429ae1913a55))
* **api:** OpenAPI spec update via Stainless API ([8aeb63a](https://github.com/cloudflare/cloudflare-python/commit/8aeb63a65033b430e2f045a404e8b672882e731d))
* **api:** OpenAPI spec update via Stainless API ([2547a2e](https://github.com/cloudflare/cloudflare-python/commit/2547a2e132a6356b92a2699e4730c18130301986))
* **api:** OpenAPI spec update via Stainless API ([f6f6db3](https://github.com/cloudflare/cloudflare-python/commit/f6f6db3d01e4975c0f04885855689545bcc062e0))
* **api:** OpenAPI spec update via Stainless API ([598261d](https://github.com/cloudflare/cloudflare-python/commit/598261d7acb05e138ea288714f071cfb85aafb21))
* **api:** OpenAPI spec update via Stainless API ([17ed0ff](https://github.com/cloudflare/cloudflare-python/commit/17ed0ff86a7946e20422fc4c591ced68543e213d))
* **api:** OpenAPI spec update via Stainless API ([f026881](https://github.com/cloudflare/cloudflare-python/commit/f02688168e9ba3e5f70350e64d08d49dcbaef159))
* **api:** OpenAPI spec update via Stainless API ([#1147](https://github.com/cloudflare/cloudflare-python/issues/1147)) ([de4e348](https://github.com/cloudflare/cloudflare-python/commit/de4e3480493c1a6da37373f8cb06df8dacfd0bfa))
* **api:** OpenAPI spec update via Stainless API ([#1148](https://github.com/cloudflare/cloudflare-python/issues/1148)) ([9026ba1](https://github.com/cloudflare/cloudflare-python/commit/9026ba1317f96ce83986ee633f4587191f3236cb))
* **api:** OpenAPI spec update via Stainless API ([#1149](https://github.com/cloudflare/cloudflare-python/issues/1149)) ([b017f04](https://github.com/cloudflare/cloudflare-python/commit/b017f04e5b811ef32173f45d6b4b3a3f0dd6a81a))
* **api:** OpenAPI spec update via Stainless API ([#1150](https://github.com/cloudflare/cloudflare-python/issues/1150)) ([11218de](https://github.com/cloudflare/cloudflare-python/commit/11218de0b1ae274ce39d864e785f7ddbdd9499b3))
* **api:** OpenAPI spec update via Stainless API ([#1152](https://github.com/cloudflare/cloudflare-python/issues/1152)) ([c2878bd](https://github.com/cloudflare/cloudflare-python/commit/c2878bdb2578de9990d0001f139656221c86e9de))
* **api:** OpenAPI spec update via Stainless API ([#1155](https://github.com/cloudflare/cloudflare-python/issues/1155)) ([7706d48](https://github.com/cloudflare/cloudflare-python/commit/7706d48f3f1382e4a23a55a9e8819a8abb5ed075))
* **api:** OpenAPI spec update via Stainless API ([#1156](https://github.com/cloudflare/cloudflare-python/issues/1156)) ([e71be01](https://github.com/cloudflare/cloudflare-python/commit/e71be01b47386d43e0555d2d029d03690237eca2))
* **api:** OpenAPI spec update via Stainless API ([#1157](https://github.com/cloudflare/cloudflare-python/issues/1157)) ([d73518c](https://github.com/cloudflare/cloudflare-python/commit/d73518c7b75c6624d81971e7d206904d1638f3d8))
* **api:** OpenAPI spec update via Stainless API ([#1158](https://github.com/cloudflare/cloudflare-python/issues/1158)) ([0dff80f](https://github.com/cloudflare/cloudflare-python/commit/0dff80f61429dec8114d4698c46cc946b366bf8d))
* **api:** OpenAPI spec update via Stainless API ([#1160](https://github.com/cloudflare/cloudflare-python/issues/1160)) ([6031ae9](https://github.com/cloudflare/cloudflare-python/commit/6031ae93d9f3aa5468fa245161eee009d27ffcb5))
* **api:** OpenAPI spec update via Stainless API ([#1161](https://github.com/cloudflare/cloudflare-python/issues/1161)) ([079cba5](https://github.com/cloudflare/cloudflare-python/commit/079cba58d11fdb9dfb0e3d48eba51ac6f294c1bd))
* **api:** OpenAPI spec update via Stainless API ([#1162](https://github.com/cloudflare/cloudflare-python/issues/1162)) ([b25c6fc](https://github.com/cloudflare/cloudflare-python/commit/b25c6fc4490f193f833415491a67967b9617675f))
* **api:** OpenAPI spec update via Stainless API ([#1163](https://github.com/cloudflare/cloudflare-python/issues/1163)) ([94c8879](https://github.com/cloudflare/cloudflare-python/commit/94c88793f635b0db08c46a2eedd7952dddd17c92))
* **api:** OpenAPI spec update via Stainless API ([#1164](https://github.com/cloudflare/cloudflare-python/issues/1164)) ([37b2b79](https://github.com/cloudflare/cloudflare-python/commit/37b2b79102d869092b26403633d00459db7d4fd7))
* **api:** OpenAPI spec update via Stainless API ([#1165](https://github.com/cloudflare/cloudflare-python/issues/1165)) ([6503a16](https://github.com/cloudflare/cloudflare-python/commit/6503a1689e3d9e2c47fd375320a7028972ece709))
* **api:** OpenAPI spec update via Stainless API ([#1166](https://github.com/cloudflare/cloudflare-python/issues/1166)) ([3dcb89f](https://github.com/cloudflare/cloudflare-python/commit/3dcb89f67e0b9bbc8e58445fb4964f16761a6655))
* **api:** OpenAPI spec update via Stainless API ([#1167](https://github.com/cloudflare/cloudflare-python/issues/1167)) ([316f72e](https://github.com/cloudflare/cloudflare-python/commit/316f72ed25fb5ac235d10528bed1b3cea884c6c1))
* **api:** OpenAPI spec update via Stainless API ([#1168](https://github.com/cloudflare/cloudflare-python/issues/1168)) ([bce89eb](https://github.com/cloudflare/cloudflare-python/commit/bce89ebcd94cf8f27f1df383bb26fab80ece51df))
* **api:** OpenAPI spec update via Stainless API ([#1170](https://github.com/cloudflare/cloudflare-python/issues/1170)) ([bcbde3c](https://github.com/cloudflare/cloudflare-python/commit/bcbde3c48acc8d07268bb51550b67273bad1b526))
* **api:** OpenAPI spec update via Stainless API ([#1171](https://github.com/cloudflare/cloudflare-python/issues/1171)) ([49a3447](https://github.com/cloudflare/cloudflare-python/commit/49a344776c7654fd3448b241d886b359899820be))
* **api:** OpenAPI spec update via Stainless API ([#1172](https://github.com/cloudflare/cloudflare-python/issues/1172)) ([2e661f0](https://github.com/cloudflare/cloudflare-python/commit/2e661f04b793428a79f6a1950216b152cf605a5b))
* **api:** OpenAPI spec update via Stainless API ([#1173](https://github.com/cloudflare/cloudflare-python/issues/1173)) ([7805fde](https://github.com/cloudflare/cloudflare-python/commit/7805fde9b300a107b619ed44d58cd144575bf556))
* **api:** OpenAPI spec update via Stainless API ([#1174](https://github.com/cloudflare/cloudflare-python/issues/1174)) ([62e392f](https://github.com/cloudflare/cloudflare-python/commit/62e392fc33d1bb8ad29cbe0bd871615f4e2229f5))
* **api:** OpenAPI spec update via Stainless API ([#1175](https://github.com/cloudflare/cloudflare-python/issues/1175)) ([fa52697](https://github.com/cloudflare/cloudflare-python/commit/fa526975d0daedf8bda09bed1678a74a4f6f058b))
* **api:** OpenAPI spec update via Stainless API ([#1176](https://github.com/cloudflare/cloudflare-python/issues/1176)) ([6a321d3](https://github.com/cloudflare/cloudflare-python/commit/6a321d34b825d9217d847be1ea56cf611defe111))
* **api:** OpenAPI spec update via Stainless API ([#1177](https://github.com/cloudflare/cloudflare-python/issues/1177)) ([736ef7d](https://github.com/cloudflare/cloudflare-python/commit/736ef7dfbdbaf7c42ced3c702574142b02d006cd))
* **api:** OpenAPI spec update via Stainless API ([#1179](https://github.com/cloudflare/cloudflare-python/issues/1179)) ([502c98c](https://github.com/cloudflare/cloudflare-python/commit/502c98c1a1499d454f98f388e5527540f0712002))
* **api:** OpenAPI spec update via Stainless API ([#1183](https://github.com/cloudflare/cloudflare-python/issues/1183)) ([8fdc3df](https://github.com/cloudflare/cloudflare-python/commit/8fdc3df35e7920199ba257dcda0f804f997758cf))
* **api:** OpenAPI spec update via Stainless API ([#1184](https://github.com/cloudflare/cloudflare-python/issues/1184)) ([bb95823](https://github.com/cloudflare/cloudflare-python/commit/bb958239243ec5bed89615884104cba1df4543e6))
* **api:** OpenAPI spec update via Stainless API ([#1185](https://github.com/cloudflare/cloudflare-python/issues/1185)) ([7ae4e71](https://github.com/cloudflare/cloudflare-python/commit/7ae4e71c470086e80e8cb1d47d9536f20b1c6092))
* **api:** OpenAPI spec update via Stainless API ([#1186](https://github.com/cloudflare/cloudflare-python/issues/1186)) ([84d7b0d](https://github.com/cloudflare/cloudflare-python/commit/84d7b0dc1a0d7ad3eade4ef567167f3cac827496))
* **api:** OpenAPI spec update via Stainless API ([#1187](https://github.com/cloudflare/cloudflare-python/issues/1187)) ([1022f30](https://github.com/cloudflare/cloudflare-python/commit/1022f3066bf2e65457ef9a0d8f969f87a1e20b94))
* **api:** OpenAPI spec update via Stainless API ([#1188](https://github.com/cloudflare/cloudflare-python/issues/1188)) ([90ce238](https://github.com/cloudflare/cloudflare-python/commit/90ce238bfabfc0182f8f8dabf5cbc9ae84a15c91))
* **api:** OpenAPI spec update via Stainless API ([#1190](https://github.com/cloudflare/cloudflare-python/issues/1190)) ([a2955c5](https://github.com/cloudflare/cloudflare-python/commit/a2955c5da1ec6e6a0d6205c6bc33e19040fb98d5))
* **api:** OpenAPI spec update via Stainless API ([#1191](https://github.com/cloudflare/cloudflare-python/issues/1191)) ([d3e0648](https://github.com/cloudflare/cloudflare-python/commit/d3e0648ee12e9cf442de7c58e29cc5bfe5ec8abe))
* **api:** OpenAPI spec update via Stainless API ([#1192](https://github.com/cloudflare/cloudflare-python/issues/1192)) ([8ea5be2](https://github.com/cloudflare/cloudflare-python/commit/8ea5be246f8471bc252df1dd431c45bc428d08b5))
* **api:** OpenAPI spec update via Stainless API ([#1193](https://github.com/cloudflare/cloudflare-python/issues/1193)) ([0bfa95a](https://github.com/cloudflare/cloudflare-python/commit/0bfa95acf64fa8b6682388cad93e04062ffface1))
* **api:** update via SDK Studio ([c309481](https://github.com/cloudflare/cloudflare-python/commit/c309481bf9454776b16a1c6ab666aa73f1a13d7c))
* **api:** update via SDK Studio ([fd61b0d](https://github.com/cloudflare/cloudflare-python/commit/fd61b0dd320d0bd6f93ed03783a739ee0145629b))
* **api:** update via SDK Studio ([6f848ba](https://github.com/cloudflare/cloudflare-python/commit/6f848ba0bea1a6d62115be64580ef67e8bd784b0))
* **api:** update via SDK Studio ([#1146](https://github.com/cloudflare/cloudflare-python/issues/1146)) ([4fc1453](https://github.com/cloudflare/cloudflare-python/commit/4fc14538dc45b58059a84eb89afa4013be4fb0ff))
* **api:** update via SDK Studio ([#1154](https://github.com/cloudflare/cloudflare-python/issues/1154)) ([129fdd8](https://github.com/cloudflare/cloudflare-python/commit/129fdd8333e094f979ec6a2f07517fe5aaff4003))
* **api:** update via SDK Studio ([#1159](https://github.com/cloudflare/cloudflare-python/issues/1159)) ([32214d9](https://github.com/cloudflare/cloudflare-python/commit/32214d9a3c32aa2a5ecad1eb9328dcd8c1343fce))
* **api:** update via SDK Studio ([#1180](https://github.com/cloudflare/cloudflare-python/issues/1180)) ([d0a6c8a](https://github.com/cloudflare/cloudflare-python/commit/d0a6c8a7683be5b2b0110f761ad47f8fb6b7d9fc))
* **api:** update via SDK Studio ([#1181](https://github.com/cloudflare/cloudflare-python/issues/1181)) ([efafb96](https://github.com/cloudflare/cloudflare-python/commit/efafb96456cbf3314ab93dfb3dbf71d554a77eec))
* **api:** update via SDK Studio ([#1182](https://github.com/cloudflare/cloudflare-python/issues/1182)) ([41a8d22](https://github.com/cloudflare/cloudflare-python/commit/41a8d2246f92dcafba6a7f728ed21bdf354cd508))
* **api:** update via SDK Studio ([#1189](https://github.com/cloudflare/cloudflare-python/issues/1189)) ([cf972bb](https://github.com/cloudflare/cloudflare-python/commit/cf972bbbe25203a42bfc9f9b6c80a0aac64a30dc))

## 3.0.1 (2024-06-24)

Full Changelog: [v3.0.0...v3.0.1](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0...v3.0.1)

### Features

* remove `--pre` ([3b05435](https://github.com/cloudflare/cloudflare-python/commit/3b05435cabbdacd555d605dbd67e299d75ef3f95))

## 3.0.0 (2024-06-24)

Full Changelog: [v3.0.0-beta.10...v3.0.0](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.10...v3.0.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([4efa7b1](https://github.com/cloudflare/cloudflare-python/commit/4efa7b1a64dab2ded7acc9d08155867bfaa417ef))
* **api:** OpenAPI spec update via Stainless API ([#1014](https://github.com/cloudflare/cloudflare-python/issues/1014)) ([f9b879a](https://github.com/cloudflare/cloudflare-python/commit/f9b879a727349e6604c3ae88c7949c388d655766))
* **api:** OpenAPI spec update via Stainless API ([#1016](https://github.com/cloudflare/cloudflare-python/issues/1016)) ([b762e85](https://github.com/cloudflare/cloudflare-python/commit/b762e85608f579b5b3a69a8a6ee948857b7f605d))
* **api:** OpenAPI spec update via Stainless API ([#1017](https://github.com/cloudflare/cloudflare-python/issues/1017)) ([7bfbdba](https://github.com/cloudflare/cloudflare-python/commit/7bfbdba867534d51955ded9e009dd501047cf99f))
* **api:** OpenAPI spec update via Stainless API ([#1018](https://github.com/cloudflare/cloudflare-python/issues/1018)) ([038c47e](https://github.com/cloudflare/cloudflare-python/commit/038c47e76305fc244a936093f65031bdd022b4c6))
* **api:** OpenAPI spec update via Stainless API ([#1019](https://github.com/cloudflare/cloudflare-python/issues/1019)) ([9367d59](https://github.com/cloudflare/cloudflare-python/commit/9367d593cef36eef75f464930c6e8d5fa97700d5))
* **api:** OpenAPI spec update via Stainless API ([#1020](https://github.com/cloudflare/cloudflare-python/issues/1020)) ([8e20edf](https://github.com/cloudflare/cloudflare-python/commit/8e20edfc520c31134d110170ff84a927629753dc))
* **api:** OpenAPI spec update via Stainless API ([#1021](https://github.com/cloudflare/cloudflare-python/issues/1021)) ([7d5572a](https://github.com/cloudflare/cloudflare-python/commit/7d5572aee61a0d57a27878bbdea6e753f08d1021))
* **api:** OpenAPI spec update via Stainless API ([#1022](https://github.com/cloudflare/cloudflare-python/issues/1022)) ([c1ed21d](https://github.com/cloudflare/cloudflare-python/commit/c1ed21d227a7d7b543d52dcbcd93a6c3ec0e5e9c))
* **api:** OpenAPI spec update via Stainless API ([#1023](https://github.com/cloudflare/cloudflare-python/issues/1023)) ([caa36b4](https://github.com/cloudflare/cloudflare-python/commit/caa36b444894f9f539595b93d66ed5cecf3defe8))
* **api:** OpenAPI spec update via Stainless API ([#1024](https://github.com/cloudflare/cloudflare-python/issues/1024)) ([7371f0f](https://github.com/cloudflare/cloudflare-python/commit/7371f0fe9cf17803623f77c6ca1e710020dddbb9))
* **api:** OpenAPI spec update via Stainless API ([#1025](https://github.com/cloudflare/cloudflare-python/issues/1025)) ([ed9dd82](https://github.com/cloudflare/cloudflare-python/commit/ed9dd829582c670ab471b3a977cb1bd4fe5c63d3))
* **api:** OpenAPI spec update via Stainless API ([#1026](https://github.com/cloudflare/cloudflare-python/issues/1026)) ([4848bd1](https://github.com/cloudflare/cloudflare-python/commit/4848bd11c2654294cf6a98dc0de66d2f1ae21201))
* **api:** OpenAPI spec update via Stainless API ([#1027](https://github.com/cloudflare/cloudflare-python/issues/1027)) ([71e22e2](https://github.com/cloudflare/cloudflare-python/commit/71e22e2f9b9b9e89d26017c9883ce682e61c0847))
* **api:** OpenAPI spec update via Stainless API ([#1028](https://github.com/cloudflare/cloudflare-python/issues/1028)) ([500976b](https://github.com/cloudflare/cloudflare-python/commit/500976bfe6fd9056ea0cc3fad90e2868cb49cab7))
* **api:** OpenAPI spec update via Stainless API ([#1029](https://github.com/cloudflare/cloudflare-python/issues/1029)) ([55865cf](https://github.com/cloudflare/cloudflare-python/commit/55865cfd42d5a66dbeeb9463a81f6a264597987f))
* **api:** OpenAPI spec update via Stainless API ([#1030](https://github.com/cloudflare/cloudflare-python/issues/1030)) ([dadf271](https://github.com/cloudflare/cloudflare-python/commit/dadf2717c87f37a3c7e79c830b4edd636dc39ea1))
* **api:** OpenAPI spec update via Stainless API ([#1031](https://github.com/cloudflare/cloudflare-python/issues/1031)) ([e71b384](https://github.com/cloudflare/cloudflare-python/commit/e71b38484ff5d03788df92b32407932aec8802ba))
* **api:** OpenAPI spec update via Stainless API ([#1032](https://github.com/cloudflare/cloudflare-python/issues/1032)) ([f6ce7db](https://github.com/cloudflare/cloudflare-python/commit/f6ce7db2669cf56cdb5a53bbe4af6ee98cb66cd4))
* **api:** OpenAPI spec update via Stainless API ([#1033](https://github.com/cloudflare/cloudflare-python/issues/1033)) ([4ea82b2](https://github.com/cloudflare/cloudflare-python/commit/4ea82b2757c7aa82a994467bbb32f387730403a8))
* **api:** OpenAPI spec update via Stainless API ([#1034](https://github.com/cloudflare/cloudflare-python/issues/1034)) ([b1a4539](https://github.com/cloudflare/cloudflare-python/commit/b1a45398d3e832f18bb3f27733f42373e73b842f))
* **api:** OpenAPI spec update via Stainless API ([#1035](https://github.com/cloudflare/cloudflare-python/issues/1035)) ([1f88ee5](https://github.com/cloudflare/cloudflare-python/commit/1f88ee5bdecdf429688e9fbdcf6a1bdaf8d8219e))
* **api:** OpenAPI spec update via Stainless API ([#1036](https://github.com/cloudflare/cloudflare-python/issues/1036)) ([e020fef](https://github.com/cloudflare/cloudflare-python/commit/e020fef0b68ccc8fcdfdade8ee255dde21c83ef7))
* **api:** OpenAPI spec update via Stainless API ([#1037](https://github.com/cloudflare/cloudflare-python/issues/1037)) ([b63a076](https://github.com/cloudflare/cloudflare-python/commit/b63a076dd8a8f235d00cb746bbeb7f9e7ca24341))
* **api:** OpenAPI spec update via Stainless API ([#1038](https://github.com/cloudflare/cloudflare-python/issues/1038)) ([498913d](https://github.com/cloudflare/cloudflare-python/commit/498913d0e8d68490e6e4b7d8fe63951177386fb3))
* **api:** OpenAPI spec update via Stainless API ([#1039](https://github.com/cloudflare/cloudflare-python/issues/1039)) ([1a82acf](https://github.com/cloudflare/cloudflare-python/commit/1a82acfe5e8892f1abdd2b1197df3c6ec5508766))
* **api:** OpenAPI spec update via Stainless API ([#1040](https://github.com/cloudflare/cloudflare-python/issues/1040)) ([fe5de84](https://github.com/cloudflare/cloudflare-python/commit/fe5de84b8800c6d3916a7d979deef16692c8c1d2))
* **api:** OpenAPI spec update via Stainless API ([#1041](https://github.com/cloudflare/cloudflare-python/issues/1041)) ([5acb02c](https://github.com/cloudflare/cloudflare-python/commit/5acb02c8c4cbc6c0c70a1f7b796a2025e023eb39))
* **api:** OpenAPI spec update via Stainless API ([#1042](https://github.com/cloudflare/cloudflare-python/issues/1042)) ([997098f](https://github.com/cloudflare/cloudflare-python/commit/997098f3139f95d754fb54261191b9bd450cf14a))
* **api:** OpenAPI spec update via Stainless API ([#1043](https://github.com/cloudflare/cloudflare-python/issues/1043)) ([46c4648](https://github.com/cloudflare/cloudflare-python/commit/46c4648beb57b43598fb0bdbd30072eacd4aaf46))
* **api:** OpenAPI spec update via Stainless API ([#1044](https://github.com/cloudflare/cloudflare-python/issues/1044)) ([ef5e7ee](https://github.com/cloudflare/cloudflare-python/commit/ef5e7ee79fd11727d9f2e0a272c8799b06181c46))
* **api:** OpenAPI spec update via Stainless API ([#1045](https://github.com/cloudflare/cloudflare-python/issues/1045)) ([cd59b4a](https://github.com/cloudflare/cloudflare-python/commit/cd59b4a3c7b1310293fbd5c05b9819be159c0317))
* **api:** OpenAPI spec update via Stainless API ([#1046](https://github.com/cloudflare/cloudflare-python/issues/1046)) ([5e46560](https://github.com/cloudflare/cloudflare-python/commit/5e4656011ad6384e57a017859a8c0518dbbf7fae))
* **api:** OpenAPI spec update via Stainless API ([#1047](https://github.com/cloudflare/cloudflare-python/issues/1047)) ([4a7b51b](https://github.com/cloudflare/cloudflare-python/commit/4a7b51ba9a6d3a8c482a52095f79fb2ad8e71020))
* **api:** OpenAPI spec update via Stainless API ([#1048](https://github.com/cloudflare/cloudflare-python/issues/1048)) ([063addb](https://github.com/cloudflare/cloudflare-python/commit/063addb8c350277190beedebe40eeee5e3295169))
* **api:** OpenAPI spec update via Stainless API ([#1049](https://github.com/cloudflare/cloudflare-python/issues/1049)) ([c996cad](https://github.com/cloudflare/cloudflare-python/commit/c996cadc39d61dc66e5bdec273365cf06dbee08d))
* **api:** OpenAPI spec update via Stainless API ([#1050](https://github.com/cloudflare/cloudflare-python/issues/1050)) ([381ebf4](https://github.com/cloudflare/cloudflare-python/commit/381ebf4a87c30ad03d89f6bd8188d1ebaa8a8267))
* **api:** OpenAPI spec update via Stainless API ([#1051](https://github.com/cloudflare/cloudflare-python/issues/1051)) ([f6430b7](https://github.com/cloudflare/cloudflare-python/commit/f6430b7da0306d943b55439b8e796efd083d3e7e))
* **api:** OpenAPI spec update via Stainless API ([#1053](https://github.com/cloudflare/cloudflare-python/issues/1053)) ([3112e77](https://github.com/cloudflare/cloudflare-python/commit/3112e777017e66a420039fba934b3bb87bcaa9de))
* **api:** OpenAPI spec update via Stainless API ([#1055](https://github.com/cloudflare/cloudflare-python/issues/1055)) ([aa12de0](https://github.com/cloudflare/cloudflare-python/commit/aa12de061769fba111534d81a441279074d56e8c))
* **api:** OpenAPI spec update via Stainless API ([#1056](https://github.com/cloudflare/cloudflare-python/issues/1056)) ([db34d57](https://github.com/cloudflare/cloudflare-python/commit/db34d57cbb74e530523d498471c6c4192eefcabe))
* **api:** OpenAPI spec update via Stainless API ([#1057](https://github.com/cloudflare/cloudflare-python/issues/1057)) ([ea91ee4](https://github.com/cloudflare/cloudflare-python/commit/ea91ee44ccc83e92367dac1fd2fe71d4ce933be5))
* **api:** OpenAPI spec update via Stainless API ([#1058](https://github.com/cloudflare/cloudflare-python/issues/1058)) ([81b555a](https://github.com/cloudflare/cloudflare-python/commit/81b555abc94747badabcdaace26802de98b26e7d))
* **api:** OpenAPI spec update via Stainless API ([#1059](https://github.com/cloudflare/cloudflare-python/issues/1059)) ([74de52f](https://github.com/cloudflare/cloudflare-python/commit/74de52fda87c620fabbbce539312dec6d2d59ff3))
* **api:** OpenAPI spec update via Stainless API ([#1060](https://github.com/cloudflare/cloudflare-python/issues/1060)) ([e9e3fd8](https://github.com/cloudflare/cloudflare-python/commit/e9e3fd85d8069aa955f9a75f45feb08931cebbfb))
* **api:** OpenAPI spec update via Stainless API ([#1061](https://github.com/cloudflare/cloudflare-python/issues/1061)) ([cd6884d](https://github.com/cloudflare/cloudflare-python/commit/cd6884d6a929540066973d6c1fb4c037119a7826))
* **api:** OpenAPI spec update via Stainless API ([#1062](https://github.com/cloudflare/cloudflare-python/issues/1062)) ([052747a](https://github.com/cloudflare/cloudflare-python/commit/052747aa5cc15791963dc3e36d280bd15763ef54))
* **api:** OpenAPI spec update via Stainless API ([#1063](https://github.com/cloudflare/cloudflare-python/issues/1063)) ([01a46c5](https://github.com/cloudflare/cloudflare-python/commit/01a46c58585a06cfbfd88143da063e365da1a360))
* **api:** OpenAPI spec update via Stainless API ([#1064](https://github.com/cloudflare/cloudflare-python/issues/1064)) ([82bbd71](https://github.com/cloudflare/cloudflare-python/commit/82bbd717741ab44b1d7a381c798c03df47233d89))
* **api:** OpenAPI spec update via Stainless API ([#1065](https://github.com/cloudflare/cloudflare-python/issues/1065)) ([fdeb11c](https://github.com/cloudflare/cloudflare-python/commit/fdeb11cf9867d9c63653385e9430574e4443de5b))
* **api:** OpenAPI spec update via Stainless API ([#1066](https://github.com/cloudflare/cloudflare-python/issues/1066)) ([28eaa38](https://github.com/cloudflare/cloudflare-python/commit/28eaa3806500911a261c6d47e03017f7a9e8eba5))
* **api:** OpenAPI spec update via Stainless API ([#1067](https://github.com/cloudflare/cloudflare-python/issues/1067)) ([6ff321d](https://github.com/cloudflare/cloudflare-python/commit/6ff321dc3d9160b864d735953e28fd054efcc63b))
* **api:** OpenAPI spec update via Stainless API ([#1068](https://github.com/cloudflare/cloudflare-python/issues/1068)) ([439a829](https://github.com/cloudflare/cloudflare-python/commit/439a8292e7ba4ff45df84c3cd85a23a0dac89711))
* **api:** OpenAPI spec update via Stainless API ([#1069](https://github.com/cloudflare/cloudflare-python/issues/1069)) ([82e8ca5](https://github.com/cloudflare/cloudflare-python/commit/82e8ca53c4ec9f0ba6e8c1184eb80a3f3c4e971c))
* **api:** OpenAPI spec update via Stainless API ([#1070](https://github.com/cloudflare/cloudflare-python/issues/1070)) ([22c184e](https://github.com/cloudflare/cloudflare-python/commit/22c184ebf312ea3632bf4afcc1d6e4fb25f35902))
* **api:** OpenAPI spec update via Stainless API ([#1071](https://github.com/cloudflare/cloudflare-python/issues/1071)) ([3c1897a](https://github.com/cloudflare/cloudflare-python/commit/3c1897a47d652c9fc929c4149520418d21acff6f))
* **api:** OpenAPI spec update via Stainless API ([#1072](https://github.com/cloudflare/cloudflare-python/issues/1072)) ([1c76624](https://github.com/cloudflare/cloudflare-python/commit/1c766243ebd9f962e451e41230890f6e5930dc93))
* **api:** OpenAPI spec update via Stainless API ([#1073](https://github.com/cloudflare/cloudflare-python/issues/1073)) ([8703733](https://github.com/cloudflare/cloudflare-python/commit/87037337470772614c0f795684ee6f401c2a7f1c))
* **api:** OpenAPI spec update via Stainless API ([#1074](https://github.com/cloudflare/cloudflare-python/issues/1074)) ([cc22cb5](https://github.com/cloudflare/cloudflare-python/commit/cc22cb5b753e6b46ec7518f409e60803d659e074))
* **api:** OpenAPI spec update via Stainless API ([#1075](https://github.com/cloudflare/cloudflare-python/issues/1075)) ([dc30697](https://github.com/cloudflare/cloudflare-python/commit/dc306973d55d184e941fe1c2e676c59cbcca0bf6))
* **api:** OpenAPI spec update via Stainless API ([#1076](https://github.com/cloudflare/cloudflare-python/issues/1076)) ([69d14b3](https://github.com/cloudflare/cloudflare-python/commit/69d14b389088280354bb9584a0a9228decbc2f7c))
* **api:** OpenAPI spec update via Stainless API ([#1077](https://github.com/cloudflare/cloudflare-python/issues/1077)) ([51c1d82](https://github.com/cloudflare/cloudflare-python/commit/51c1d82e653cbcdf365b33d811517484cda1f122))
* **api:** OpenAPI spec update via Stainless API ([#1078](https://github.com/cloudflare/cloudflare-python/issues/1078)) ([ca74a01](https://github.com/cloudflare/cloudflare-python/commit/ca74a013a70525d4e6bc3e50d0d36896ff9c0302))
* **api:** OpenAPI spec update via Stainless API ([#1079](https://github.com/cloudflare/cloudflare-python/issues/1079)) ([547d81d](https://github.com/cloudflare/cloudflare-python/commit/547d81dee6c5d49cd7f42029130751bc768024ae))
* **api:** OpenAPI spec update via Stainless API ([#1080](https://github.com/cloudflare/cloudflare-python/issues/1080)) ([a0a142b](https://github.com/cloudflare/cloudflare-python/commit/a0a142b7958e791937147c2cc32665034a3bf417))
* **api:** OpenAPI spec update via Stainless API ([#1081](https://github.com/cloudflare/cloudflare-python/issues/1081)) ([7932a90](https://github.com/cloudflare/cloudflare-python/commit/7932a902ef30c6b4dcb13990a35c156fd0d93469))
* **api:** OpenAPI spec update via Stainless API ([#1082](https://github.com/cloudflare/cloudflare-python/issues/1082)) ([ece3ecc](https://github.com/cloudflare/cloudflare-python/commit/ece3ecc92770b2e1ee70dae2f4bb362646a889e0))
* **api:** OpenAPI spec update via Stainless API ([#1083](https://github.com/cloudflare/cloudflare-python/issues/1083)) ([939d9df](https://github.com/cloudflare/cloudflare-python/commit/939d9df3e326eab43aa5606ccc6fc126996035a7))
* **api:** OpenAPI spec update via Stainless API ([#1084](https://github.com/cloudflare/cloudflare-python/issues/1084)) ([eb53bcb](https://github.com/cloudflare/cloudflare-python/commit/eb53bcb83ae0303e1c2b33c659c44fa8879e4c66))
* **api:** OpenAPI spec update via Stainless API ([#1085](https://github.com/cloudflare/cloudflare-python/issues/1085)) ([91ca108](https://github.com/cloudflare/cloudflare-python/commit/91ca108bd5b1e3d938b5f90a2f1ac5ef7dba32e9))
* **api:** OpenAPI spec update via Stainless API ([#1086](https://github.com/cloudflare/cloudflare-python/issues/1086)) ([928a6d6](https://github.com/cloudflare/cloudflare-python/commit/928a6d613753c427a3f7f202a2b52246f679931d))
* **api:** OpenAPI spec update via Stainless API ([#1087](https://github.com/cloudflare/cloudflare-python/issues/1087)) ([f4b9ad5](https://github.com/cloudflare/cloudflare-python/commit/f4b9ad590f68d749f11166972154a4ccc12a8c0b))
* **api:** OpenAPI spec update via Stainless API ([#1088](https://github.com/cloudflare/cloudflare-python/issues/1088)) ([0d97401](https://github.com/cloudflare/cloudflare-python/commit/0d97401137b122a6136ee07806a7d6a95d536106))
* **api:** OpenAPI spec update via Stainless API ([#1090](https://github.com/cloudflare/cloudflare-python/issues/1090)) ([a9fb4bd](https://github.com/cloudflare/cloudflare-python/commit/a9fb4bd815fa08e5690369283afc53bdc6235fbd))
* **api:** OpenAPI spec update via Stainless API ([#1091](https://github.com/cloudflare/cloudflare-python/issues/1091)) ([d0f9b65](https://github.com/cloudflare/cloudflare-python/commit/d0f9b652b6d4acbacc343676c9dcffa9a2f4d1d5))
* **api:** OpenAPI spec update via Stainless API ([#1092](https://github.com/cloudflare/cloudflare-python/issues/1092)) ([01a5f6d](https://github.com/cloudflare/cloudflare-python/commit/01a5f6dc3e00e2d5a6c2f65343e40880b37adb62))
* **api:** OpenAPI spec update via Stainless API ([#1093](https://github.com/cloudflare/cloudflare-python/issues/1093)) ([8333cc9](https://github.com/cloudflare/cloudflare-python/commit/8333cc9895fc80d61fd979a18a140ceb32c9b196))
* **api:** OpenAPI spec update via Stainless API ([#1094](https://github.com/cloudflare/cloudflare-python/issues/1094)) ([bbc5c47](https://github.com/cloudflare/cloudflare-python/commit/bbc5c47f99a732bbd7daaa017fe9b82e923507ab))
* **api:** OpenAPI spec update via Stainless API ([#1095](https://github.com/cloudflare/cloudflare-python/issues/1095)) ([1bb1668](https://github.com/cloudflare/cloudflare-python/commit/1bb16681acaa9736a7a3fc7e8273336e740f7805))
* **api:** OpenAPI spec update via Stainless API ([#1096](https://github.com/cloudflare/cloudflare-python/issues/1096)) ([97a4a6e](https://github.com/cloudflare/cloudflare-python/commit/97a4a6ecfb9a6dbf281956c39ee8c3f4add0b4b3))
* **api:** OpenAPI spec update via Stainless API ([#1097](https://github.com/cloudflare/cloudflare-python/issues/1097)) ([d5b6b1e](https://github.com/cloudflare/cloudflare-python/commit/d5b6b1e041b9810cd0a25726e4b7174bf3e527ca))
* **api:** OpenAPI spec update via Stainless API ([#1098](https://github.com/cloudflare/cloudflare-python/issues/1098)) ([0699645](https://github.com/cloudflare/cloudflare-python/commit/0699645b43c2f37b3fcfc0ae1f56bca8b3f413e1))
* **api:** OpenAPI spec update via Stainless API ([#1099](https://github.com/cloudflare/cloudflare-python/issues/1099)) ([6aa6dd7](https://github.com/cloudflare/cloudflare-python/commit/6aa6dd76bdf37ea6a41e3931384c02b668c280fa))
* **api:** OpenAPI spec update via Stainless API ([#1100](https://github.com/cloudflare/cloudflare-python/issues/1100)) ([e13944b](https://github.com/cloudflare/cloudflare-python/commit/e13944b5775e0152c29d442c019a30d18f1b5449))
* **api:** OpenAPI spec update via Stainless API ([#1101](https://github.com/cloudflare/cloudflare-python/issues/1101)) ([109b240](https://github.com/cloudflare/cloudflare-python/commit/109b2408c8e404eefa83db28aa99bc724a77b96b))
* **api:** OpenAPI spec update via Stainless API ([#1102](https://github.com/cloudflare/cloudflare-python/issues/1102)) ([a216e21](https://github.com/cloudflare/cloudflare-python/commit/a216e2158452cea410f07ae998b6dc67ba94006d))
* **api:** OpenAPI spec update via Stainless API ([#1103](https://github.com/cloudflare/cloudflare-python/issues/1103)) ([42bde1c](https://github.com/cloudflare/cloudflare-python/commit/42bde1c4bc75403137acd12666e6d127c66cdceb))
* **api:** OpenAPI spec update via Stainless API ([#1104](https://github.com/cloudflare/cloudflare-python/issues/1104)) ([cf616e1](https://github.com/cloudflare/cloudflare-python/commit/cf616e1770bee61d444780b293eb97706e1b8a2d))
* **api:** OpenAPI spec update via Stainless API ([#1105](https://github.com/cloudflare/cloudflare-python/issues/1105)) ([6df8ac0](https://github.com/cloudflare/cloudflare-python/commit/6df8ac087eefa788d940a58f272fb0ed58c8a5b5))
* **api:** OpenAPI spec update via Stainless API ([#1106](https://github.com/cloudflare/cloudflare-python/issues/1106)) ([26b8d4d](https://github.com/cloudflare/cloudflare-python/commit/26b8d4d554c2fe8090e255890de9f72bea3e9699))
* **api:** OpenAPI spec update via Stainless API ([#1107](https://github.com/cloudflare/cloudflare-python/issues/1107)) ([07a9d1e](https://github.com/cloudflare/cloudflare-python/commit/07a9d1ef9aaf3fc23c9e0a2ed24b9d0445e7aa39))
* **api:** OpenAPI spec update via Stainless API ([#1108](https://github.com/cloudflare/cloudflare-python/issues/1108)) ([913c058](https://github.com/cloudflare/cloudflare-python/commit/913c0585eca2062e1590d5093cea5de67a4ec22a))
* **api:** OpenAPI spec update via Stainless API ([#1109](https://github.com/cloudflare/cloudflare-python/issues/1109)) ([1585de4](https://github.com/cloudflare/cloudflare-python/commit/1585de4614b4181765f07b25b8cb39492a96f429))
* **api:** OpenAPI spec update via Stainless API ([#1110](https://github.com/cloudflare/cloudflare-python/issues/1110)) ([6d80a41](https://github.com/cloudflare/cloudflare-python/commit/6d80a4114d6daa16eae1350eceacdba01181df40))
* **api:** OpenAPI spec update via Stainless API ([#1111](https://github.com/cloudflare/cloudflare-python/issues/1111)) ([e53d3c8](https://github.com/cloudflare/cloudflare-python/commit/e53d3c8c801f6604bc17f137ecff31c6924de3f8))
* **api:** OpenAPI spec update via Stainless API ([#1112](https://github.com/cloudflare/cloudflare-python/issues/1112)) ([08aa37f](https://github.com/cloudflare/cloudflare-python/commit/08aa37f91c4567365f3bdcd0a75f041903a949aa))
* **api:** OpenAPI spec update via Stainless API ([#1113](https://github.com/cloudflare/cloudflare-python/issues/1113)) ([ecf909a](https://github.com/cloudflare/cloudflare-python/commit/ecf909a83d252f12fef614dd75665cb7d3bb7e6d))
* **api:** OpenAPI spec update via Stainless API ([#1114](https://github.com/cloudflare/cloudflare-python/issues/1114)) ([5ab5180](https://github.com/cloudflare/cloudflare-python/commit/5ab518014558a829c8011921cfcd99b20cc9d64f))
* **api:** OpenAPI spec update via Stainless API ([#1115](https://github.com/cloudflare/cloudflare-python/issues/1115)) ([30991e5](https://github.com/cloudflare/cloudflare-python/commit/30991e5f82470586e3ff05973c7d51d6f0c4debf))
* **api:** OpenAPI spec update via Stainless API ([#1116](https://github.com/cloudflare/cloudflare-python/issues/1116)) ([aa92860](https://github.com/cloudflare/cloudflare-python/commit/aa928602e2ffecead9cae4382d8dba724c90844f))
* **api:** OpenAPI spec update via Stainless API ([#1117](https://github.com/cloudflare/cloudflare-python/issues/1117)) ([5d7efed](https://github.com/cloudflare/cloudflare-python/commit/5d7efed6050d9d71ca4cc699b88011b68ba38855))
* **api:** OpenAPI spec update via Stainless API ([#1119](https://github.com/cloudflare/cloudflare-python/issues/1119)) ([e91b22d](https://github.com/cloudflare/cloudflare-python/commit/e91b22d78f5febfb73004c28afc0ff37369c5cd0))
* **api:** OpenAPI spec update via Stainless API ([#1120](https://github.com/cloudflare/cloudflare-python/issues/1120)) ([e088fa3](https://github.com/cloudflare/cloudflare-python/commit/e088fa35be70b61e682c38505d186d55c526b41a))
* **api:** OpenAPI spec update via Stainless API ([#1121](https://github.com/cloudflare/cloudflare-python/issues/1121)) ([e5f8fab](https://github.com/cloudflare/cloudflare-python/commit/e5f8fab9950504ff8698fa7829691dada3b050ad))
* **api:** OpenAPI spec update via Stainless API ([#1122](https://github.com/cloudflare/cloudflare-python/issues/1122)) ([406cd14](https://github.com/cloudflare/cloudflare-python/commit/406cd146437080265845e1c624bed4e4cbc506ae))
* **api:** OpenAPI spec update via Stainless API ([#1123](https://github.com/cloudflare/cloudflare-python/issues/1123)) ([4d07c92](https://github.com/cloudflare/cloudflare-python/commit/4d07c9279f476bd900fa730e714116d07eef7302))
* **api:** OpenAPI spec update via Stainless API ([#1124](https://github.com/cloudflare/cloudflare-python/issues/1124)) ([3f4305f](https://github.com/cloudflare/cloudflare-python/commit/3f4305f5e07486a5457974970699092ae377cc28))
* **api:** OpenAPI spec update via Stainless API ([#1125](https://github.com/cloudflare/cloudflare-python/issues/1125)) ([1c8fc9c](https://github.com/cloudflare/cloudflare-python/commit/1c8fc9c76e9a8d1272855f13d05d4e2709223a56))
* **api:** OpenAPI spec update via Stainless API ([#1126](https://github.com/cloudflare/cloudflare-python/issues/1126)) ([5fee699](https://github.com/cloudflare/cloudflare-python/commit/5fee6993f6d19ac7c3a5e5882ac624539b2daf5d))
* **api:** OpenAPI spec update via Stainless API ([#1127](https://github.com/cloudflare/cloudflare-python/issues/1127)) ([d9b6345](https://github.com/cloudflare/cloudflare-python/commit/d9b6345797c9bcf41e496d3bf4d50a1c0e6ec82d))
* **api:** OpenAPI spec update via Stainless API ([#1128](https://github.com/cloudflare/cloudflare-python/issues/1128)) ([8208127](https://github.com/cloudflare/cloudflare-python/commit/82081277f560979c861108a1504433c0b1fcafb6))
* **api:** OpenAPI spec update via Stainless API ([#1129](https://github.com/cloudflare/cloudflare-python/issues/1129)) ([a1f5225](https://github.com/cloudflare/cloudflare-python/commit/a1f52251ef825cd2917c8ca2dd15e0fe9ce8ed95))
* **api:** OpenAPI spec update via Stainless API ([#1130](https://github.com/cloudflare/cloudflare-python/issues/1130)) ([0fbad95](https://github.com/cloudflare/cloudflare-python/commit/0fbad95a26fd182ca9431ea26c17affa87ce6f36))
* **api:** OpenAPI spec update via Stainless API ([#1131](https://github.com/cloudflare/cloudflare-python/issues/1131)) ([5399fe7](https://github.com/cloudflare/cloudflare-python/commit/5399fe786fa075c154e4f3aeb18b2d3af24f11a4))
* **api:** OpenAPI spec update via Stainless API ([#1132](https://github.com/cloudflare/cloudflare-python/issues/1132)) ([06c6fbb](https://github.com/cloudflare/cloudflare-python/commit/06c6fbbdfc2af5364bae50137c5f63785af9bad3))
* **api:** OpenAPI spec update via Stainless API ([#1133](https://github.com/cloudflare/cloudflare-python/issues/1133)) ([cc58279](https://github.com/cloudflare/cloudflare-python/commit/cc58279d91f03df3d94bcd818022b1ba080dc951))
* **api:** OpenAPI spec update via Stainless API ([#1136](https://github.com/cloudflare/cloudflare-python/issues/1136)) ([dc48e66](https://github.com/cloudflare/cloudflare-python/commit/dc48e66d518b049a4b8686acf29a418c7fdb1fe1))
* **api:** update via SDK Studio ([#1052](https://github.com/cloudflare/cloudflare-python/issues/1052)) ([9deb2f4](https://github.com/cloudflare/cloudflare-python/commit/9deb2f41db57d3e30f5fdcd06f893f35cdfbcb72))
* **api:** update via SDK Studio ([#1054](https://github.com/cloudflare/cloudflare-python/issues/1054)) ([7b85d22](https://github.com/cloudflare/cloudflare-python/commit/7b85d2262b210e2f65f08552ba048bf8c3a0f612))
* **api:** update via SDK Studio ([#1089](https://github.com/cloudflare/cloudflare-python/issues/1089)) ([b02a3a6](https://github.com/cloudflare/cloudflare-python/commit/b02a3a6c0f71b407dab22e92e018d765f8a62c8c))
* **api:** update via SDK Studio ([#1118](https://github.com/cloudflare/cloudflare-python/issues/1118)) ([8bc99ae](https://github.com/cloudflare/cloudflare-python/commit/8bc99ae68944cedbc668a80efe5a8ac9dae916cf))
* **api:** update via SDK Studio ([#1134](https://github.com/cloudflare/cloudflare-python/issues/1134)) ([4107247](https://github.com/cloudflare/cloudflare-python/commit/410724701368ba7b53132156b36f0f4aea3659fe))
* **api:** update via SDK Studio ([#1135](https://github.com/cloudflare/cloudflare-python/issues/1135)) ([d459a47](https://github.com/cloudflare/cloudflare-python/commit/d459a477e6f0d587aba59d2bf785685b641ccd9f))

## 3.0.0-beta.10 (2024-06-18)

Full Changelog: [v3.0.0-beta.9...v3.0.0-beta.10](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.9...v3.0.0-beta.10)

### Features

* **api:** OpenAPI spec update via Stainless API ([#1000](https://github.com/cloudflare/cloudflare-python/issues/1000)) ([c97f907](https://github.com/cloudflare/cloudflare-python/commit/c97f907888fa632d353590c34923a37f719645ff))
* **api:** OpenAPI spec update via Stainless API ([#1001](https://github.com/cloudflare/cloudflare-python/issues/1001)) ([2f1ef0f](https://github.com/cloudflare/cloudflare-python/commit/2f1ef0fd1cfee7f2949a996e517a447ab14b8ebc))
* **api:** OpenAPI spec update via Stainless API ([#1002](https://github.com/cloudflare/cloudflare-python/issues/1002)) ([f51ca7b](https://github.com/cloudflare/cloudflare-python/commit/f51ca7bcd209a1093278f87b03b0faf8f4e7a406))
* **api:** OpenAPI spec update via Stainless API ([#1003](https://github.com/cloudflare/cloudflare-python/issues/1003)) ([226559c](https://github.com/cloudflare/cloudflare-python/commit/226559c098f9ac4ab349fe7a8e4f764b5ff909e2))
* **api:** OpenAPI spec update via Stainless API ([#1004](https://github.com/cloudflare/cloudflare-python/issues/1004)) ([c3c6156](https://github.com/cloudflare/cloudflare-python/commit/c3c615636067d1f4849d444dd79e36cecbafbeec))
* **api:** OpenAPI spec update via Stainless API ([#1005](https://github.com/cloudflare/cloudflare-python/issues/1005)) ([ec8a580](https://github.com/cloudflare/cloudflare-python/commit/ec8a580bb436b5df5b8d5340c7ade0ad303536e5))
* **api:** OpenAPI spec update via Stainless API ([#1006](https://github.com/cloudflare/cloudflare-python/issues/1006)) ([1b3c186](https://github.com/cloudflare/cloudflare-python/commit/1b3c1867a1b4fcc03d67a510505fb669c2449ac0))
* **api:** OpenAPI spec update via Stainless API ([#1007](https://github.com/cloudflare/cloudflare-python/issues/1007)) ([1451caa](https://github.com/cloudflare/cloudflare-python/commit/1451caa51bba02360dd2c6ce3c0f8b8423c67062))
* **api:** OpenAPI spec update via Stainless API ([#1008](https://github.com/cloudflare/cloudflare-python/issues/1008)) ([6b66d16](https://github.com/cloudflare/cloudflare-python/commit/6b66d162abbf562dc203c4389d30247e154fc29c))
* **api:** OpenAPI spec update via Stainless API ([#1009](https://github.com/cloudflare/cloudflare-python/issues/1009)) ([cba721d](https://github.com/cloudflare/cloudflare-python/commit/cba721dfb452ecc2a7e2891907512cdd3df6d49e))
* **api:** OpenAPI spec update via Stainless API ([#1010](https://github.com/cloudflare/cloudflare-python/issues/1010)) ([edf3d01](https://github.com/cloudflare/cloudflare-python/commit/edf3d01b2ccf3e3037423363d63c5ffb76288e42))
* **api:** OpenAPI spec update via Stainless API ([#1012](https://github.com/cloudflare/cloudflare-python/issues/1012)) ([044d8e5](https://github.com/cloudflare/cloudflare-python/commit/044d8e54543e2a2ae1b7545407c675eb7543e6a0))
* **api:** OpenAPI spec update via Stainless API ([#713](https://github.com/cloudflare/cloudflare-python/issues/713)) ([a0eeb87](https://github.com/cloudflare/cloudflare-python/commit/a0eeb874726c9d5178b97635ce2d4ee206d76b5d))
* **api:** OpenAPI spec update via Stainless API ([#714](https://github.com/cloudflare/cloudflare-python/issues/714)) ([7fb3d7e](https://github.com/cloudflare/cloudflare-python/commit/7fb3d7ef1c03925d19bfd4a4f903d1466a324e30))
* **api:** OpenAPI spec update via Stainless API ([#715](https://github.com/cloudflare/cloudflare-python/issues/715)) ([03f1c56](https://github.com/cloudflare/cloudflare-python/commit/03f1c568d06be069ca7bb5993e9254229d794815))
* **api:** OpenAPI spec update via Stainless API ([#716](https://github.com/cloudflare/cloudflare-python/issues/716)) ([ddb10a2](https://github.com/cloudflare/cloudflare-python/commit/ddb10a2361a2adbfe8073607aec7d0190a3f7ecd))
* **api:** OpenAPI spec update via Stainless API ([#717](https://github.com/cloudflare/cloudflare-python/issues/717)) ([dea253d](https://github.com/cloudflare/cloudflare-python/commit/dea253d90dd9f903dc01466398188eed54af94bf))
* **api:** OpenAPI spec update via Stainless API ([#718](https://github.com/cloudflare/cloudflare-python/issues/718)) ([49c0c0f](https://github.com/cloudflare/cloudflare-python/commit/49c0c0f46fc15923d11e984994ef908ff80250c4))
* **api:** OpenAPI spec update via Stainless API ([#719](https://github.com/cloudflare/cloudflare-python/issues/719)) ([457ac82](https://github.com/cloudflare/cloudflare-python/commit/457ac8295b5195508086a73cf8faf740a2a91591))
* **api:** OpenAPI spec update via Stainless API ([#720](https://github.com/cloudflare/cloudflare-python/issues/720)) ([359cd8e](https://github.com/cloudflare/cloudflare-python/commit/359cd8e8121618f6c43ef4415a122613f2cf1baa))
* **api:** OpenAPI spec update via Stainless API ([#721](https://github.com/cloudflare/cloudflare-python/issues/721)) ([0a5e98b](https://github.com/cloudflare/cloudflare-python/commit/0a5e98b7f27a7440d44b23ac82a97ec9cbf04d7c))
* **api:** OpenAPI spec update via Stainless API ([#722](https://github.com/cloudflare/cloudflare-python/issues/722)) ([e5ba886](https://github.com/cloudflare/cloudflare-python/commit/e5ba886179519b93c9324c08487cc41b3cd052c7))
* **api:** OpenAPI spec update via Stainless API ([#723](https://github.com/cloudflare/cloudflare-python/issues/723)) ([014819d](https://github.com/cloudflare/cloudflare-python/commit/014819d5d90311d89c2d74870b5d9be61896fb65))
* **api:** OpenAPI spec update via Stainless API ([#724](https://github.com/cloudflare/cloudflare-python/issues/724)) ([6cceaf7](https://github.com/cloudflare/cloudflare-python/commit/6cceaf781a7e5c5df4d69c0ce308399d16ccb081))
* **api:** OpenAPI spec update via Stainless API ([#725](https://github.com/cloudflare/cloudflare-python/issues/725)) ([4b98eab](https://github.com/cloudflare/cloudflare-python/commit/4b98eabcc7782cffd33bc3e90b102aabd28accfc))
* **api:** OpenAPI spec update via Stainless API ([#727](https://github.com/cloudflare/cloudflare-python/issues/727)) ([5745d99](https://github.com/cloudflare/cloudflare-python/commit/5745d99e6178305eb9e32825bb1a4658a702e33a))
* **api:** OpenAPI spec update via Stainless API ([#728](https://github.com/cloudflare/cloudflare-python/issues/728)) ([4ca97ec](https://github.com/cloudflare/cloudflare-python/commit/4ca97ec63dcd1baa99ab53a8a8f96435df2c16c2))
* **api:** OpenAPI spec update via Stainless API ([#729](https://github.com/cloudflare/cloudflare-python/issues/729)) ([26fd504](https://github.com/cloudflare/cloudflare-python/commit/26fd50450a3c626df938dd12c976d71eac604728))
* **api:** OpenAPI spec update via Stainless API ([#730](https://github.com/cloudflare/cloudflare-python/issues/730)) ([45acdc0](https://github.com/cloudflare/cloudflare-python/commit/45acdc076313cb27bdac600896333e9234a0c304))
* **api:** OpenAPI spec update via Stainless API ([#731](https://github.com/cloudflare/cloudflare-python/issues/731)) ([799f40e](https://github.com/cloudflare/cloudflare-python/commit/799f40eb7b149090d87ff3bb522621dbe73c8a47))
* **api:** OpenAPI spec update via Stainless API ([#732](https://github.com/cloudflare/cloudflare-python/issues/732)) ([1bdd586](https://github.com/cloudflare/cloudflare-python/commit/1bdd586a537837b08069faa92af8da6c2b956c88))
* **api:** OpenAPI spec update via Stainless API ([#733](https://github.com/cloudflare/cloudflare-python/issues/733)) ([5c45e6e](https://github.com/cloudflare/cloudflare-python/commit/5c45e6e24fb544d21bcc07cb5175364ccae157e4))
* **api:** OpenAPI spec update via Stainless API ([#734](https://github.com/cloudflare/cloudflare-python/issues/734)) ([5b3d98d](https://github.com/cloudflare/cloudflare-python/commit/5b3d98ddcda6958f888607b6e420d125be3ed32b))
* **api:** OpenAPI spec update via Stainless API ([#735](https://github.com/cloudflare/cloudflare-python/issues/735)) ([45c5755](https://github.com/cloudflare/cloudflare-python/commit/45c575503a9b51403d2ea44b1e250d26dca9467d))
* **api:** OpenAPI spec update via Stainless API ([#736](https://github.com/cloudflare/cloudflare-python/issues/736)) ([556227a](https://github.com/cloudflare/cloudflare-python/commit/556227a4dea855bf414fdeab4606cbc2d912ccd3))
* **api:** OpenAPI spec update via Stainless API ([#737](https://github.com/cloudflare/cloudflare-python/issues/737)) ([5a27fe1](https://github.com/cloudflare/cloudflare-python/commit/5a27fe15de393019289ad28a7744f8fda547c9f9))
* **api:** OpenAPI spec update via Stainless API ([#738](https://github.com/cloudflare/cloudflare-python/issues/738)) ([3258d85](https://github.com/cloudflare/cloudflare-python/commit/3258d858d78449cebec4d0c3f0480eeac15201ff))
* **api:** OpenAPI spec update via Stainless API ([#739](https://github.com/cloudflare/cloudflare-python/issues/739)) ([760506b](https://github.com/cloudflare/cloudflare-python/commit/760506b6bd05fedcd12e310e7fe87dd9665e7a26))
* **api:** OpenAPI spec update via Stainless API ([#740](https://github.com/cloudflare/cloudflare-python/issues/740)) ([947a9e9](https://github.com/cloudflare/cloudflare-python/commit/947a9e996d9cd68bb97a6e56ec6d2f9d0a931411))
* **api:** OpenAPI spec update via Stainless API ([#741](https://github.com/cloudflare/cloudflare-python/issues/741)) ([07a5624](https://github.com/cloudflare/cloudflare-python/commit/07a5624809bb04e45bb08ec7b7dfcde700677fc9))
* **api:** OpenAPI spec update via Stainless API ([#742](https://github.com/cloudflare/cloudflare-python/issues/742)) ([a730175](https://github.com/cloudflare/cloudflare-python/commit/a7301751431c4306bfc32212ea130a0d900304fa))
* **api:** OpenAPI spec update via Stainless API ([#743](https://github.com/cloudflare/cloudflare-python/issues/743)) ([0a87d13](https://github.com/cloudflare/cloudflare-python/commit/0a87d13db8a1679a16019159d679f38ed3efb595))
* **api:** OpenAPI spec update via Stainless API ([#744](https://github.com/cloudflare/cloudflare-python/issues/744)) ([8353bfe](https://github.com/cloudflare/cloudflare-python/commit/8353bfe5af9e60ce20130aa158d5301be016eba2))
* **api:** OpenAPI spec update via Stainless API ([#745](https://github.com/cloudflare/cloudflare-python/issues/745)) ([dfa69f4](https://github.com/cloudflare/cloudflare-python/commit/dfa69f4694afe0202dbec8e449c38aa1fa09e382))
* **api:** OpenAPI spec update via Stainless API ([#746](https://github.com/cloudflare/cloudflare-python/issues/746)) ([1dffe01](https://github.com/cloudflare/cloudflare-python/commit/1dffe018eaeb5c4a0424a6f52e3c6f983ab89cf3))
* **api:** OpenAPI spec update via Stainless API ([#747](https://github.com/cloudflare/cloudflare-python/issues/747)) ([8b8fd23](https://github.com/cloudflare/cloudflare-python/commit/8b8fd23a03c7c20c1cdd260c195e14301a0e687e))
* **api:** OpenAPI spec update via Stainless API ([#748](https://github.com/cloudflare/cloudflare-python/issues/748)) ([588623e](https://github.com/cloudflare/cloudflare-python/commit/588623e18406e1b3d6a162416a66f34015c31da9))
* **api:** OpenAPI spec update via Stainless API ([#749](https://github.com/cloudflare/cloudflare-python/issues/749)) ([c642855](https://github.com/cloudflare/cloudflare-python/commit/c64285555159e5f374c06a31a41c88e4e2023b7c))
* **api:** OpenAPI spec update via Stainless API ([#750](https://github.com/cloudflare/cloudflare-python/issues/750)) ([cb5aa05](https://github.com/cloudflare/cloudflare-python/commit/cb5aa0599c74bf7d6c0a7018ac95677d4d739c2b))
* **api:** OpenAPI spec update via Stainless API ([#751](https://github.com/cloudflare/cloudflare-python/issues/751)) ([19b730b](https://github.com/cloudflare/cloudflare-python/commit/19b730bd51d04cf93868797e454563ddb62c3372))
* **api:** OpenAPI spec update via Stainless API ([#752](https://github.com/cloudflare/cloudflare-python/issues/752)) ([9b0b40d](https://github.com/cloudflare/cloudflare-python/commit/9b0b40de707fb282debb67242c7bcf4db4ff9572))
* **api:** OpenAPI spec update via Stainless API ([#753](https://github.com/cloudflare/cloudflare-python/issues/753)) ([cdb2935](https://github.com/cloudflare/cloudflare-python/commit/cdb293551d9ef2d06e0f3379d79331d66cea3429))
* **api:** OpenAPI spec update via Stainless API ([#754](https://github.com/cloudflare/cloudflare-python/issues/754)) ([2e9a76c](https://github.com/cloudflare/cloudflare-python/commit/2e9a76c81512a90954d441c12f8feafd2039d099))
* **api:** OpenAPI spec update via Stainless API ([#755](https://github.com/cloudflare/cloudflare-python/issues/755)) ([adfc559](https://github.com/cloudflare/cloudflare-python/commit/adfc559082bf2dbde589d71408de48de2eb788a9))
* **api:** OpenAPI spec update via Stainless API ([#756](https://github.com/cloudflare/cloudflare-python/issues/756)) ([2824161](https://github.com/cloudflare/cloudflare-python/commit/2824161b0c8049803c8d94568aeb13b0902e6356))
* **api:** OpenAPI spec update via Stainless API ([#757](https://github.com/cloudflare/cloudflare-python/issues/757)) ([04ed5f6](https://github.com/cloudflare/cloudflare-python/commit/04ed5f6617139752d3443b9d367a5134865cc358))
* **api:** OpenAPI spec update via Stainless API ([#758](https://github.com/cloudflare/cloudflare-python/issues/758)) ([509db71](https://github.com/cloudflare/cloudflare-python/commit/509db710e5b72e08a77e67876e07892cfd3ed6f5))
* **api:** OpenAPI spec update via Stainless API ([#759](https://github.com/cloudflare/cloudflare-python/issues/759)) ([926996c](https://github.com/cloudflare/cloudflare-python/commit/926996cd10c584ea6f0d8a5a52804159f310a9df))
* **api:** OpenAPI spec update via Stainless API ([#760](https://github.com/cloudflare/cloudflare-python/issues/760)) ([8600f31](https://github.com/cloudflare/cloudflare-python/commit/8600f31343c576979ea0f5ae21ec92dc463bbb0c))
* **api:** OpenAPI spec update via Stainless API ([#761](https://github.com/cloudflare/cloudflare-python/issues/761)) ([69ec751](https://github.com/cloudflare/cloudflare-python/commit/69ec7516745c71b2443fc365da060f3214e795ed))
* **api:** OpenAPI spec update via Stainless API ([#762](https://github.com/cloudflare/cloudflare-python/issues/762)) ([9ba0f1b](https://github.com/cloudflare/cloudflare-python/commit/9ba0f1bb8345b87b71c1403ee6d24760603fd3fd))
* **api:** OpenAPI spec update via Stainless API ([#763](https://github.com/cloudflare/cloudflare-python/issues/763)) ([9d24609](https://github.com/cloudflare/cloudflare-python/commit/9d24609073cad5ba379c97cb0eae4c75a814d997))
* **api:** OpenAPI spec update via Stainless API ([#764](https://github.com/cloudflare/cloudflare-python/issues/764)) ([d722b7b](https://github.com/cloudflare/cloudflare-python/commit/d722b7b5b364041dfceec62e54f70cb7a79b1b20))
* **api:** OpenAPI spec update via Stainless API ([#765](https://github.com/cloudflare/cloudflare-python/issues/765)) ([325e2cc](https://github.com/cloudflare/cloudflare-python/commit/325e2cc40a11554b2011d69a947edcfc55258253))
* **api:** OpenAPI spec update via Stainless API ([#766](https://github.com/cloudflare/cloudflare-python/issues/766)) ([edb1fc5](https://github.com/cloudflare/cloudflare-python/commit/edb1fc53ce83225353d5ba27c8253b18b0b56aa8))
* **api:** OpenAPI spec update via Stainless API ([#767](https://github.com/cloudflare/cloudflare-python/issues/767)) ([3238c36](https://github.com/cloudflare/cloudflare-python/commit/3238c36d41f544ebc562c560b5c17a5efb0a8b47))
* **api:** OpenAPI spec update via Stainless API ([#768](https://github.com/cloudflare/cloudflare-python/issues/768)) ([fbc645e](https://github.com/cloudflare/cloudflare-python/commit/fbc645eb9fce79a16c0c0b3774f235698bf5bac2))
* **api:** OpenAPI spec update via Stainless API ([#769](https://github.com/cloudflare/cloudflare-python/issues/769)) ([563d2cc](https://github.com/cloudflare/cloudflare-python/commit/563d2ccc1d5d45d7bca7b8944d258461ac742a35))
* **api:** OpenAPI spec update via Stainless API ([#770](https://github.com/cloudflare/cloudflare-python/issues/770)) ([16f2024](https://github.com/cloudflare/cloudflare-python/commit/16f2024592b07624378ae6f584b7be64edb38762))
* **api:** OpenAPI spec update via Stainless API ([#771](https://github.com/cloudflare/cloudflare-python/issues/771)) ([1aca606](https://github.com/cloudflare/cloudflare-python/commit/1aca60697f409eabe0813e6ff09a888dbecdc832))
* **api:** OpenAPI spec update via Stainless API ([#772](https://github.com/cloudflare/cloudflare-python/issues/772)) ([3cfe2ab](https://github.com/cloudflare/cloudflare-python/commit/3cfe2ab9c306db44b0d14461adef8b855310b598))
* **api:** OpenAPI spec update via Stainless API ([#773](https://github.com/cloudflare/cloudflare-python/issues/773)) ([129cd12](https://github.com/cloudflare/cloudflare-python/commit/129cd128f6c2bc7404bc413feb0f99917be5f140))
* **api:** OpenAPI spec update via Stainless API ([#774](https://github.com/cloudflare/cloudflare-python/issues/774)) ([be4677a](https://github.com/cloudflare/cloudflare-python/commit/be4677a1dd37a8422eb8b7277e8b41451267c924))
* **api:** OpenAPI spec update via Stainless API ([#776](https://github.com/cloudflare/cloudflare-python/issues/776)) ([af6dfae](https://github.com/cloudflare/cloudflare-python/commit/af6dfae184d6380d5702d575bbbf17f2b3360a65))
* **api:** OpenAPI spec update via Stainless API ([#777](https://github.com/cloudflare/cloudflare-python/issues/777)) ([ae96268](https://github.com/cloudflare/cloudflare-python/commit/ae962684f6ce3fe43deac956713ff72c53aeab2b))
* **api:** OpenAPI spec update via Stainless API ([#779](https://github.com/cloudflare/cloudflare-python/issues/779)) ([bd08f43](https://github.com/cloudflare/cloudflare-python/commit/bd08f43b49292706755e2772c876ae1a8cb39dc1))
* **api:** OpenAPI spec update via Stainless API ([#780](https://github.com/cloudflare/cloudflare-python/issues/780)) ([2d617ad](https://github.com/cloudflare/cloudflare-python/commit/2d617ad49431032b211bb8c5aeb1ca76463866ef))
* **api:** OpenAPI spec update via Stainless API ([#781](https://github.com/cloudflare/cloudflare-python/issues/781)) ([f5ecfb2](https://github.com/cloudflare/cloudflare-python/commit/f5ecfb2c0e890526d0166fbc300e670659aaaf26))
* **api:** OpenAPI spec update via Stainless API ([#785](https://github.com/cloudflare/cloudflare-python/issues/785)) ([7f3baa6](https://github.com/cloudflare/cloudflare-python/commit/7f3baa694305a43de27dd61e9278319e309ab3f8))
* **api:** OpenAPI spec update via Stainless API ([#786](https://github.com/cloudflare/cloudflare-python/issues/786)) ([ffbb106](https://github.com/cloudflare/cloudflare-python/commit/ffbb10669205683229a8ddb18c64cb8a9599fffe))
* **api:** OpenAPI spec update via Stainless API ([#787](https://github.com/cloudflare/cloudflare-python/issues/787)) ([ecf6363](https://github.com/cloudflare/cloudflare-python/commit/ecf6363a5307ff255892ada1803074856c78ae44))
* **api:** OpenAPI spec update via Stainless API ([#788](https://github.com/cloudflare/cloudflare-python/issues/788)) ([ee85bf1](https://github.com/cloudflare/cloudflare-python/commit/ee85bf180b6b32b28ef05de2642c53a837721d3f))
* **api:** OpenAPI spec update via Stainless API ([#789](https://github.com/cloudflare/cloudflare-python/issues/789)) ([e8ed1f8](https://github.com/cloudflare/cloudflare-python/commit/e8ed1f8f7f7cf78b7f1869b1296e8d570d025771))
* **api:** OpenAPI spec update via Stainless API ([#790](https://github.com/cloudflare/cloudflare-python/issues/790)) ([9091d7b](https://github.com/cloudflare/cloudflare-python/commit/9091d7b0efaf6ece2e99756a6bc91c2d420b6cc8))
* **api:** OpenAPI spec update via Stainless API ([#791](https://github.com/cloudflare/cloudflare-python/issues/791)) ([45f7884](https://github.com/cloudflare/cloudflare-python/commit/45f7884a795276b12a0c8ab7516193a6500c7583))
* **api:** OpenAPI spec update via Stainless API ([#792](https://github.com/cloudflare/cloudflare-python/issues/792)) ([cd93b55](https://github.com/cloudflare/cloudflare-python/commit/cd93b55fbaecee453b2682e8efbf5ed490c6c249))
* **api:** OpenAPI spec update via Stainless API ([#793](https://github.com/cloudflare/cloudflare-python/issues/793)) ([9475e3c](https://github.com/cloudflare/cloudflare-python/commit/9475e3cbe7dc98fa889b44ae43a52346d949371e))
* **api:** OpenAPI spec update via Stainless API ([#794](https://github.com/cloudflare/cloudflare-python/issues/794)) ([bb3889a](https://github.com/cloudflare/cloudflare-python/commit/bb3889a105c71b02b97ea63e52ae6f310ea878f7))
* **api:** OpenAPI spec update via Stainless API ([#795](https://github.com/cloudflare/cloudflare-python/issues/795)) ([d84dbbb](https://github.com/cloudflare/cloudflare-python/commit/d84dbbb74d4fd13ab612fcc76f1c3dd95ddbcc71))
* **api:** OpenAPI spec update via Stainless API ([#796](https://github.com/cloudflare/cloudflare-python/issues/796)) ([bfa8b22](https://github.com/cloudflare/cloudflare-python/commit/bfa8b2256a21a5b5c40eaa5b7904caedb301fce4))
* **api:** OpenAPI spec update via Stainless API ([#797](https://github.com/cloudflare/cloudflare-python/issues/797)) ([ec2e1e3](https://github.com/cloudflare/cloudflare-python/commit/ec2e1e3670b003dff8a9f41d94e99055b03e9303))
* **api:** OpenAPI spec update via Stainless API ([#798](https://github.com/cloudflare/cloudflare-python/issues/798)) ([4567f4d](https://github.com/cloudflare/cloudflare-python/commit/4567f4d99ea72da60b5bcf3390ca1fdffedd43e9))
* **api:** OpenAPI spec update via Stainless API ([#799](https://github.com/cloudflare/cloudflare-python/issues/799)) ([9066b55](https://github.com/cloudflare/cloudflare-python/commit/9066b5546dd19ea3aa0b6bc073ebd20a196bf3a2))
* **api:** OpenAPI spec update via Stainless API ([#800](https://github.com/cloudflare/cloudflare-python/issues/800)) ([098ce63](https://github.com/cloudflare/cloudflare-python/commit/098ce63b7560e7287b37b76cf9bee389e0551c95))
* **api:** OpenAPI spec update via Stainless API ([#801](https://github.com/cloudflare/cloudflare-python/issues/801)) ([784447a](https://github.com/cloudflare/cloudflare-python/commit/784447a897b73f8bd2a416e247aaa5a432d43996))
* **api:** OpenAPI spec update via Stainless API ([#802](https://github.com/cloudflare/cloudflare-python/issues/802)) ([4e8e439](https://github.com/cloudflare/cloudflare-python/commit/4e8e439098c4c1a76dc1f562c90bccf718d17c06))
* **api:** OpenAPI spec update via Stainless API ([#803](https://github.com/cloudflare/cloudflare-python/issues/803)) ([0bfacd4](https://github.com/cloudflare/cloudflare-python/commit/0bfacd43972e5206b333ab1eed96a453f0c09a86))
* **api:** OpenAPI spec update via Stainless API ([#804](https://github.com/cloudflare/cloudflare-python/issues/804)) ([442f36f](https://github.com/cloudflare/cloudflare-python/commit/442f36f79e7159a4c3787d6add16016b02f96941))
* **api:** OpenAPI spec update via Stainless API ([#805](https://github.com/cloudflare/cloudflare-python/issues/805)) ([58169cc](https://github.com/cloudflare/cloudflare-python/commit/58169cc0744c229644294f6da4ad2782df9e3b6b))
* **api:** OpenAPI spec update via Stainless API ([#806](https://github.com/cloudflare/cloudflare-python/issues/806)) ([565b4a2](https://github.com/cloudflare/cloudflare-python/commit/565b4a2c1a454cd4d47ccb222cc3d0503c66c571))
* **api:** OpenAPI spec update via Stainless API ([#807](https://github.com/cloudflare/cloudflare-python/issues/807)) ([c974ba0](https://github.com/cloudflare/cloudflare-python/commit/c974ba0ad6e771ada9a9d5454e7c24101b725dc9))
* **api:** OpenAPI spec update via Stainless API ([#808](https://github.com/cloudflare/cloudflare-python/issues/808)) ([69b665d](https://github.com/cloudflare/cloudflare-python/commit/69b665d94d7124e1f4e150d8b9d727e2ec3a5f5b))
* **api:** OpenAPI spec update via Stainless API ([#810](https://github.com/cloudflare/cloudflare-python/issues/810)) ([d2a77f2](https://github.com/cloudflare/cloudflare-python/commit/d2a77f29c75f3bd4bf8287e3f1479588f478f338))
* **api:** OpenAPI spec update via Stainless API ([#811](https://github.com/cloudflare/cloudflare-python/issues/811)) ([8f5a33d](https://github.com/cloudflare/cloudflare-python/commit/8f5a33d507d165445ad10c23c249076cfc30847a))
* **api:** OpenAPI spec update via Stainless API ([#812](https://github.com/cloudflare/cloudflare-python/issues/812)) ([835829a](https://github.com/cloudflare/cloudflare-python/commit/835829aa939117e91cfd20839de9ef5029bab0c9))
* **api:** OpenAPI spec update via Stainless API ([#813](https://github.com/cloudflare/cloudflare-python/issues/813)) ([dd703c4](https://github.com/cloudflare/cloudflare-python/commit/dd703c4841fa9a7094057543681fb4e9f97f5d6a))
* **api:** OpenAPI spec update via Stainless API ([#814](https://github.com/cloudflare/cloudflare-python/issues/814)) ([2b107f5](https://github.com/cloudflare/cloudflare-python/commit/2b107f5ebc465c519b9df346af86134bf6306011))
* **api:** OpenAPI spec update via Stainless API ([#815](https://github.com/cloudflare/cloudflare-python/issues/815)) ([063d1f3](https://github.com/cloudflare/cloudflare-python/commit/063d1f3067e2427b978e03f93de0a87b8747044d))
* **api:** OpenAPI spec update via Stainless API ([#816](https://github.com/cloudflare/cloudflare-python/issues/816)) ([98426f4](https://github.com/cloudflare/cloudflare-python/commit/98426f4c32e3421b4e67273e3d85024bc4cfedb8))
* **api:** OpenAPI spec update via Stainless API ([#817](https://github.com/cloudflare/cloudflare-python/issues/817)) ([f4f82f4](https://github.com/cloudflare/cloudflare-python/commit/f4f82f499061ae2a924b85f8c6328c7f6e13123b))
* **api:** OpenAPI spec update via Stainless API ([#818](https://github.com/cloudflare/cloudflare-python/issues/818)) ([b3fc97d](https://github.com/cloudflare/cloudflare-python/commit/b3fc97d2227f3607a02f26499c15fd8c70f0489d))
* **api:** OpenAPI spec update via Stainless API ([#819](https://github.com/cloudflare/cloudflare-python/issues/819)) ([0592df8](https://github.com/cloudflare/cloudflare-python/commit/0592df806648374da2f0a96c5d5ebc679e93b140))
* **api:** OpenAPI spec update via Stainless API ([#820](https://github.com/cloudflare/cloudflare-python/issues/820)) ([d3c3d58](https://github.com/cloudflare/cloudflare-python/commit/d3c3d58c9b132f63415583fa0804f606688696ef))
* **api:** OpenAPI spec update via Stainless API ([#821](https://github.com/cloudflare/cloudflare-python/issues/821)) ([f0c83e0](https://github.com/cloudflare/cloudflare-python/commit/f0c83e009e1938d57c261bda5af2e7ba4c3bdfd4))
* **api:** OpenAPI spec update via Stainless API ([#822](https://github.com/cloudflare/cloudflare-python/issues/822)) ([f61c978](https://github.com/cloudflare/cloudflare-python/commit/f61c978ec97810f9d8e9e81c1ad593c95fd1d82c))
* **api:** OpenAPI spec update via Stainless API ([#823](https://github.com/cloudflare/cloudflare-python/issues/823)) ([f3749fd](https://github.com/cloudflare/cloudflare-python/commit/f3749fd6d003e3c8fd5da4a5a0c136e469d4c2e9))
* **api:** OpenAPI spec update via Stainless API ([#824](https://github.com/cloudflare/cloudflare-python/issues/824)) ([3830cda](https://github.com/cloudflare/cloudflare-python/commit/3830cdae38c5feff3a6e50a81ca766b9b31f9b14))
* **api:** OpenAPI spec update via Stainless API ([#825](https://github.com/cloudflare/cloudflare-python/issues/825)) ([c3a0ecc](https://github.com/cloudflare/cloudflare-python/commit/c3a0ecc86f1df1d40c4da016b032aee4be65ac86))
* **api:** OpenAPI spec update via Stainless API ([#826](https://github.com/cloudflare/cloudflare-python/issues/826)) ([f47e088](https://github.com/cloudflare/cloudflare-python/commit/f47e0885d02b32499cdb6e4428b6bf1ba775bf70))
* **api:** OpenAPI spec update via Stainless API ([#827](https://github.com/cloudflare/cloudflare-python/issues/827)) ([82a67f8](https://github.com/cloudflare/cloudflare-python/commit/82a67f8fe5be49f2db639f4f9d22a5b531272a2d))
* **api:** OpenAPI spec update via Stainless API ([#828](https://github.com/cloudflare/cloudflare-python/issues/828)) ([53c19b3](https://github.com/cloudflare/cloudflare-python/commit/53c19b3eaa76ce8cf8519f045abf6f7d3210a070))
* **api:** OpenAPI spec update via Stainless API ([#829](https://github.com/cloudflare/cloudflare-python/issues/829)) ([218645a](https://github.com/cloudflare/cloudflare-python/commit/218645a9acae1c15994b3c2d31bf570bf31fd4f0))
* **api:** OpenAPI spec update via Stainless API ([#830](https://github.com/cloudflare/cloudflare-python/issues/830)) ([8668e02](https://github.com/cloudflare/cloudflare-python/commit/8668e02b24f1e0363cf61f939264df634eeae1a4))
* **api:** OpenAPI spec update via Stainless API ([#831](https://github.com/cloudflare/cloudflare-python/issues/831)) ([442584f](https://github.com/cloudflare/cloudflare-python/commit/442584f708be371e7717030f50de9ba147f1f879))
* **api:** OpenAPI spec update via Stainless API ([#832](https://github.com/cloudflare/cloudflare-python/issues/832)) ([fff2454](https://github.com/cloudflare/cloudflare-python/commit/fff2454d959b7ee206f740e1134c268492d579c0))
* **api:** OpenAPI spec update via Stainless API ([#833](https://github.com/cloudflare/cloudflare-python/issues/833)) ([7ee6553](https://github.com/cloudflare/cloudflare-python/commit/7ee6553a4ce1f41f7d005e30aa9cf42edb2aa1a8))
* **api:** OpenAPI spec update via Stainless API ([#836](https://github.com/cloudflare/cloudflare-python/issues/836)) ([2d97be7](https://github.com/cloudflare/cloudflare-python/commit/2d97be7aa527f1bf80dd7ead3de6b717f342aa87))
* **api:** OpenAPI spec update via Stainless API ([#837](https://github.com/cloudflare/cloudflare-python/issues/837)) ([ed6a712](https://github.com/cloudflare/cloudflare-python/commit/ed6a712c10eefc6bc5e4668359cb0082624e8b4e))
* **api:** OpenAPI spec update via Stainless API ([#838](https://github.com/cloudflare/cloudflare-python/issues/838)) ([9bc4946](https://github.com/cloudflare/cloudflare-python/commit/9bc4946f7489b752a93654bc2ccdda85c2ae1816))
* **api:** OpenAPI spec update via Stainless API ([#839](https://github.com/cloudflare/cloudflare-python/issues/839)) ([f520ca5](https://github.com/cloudflare/cloudflare-python/commit/f520ca581ccd653787cb58ff4178f77e3dc22826))
* **api:** OpenAPI spec update via Stainless API ([#840](https://github.com/cloudflare/cloudflare-python/issues/840)) ([287bb9a](https://github.com/cloudflare/cloudflare-python/commit/287bb9a3b7f082a2a1203bf53d3d5aab5443332e))
* **api:** OpenAPI spec update via Stainless API ([#841](https://github.com/cloudflare/cloudflare-python/issues/841)) ([7a0162e](https://github.com/cloudflare/cloudflare-python/commit/7a0162e173c26d91afae0514599bb30037d87f12))
* **api:** OpenAPI spec update via Stainless API ([#842](https://github.com/cloudflare/cloudflare-python/issues/842)) ([943e7bf](https://github.com/cloudflare/cloudflare-python/commit/943e7bf32d74a101e690721cebbeb3e5cefca860))
* **api:** OpenAPI spec update via Stainless API ([#843](https://github.com/cloudflare/cloudflare-python/issues/843)) ([671030a](https://github.com/cloudflare/cloudflare-python/commit/671030ae276bb000db3796ef04a626d0bd4338df))
* **api:** OpenAPI spec update via Stainless API ([#844](https://github.com/cloudflare/cloudflare-python/issues/844)) ([79eab2f](https://github.com/cloudflare/cloudflare-python/commit/79eab2f86576f5b55e47620be9fbafb1e1fd0852))
* **api:** OpenAPI spec update via Stainless API ([#845](https://github.com/cloudflare/cloudflare-python/issues/845)) ([2d7391b](https://github.com/cloudflare/cloudflare-python/commit/2d7391be05780a67a1f84a4cb3e2cf7187b46c82))
* **api:** OpenAPI spec update via Stainless API ([#846](https://github.com/cloudflare/cloudflare-python/issues/846)) ([4d5d4bd](https://github.com/cloudflare/cloudflare-python/commit/4d5d4bd261eff4a436f6c4b2ac768a0fa38e04d1))
* **api:** OpenAPI spec update via Stainless API ([#847](https://github.com/cloudflare/cloudflare-python/issues/847)) ([33ca608](https://github.com/cloudflare/cloudflare-python/commit/33ca608d5ddc5da50231321e7289308d162f27ec))
* **api:** OpenAPI spec update via Stainless API ([#848](https://github.com/cloudflare/cloudflare-python/issues/848)) ([15c8441](https://github.com/cloudflare/cloudflare-python/commit/15c844182258ff2f0d010ee11ef6ebc05ce87f72))
* **api:** OpenAPI spec update via Stainless API ([#849](https://github.com/cloudflare/cloudflare-python/issues/849)) ([9966bb7](https://github.com/cloudflare/cloudflare-python/commit/9966bb71bc61f4aad7565573f640de02e24943df))
* **api:** OpenAPI spec update via Stainless API ([#850](https://github.com/cloudflare/cloudflare-python/issues/850)) ([3009046](https://github.com/cloudflare/cloudflare-python/commit/3009046a27c7966cb0ce01186c0d8acb7cfe3659))
* **api:** OpenAPI spec update via Stainless API ([#851](https://github.com/cloudflare/cloudflare-python/issues/851)) ([ce39f6a](https://github.com/cloudflare/cloudflare-python/commit/ce39f6aed053e6e2c771022c56f5f087cbf59f42))
* **api:** OpenAPI spec update via Stainless API ([#852](https://github.com/cloudflare/cloudflare-python/issues/852)) ([f48bf63](https://github.com/cloudflare/cloudflare-python/commit/f48bf6350d26ea58a9f0122112644ac031c22677))
* **api:** OpenAPI spec update via Stainless API ([#853](https://github.com/cloudflare/cloudflare-python/issues/853)) ([1c71964](https://github.com/cloudflare/cloudflare-python/commit/1c71964ca439e7d9df66e241bcb0fba0e747b1d2))
* **api:** OpenAPI spec update via Stainless API ([#854](https://github.com/cloudflare/cloudflare-python/issues/854)) ([8dca457](https://github.com/cloudflare/cloudflare-python/commit/8dca457d3413810a36aac11360f3a8ad1abc97b5))
* **api:** OpenAPI spec update via Stainless API ([#855](https://github.com/cloudflare/cloudflare-python/issues/855)) ([6048cc2](https://github.com/cloudflare/cloudflare-python/commit/6048cc2ac18e1d180a66ac405e3fd48cf829539a))
* **api:** OpenAPI spec update via Stainless API ([#856](https://github.com/cloudflare/cloudflare-python/issues/856)) ([0f546f5](https://github.com/cloudflare/cloudflare-python/commit/0f546f597ae97e5b584c526a967fd26dfe8c5e3b))
* **api:** OpenAPI spec update via Stainless API ([#857](https://github.com/cloudflare/cloudflare-python/issues/857)) ([96236a2](https://github.com/cloudflare/cloudflare-python/commit/96236a2dc34933de8b2c33cb0d2e6c5c49561d08))
* **api:** OpenAPI spec update via Stainless API ([#858](https://github.com/cloudflare/cloudflare-python/issues/858)) ([7896891](https://github.com/cloudflare/cloudflare-python/commit/789689195f9ca252ad900eead2afd79bcb49dae3))
* **api:** OpenAPI spec update via Stainless API ([#859](https://github.com/cloudflare/cloudflare-python/issues/859)) ([131db3e](https://github.com/cloudflare/cloudflare-python/commit/131db3e1b0f52edd381ac67dac65c477b867a503))
* **api:** OpenAPI spec update via Stainless API ([#860](https://github.com/cloudflare/cloudflare-python/issues/860)) ([baf75e2](https://github.com/cloudflare/cloudflare-python/commit/baf75e216f9f996d1ee4a004465cbdc36fa2d724))
* **api:** OpenAPI spec update via Stainless API ([#861](https://github.com/cloudflare/cloudflare-python/issues/861)) ([b6421e4](https://github.com/cloudflare/cloudflare-python/commit/b6421e4f37ee9f6a3b3f9ad356c4c0a2ebfac0ef))
* **api:** OpenAPI spec update via Stainless API ([#864](https://github.com/cloudflare/cloudflare-python/issues/864)) ([9c81cda](https://github.com/cloudflare/cloudflare-python/commit/9c81cdaaa7a8d3d2b3e9c0d237a5f777ebeb804a))
* **api:** OpenAPI spec update via Stainless API ([#865](https://github.com/cloudflare/cloudflare-python/issues/865)) ([eafefcd](https://github.com/cloudflare/cloudflare-python/commit/eafefcd3485bc7c932fa4a30c8cb9d3bb09f5517))
* **api:** OpenAPI spec update via Stainless API ([#866](https://github.com/cloudflare/cloudflare-python/issues/866)) ([4f83a03](https://github.com/cloudflare/cloudflare-python/commit/4f83a03df2bc9160476e97c98837a6d3cae01f1b))
* **api:** OpenAPI spec update via Stainless API ([#867](https://github.com/cloudflare/cloudflare-python/issues/867)) ([09f9f1f](https://github.com/cloudflare/cloudflare-python/commit/09f9f1f6f4572b35eb043f85cd2d2edca8e2dd47))
* **api:** OpenAPI spec update via Stainless API ([#868](https://github.com/cloudflare/cloudflare-python/issues/868)) ([50facab](https://github.com/cloudflare/cloudflare-python/commit/50facab4f812941e1242e652b6789fb02dea0bf6))
* **api:** OpenAPI spec update via Stainless API ([#869](https://github.com/cloudflare/cloudflare-python/issues/869)) ([db82249](https://github.com/cloudflare/cloudflare-python/commit/db8224984433842bb3d267be303cb2e4f75731ae))
* **api:** OpenAPI spec update via Stainless API ([#870](https://github.com/cloudflare/cloudflare-python/issues/870)) ([57e73e5](https://github.com/cloudflare/cloudflare-python/commit/57e73e5f475d547bc6c383759d84eef590570265))
* **api:** OpenAPI spec update via Stainless API ([#871](https://github.com/cloudflare/cloudflare-python/issues/871)) ([0d5f2a9](https://github.com/cloudflare/cloudflare-python/commit/0d5f2a92b0355c0dbfc5e4998936c63034e26fa1))
* **api:** OpenAPI spec update via Stainless API ([#872](https://github.com/cloudflare/cloudflare-python/issues/872)) ([7a883a3](https://github.com/cloudflare/cloudflare-python/commit/7a883a3af3ae930a5d54192d3659c984b87b0c45))
* **api:** OpenAPI spec update via Stainless API ([#873](https://github.com/cloudflare/cloudflare-python/issues/873)) ([fd420da](https://github.com/cloudflare/cloudflare-python/commit/fd420dab47712333a017cb157d5d9b02fec4feba))
* **api:** OpenAPI spec update via Stainless API ([#874](https://github.com/cloudflare/cloudflare-python/issues/874)) ([d05b083](https://github.com/cloudflare/cloudflare-python/commit/d05b083904538968e1d3f40e88b819ea16f1d259))
* **api:** OpenAPI spec update via Stainless API ([#875](https://github.com/cloudflare/cloudflare-python/issues/875)) ([4944d40](https://github.com/cloudflare/cloudflare-python/commit/4944d404c55c05d059a7b8dbb4ccf90fe4d7c714))
* **api:** OpenAPI spec update via Stainless API ([#876](https://github.com/cloudflare/cloudflare-python/issues/876)) ([8f28f6c](https://github.com/cloudflare/cloudflare-python/commit/8f28f6cafbaf9cea72e6f2345d4ec861b08b5700))
* **api:** OpenAPI spec update via Stainless API ([#877](https://github.com/cloudflare/cloudflare-python/issues/877)) ([b0a46c0](https://github.com/cloudflare/cloudflare-python/commit/b0a46c09fe8c80c22b02434b01193a1536321c9f))
* **api:** OpenAPI spec update via Stainless API ([#878](https://github.com/cloudflare/cloudflare-python/issues/878)) ([306f8a4](https://github.com/cloudflare/cloudflare-python/commit/306f8a4fa860428042d6e144e9f633325836c490))
* **api:** OpenAPI spec update via Stainless API ([#879](https://github.com/cloudflare/cloudflare-python/issues/879)) ([017c740](https://github.com/cloudflare/cloudflare-python/commit/017c740e7c372cd79590edb64b5434fb2df8aa61))
* **api:** OpenAPI spec update via Stainless API ([#880](https://github.com/cloudflare/cloudflare-python/issues/880)) ([fdbc41b](https://github.com/cloudflare/cloudflare-python/commit/fdbc41b6f8ed81836e45def67becb4dc17910fc6))
* **api:** OpenAPI spec update via Stainless API ([#881](https://github.com/cloudflare/cloudflare-python/issues/881)) ([a54ba22](https://github.com/cloudflare/cloudflare-python/commit/a54ba22cbd417bc28ff96635c9a6e673de2f02b6))
* **api:** OpenAPI spec update via Stainless API ([#882](https://github.com/cloudflare/cloudflare-python/issues/882)) ([be7f95b](https://github.com/cloudflare/cloudflare-python/commit/be7f95b936c4664abf46db13afc5ca13e94baa26))
* **api:** OpenAPI spec update via Stainless API ([#883](https://github.com/cloudflare/cloudflare-python/issues/883)) ([2f8cee5](https://github.com/cloudflare/cloudflare-python/commit/2f8cee56e4505a5d9d4b258551fd14e559751062))
* **api:** OpenAPI spec update via Stainless API ([#884](https://github.com/cloudflare/cloudflare-python/issues/884)) ([0a5bff5](https://github.com/cloudflare/cloudflare-python/commit/0a5bff5ef8bb33e91847dc06e27cd64c25a3d366))
* **api:** OpenAPI spec update via Stainless API ([#885](https://github.com/cloudflare/cloudflare-python/issues/885)) ([142d257](https://github.com/cloudflare/cloudflare-python/commit/142d257f4487a91f424c34b9c06c45efe1dfbcd9))
* **api:** OpenAPI spec update via Stainless API ([#886](https://github.com/cloudflare/cloudflare-python/issues/886)) ([78c7e25](https://github.com/cloudflare/cloudflare-python/commit/78c7e25e85316d7529d76bed2c75a47476337ebb))
* **api:** OpenAPI spec update via Stainless API ([#887](https://github.com/cloudflare/cloudflare-python/issues/887)) ([561f2c0](https://github.com/cloudflare/cloudflare-python/commit/561f2c0b649394d493363915c97714e39fc2a011))
* **api:** OpenAPI spec update via Stainless API ([#888](https://github.com/cloudflare/cloudflare-python/issues/888)) ([21b7830](https://github.com/cloudflare/cloudflare-python/commit/21b7830e1b36b653ba670f7584da0c57dd515704))
* **api:** OpenAPI spec update via Stainless API ([#889](https://github.com/cloudflare/cloudflare-python/issues/889)) ([77175b0](https://github.com/cloudflare/cloudflare-python/commit/77175b0d230954b2f3cd31d12af45b5f022e3c3f))
* **api:** OpenAPI spec update via Stainless API ([#890](https://github.com/cloudflare/cloudflare-python/issues/890)) ([1158194](https://github.com/cloudflare/cloudflare-python/commit/11581943445a1858adc8cb003764bdf52b1d8319))
* **api:** OpenAPI spec update via Stainless API ([#891](https://github.com/cloudflare/cloudflare-python/issues/891)) ([6e2115a](https://github.com/cloudflare/cloudflare-python/commit/6e2115adddba8d6764013bc377e4264e74553c96))
* **api:** OpenAPI spec update via Stainless API ([#892](https://github.com/cloudflare/cloudflare-python/issues/892)) ([0330dce](https://github.com/cloudflare/cloudflare-python/commit/0330dce9a9dc3ebf88c74e7b1f73dab4cd927550))
* **api:** OpenAPI spec update via Stainless API ([#893](https://github.com/cloudflare/cloudflare-python/issues/893)) ([b22ba08](https://github.com/cloudflare/cloudflare-python/commit/b22ba085dffb57dc8540e88e250655e23a0e6c4e))
* **api:** OpenAPI spec update via Stainless API ([#894](https://github.com/cloudflare/cloudflare-python/issues/894)) ([8140735](https://github.com/cloudflare/cloudflare-python/commit/814073556826dcf850c9066b40dbb6a186a55b29))
* **api:** OpenAPI spec update via Stainless API ([#895](https://github.com/cloudflare/cloudflare-python/issues/895)) ([547a922](https://github.com/cloudflare/cloudflare-python/commit/547a922d645ba30f18fda20308cec11a00605295))
* **api:** OpenAPI spec update via Stainless API ([#896](https://github.com/cloudflare/cloudflare-python/issues/896)) ([7067513](https://github.com/cloudflare/cloudflare-python/commit/706751326205e3272f1d3e5e2ae60c6555c18b72))
* **api:** OpenAPI spec update via Stainless API ([#897](https://github.com/cloudflare/cloudflare-python/issues/897)) ([ec1cce1](https://github.com/cloudflare/cloudflare-python/commit/ec1cce1022b73726a50bcd19f518c47a2f7f90d1))
* **api:** OpenAPI spec update via Stainless API ([#898](https://github.com/cloudflare/cloudflare-python/issues/898)) ([ee63e1e](https://github.com/cloudflare/cloudflare-python/commit/ee63e1eabd0ded4e2b0d66f7be3b4d3fdc73454a))
* **api:** OpenAPI spec update via Stainless API ([#899](https://github.com/cloudflare/cloudflare-python/issues/899)) ([f7761eb](https://github.com/cloudflare/cloudflare-python/commit/f7761ebf84cf5a60e6c2b1443e34104e3c65b06b))
* **api:** OpenAPI spec update via Stainless API ([#900](https://github.com/cloudflare/cloudflare-python/issues/900)) ([d61c9a1](https://github.com/cloudflare/cloudflare-python/commit/d61c9a1401a1d200fdaa850a1e4393dd60159bdc))
* **api:** OpenAPI spec update via Stainless API ([#901](https://github.com/cloudflare/cloudflare-python/issues/901)) ([0c82790](https://github.com/cloudflare/cloudflare-python/commit/0c827900578fa4ca1f790b7dddd1e93090ceaa6a))
* **api:** OpenAPI spec update via Stainless API ([#902](https://github.com/cloudflare/cloudflare-python/issues/902)) ([36f10ac](https://github.com/cloudflare/cloudflare-python/commit/36f10acb46a80d69906018baaad28c5c07299da0))
* **api:** OpenAPI spec update via Stainless API ([#903](https://github.com/cloudflare/cloudflare-python/issues/903)) ([a1c451e](https://github.com/cloudflare/cloudflare-python/commit/a1c451e77848fc90c5bcb0cbb7e681d6df8611a6))
* **api:** OpenAPI spec update via Stainless API ([#904](https://github.com/cloudflare/cloudflare-python/issues/904)) ([73c1c10](https://github.com/cloudflare/cloudflare-python/commit/73c1c103a90c77f85d548d93478a39412f0e7647))
* **api:** OpenAPI spec update via Stainless API ([#905](https://github.com/cloudflare/cloudflare-python/issues/905)) ([fe3c0e9](https://github.com/cloudflare/cloudflare-python/commit/fe3c0e9aaf50b1376da4159da12f03134b1b1d4d))
* **api:** OpenAPI spec update via Stainless API ([#906](https://github.com/cloudflare/cloudflare-python/issues/906)) ([637480d](https://github.com/cloudflare/cloudflare-python/commit/637480d143b5f2f77226b84d88a3b283733367bf))
* **api:** OpenAPI spec update via Stainless API ([#907](https://github.com/cloudflare/cloudflare-python/issues/907)) ([1716baf](https://github.com/cloudflare/cloudflare-python/commit/1716bafadaba2a6fc8511f0cafb000ee33d661ba))
* **api:** OpenAPI spec update via Stainless API ([#908](https://github.com/cloudflare/cloudflare-python/issues/908)) ([392e54f](https://github.com/cloudflare/cloudflare-python/commit/392e54fb43bf148da0f1686cb8e777135c96d106))
* **api:** OpenAPI spec update via Stainless API ([#909](https://github.com/cloudflare/cloudflare-python/issues/909)) ([f9ea911](https://github.com/cloudflare/cloudflare-python/commit/f9ea911f67fe67ecdc9dd7cbb9611db3a777cd95))
* **api:** OpenAPI spec update via Stainless API ([#910](https://github.com/cloudflare/cloudflare-python/issues/910)) ([cef0cea](https://github.com/cloudflare/cloudflare-python/commit/cef0cea6c48a6b3af2c3da8ece583cf5cef347c8))
* **api:** OpenAPI spec update via Stainless API ([#911](https://github.com/cloudflare/cloudflare-python/issues/911)) ([92b2ce3](https://github.com/cloudflare/cloudflare-python/commit/92b2ce3b9b1800491f3e82e109d0daa3ef8624c1))
* **api:** OpenAPI spec update via Stainless API ([#913](https://github.com/cloudflare/cloudflare-python/issues/913)) ([7600ef4](https://github.com/cloudflare/cloudflare-python/commit/7600ef4404439ad88e907cfbc906df3f295f92b4))
* **api:** OpenAPI spec update via Stainless API ([#914](https://github.com/cloudflare/cloudflare-python/issues/914)) ([64e3e72](https://github.com/cloudflare/cloudflare-python/commit/64e3e727948bb198791c83e0eab875729a213ca8))
* **api:** OpenAPI spec update via Stainless API ([#915](https://github.com/cloudflare/cloudflare-python/issues/915)) ([e94d9f7](https://github.com/cloudflare/cloudflare-python/commit/e94d9f7e8a238b5706f65db4bb7e83cc0db7aedb))
* **api:** OpenAPI spec update via Stainless API ([#916](https://github.com/cloudflare/cloudflare-python/issues/916)) ([6dc52de](https://github.com/cloudflare/cloudflare-python/commit/6dc52de9b04efdf2f0a09731f7d9fd262a87cdd7))
* **api:** OpenAPI spec update via Stainless API ([#917](https://github.com/cloudflare/cloudflare-python/issues/917)) ([5d522b4](https://github.com/cloudflare/cloudflare-python/commit/5d522b4a3b7a5b8c1dcc48b7e19bcc86570ad0c1))
* **api:** OpenAPI spec update via Stainless API ([#918](https://github.com/cloudflare/cloudflare-python/issues/918)) ([598f17d](https://github.com/cloudflare/cloudflare-python/commit/598f17dc09f2bc1eba21732d658aff91092ad38f))
* **api:** OpenAPI spec update via Stainless API ([#919](https://github.com/cloudflare/cloudflare-python/issues/919)) ([8c02be4](https://github.com/cloudflare/cloudflare-python/commit/8c02be4d02578daa36bb64a06f3ecc5e6d1e93a6))
* **api:** OpenAPI spec update via Stainless API ([#920](https://github.com/cloudflare/cloudflare-python/issues/920)) ([3f3c410](https://github.com/cloudflare/cloudflare-python/commit/3f3c410cc465de67bf4a353cfe18b3d29fc8524a))
* **api:** OpenAPI spec update via Stainless API ([#921](https://github.com/cloudflare/cloudflare-python/issues/921)) ([9c78797](https://github.com/cloudflare/cloudflare-python/commit/9c787974347ea014457389007bc6f9f6397306e3))
* **api:** OpenAPI spec update via Stainless API ([#922](https://github.com/cloudflare/cloudflare-python/issues/922)) ([4f81e3a](https://github.com/cloudflare/cloudflare-python/commit/4f81e3a49b56512c4258c33a5aa9872b8362842b))
* **api:** OpenAPI spec update via Stainless API ([#924](https://github.com/cloudflare/cloudflare-python/issues/924)) ([a19a006](https://github.com/cloudflare/cloudflare-python/commit/a19a00632f6f635bad9789a9021dc5f006c3d580))
* **api:** OpenAPI spec update via Stainless API ([#925](https://github.com/cloudflare/cloudflare-python/issues/925)) ([ff97dd5](https://github.com/cloudflare/cloudflare-python/commit/ff97dd5b0cd64672a0a63102396a2fbfc04a3cb8))
* **api:** OpenAPI spec update via Stainless API ([#926](https://github.com/cloudflare/cloudflare-python/issues/926)) ([02aeaab](https://github.com/cloudflare/cloudflare-python/commit/02aeaabae3c68c8f46570d9dbff8f5c72b271093))
* **api:** OpenAPI spec update via Stainless API ([#927](https://github.com/cloudflare/cloudflare-python/issues/927)) ([74f9017](https://github.com/cloudflare/cloudflare-python/commit/74f90177e7343e27868c0b6cfef297254cdaa41f))
* **api:** OpenAPI spec update via Stainless API ([#928](https://github.com/cloudflare/cloudflare-python/issues/928)) ([113cb5b](https://github.com/cloudflare/cloudflare-python/commit/113cb5b2690caf2ec4dc37986ebc1a5849e365d2))
* **api:** OpenAPI spec update via Stainless API ([#929](https://github.com/cloudflare/cloudflare-python/issues/929)) ([4198b88](https://github.com/cloudflare/cloudflare-python/commit/4198b88ddc5f68bf8a433bc57f70bf4d55e6631e))
* **api:** OpenAPI spec update via Stainless API ([#930](https://github.com/cloudflare/cloudflare-python/issues/930)) ([5384210](https://github.com/cloudflare/cloudflare-python/commit/53842105e14b0bbed52311da07a5c7396fe09e03))
* **api:** OpenAPI spec update via Stainless API ([#931](https://github.com/cloudflare/cloudflare-python/issues/931)) ([912276c](https://github.com/cloudflare/cloudflare-python/commit/912276c1fd9a39bd0bba3e79f809af55122488ff))
* **api:** OpenAPI spec update via Stainless API ([#932](https://github.com/cloudflare/cloudflare-python/issues/932)) ([a1758ad](https://github.com/cloudflare/cloudflare-python/commit/a1758adc9d2920cc77be660f8d2ae15be0a91b68))
* **api:** OpenAPI spec update via Stainless API ([#933](https://github.com/cloudflare/cloudflare-python/issues/933)) ([02fe287](https://github.com/cloudflare/cloudflare-python/commit/02fe287f003629a048370f66b452b4875f1f593f))
* **api:** OpenAPI spec update via Stainless API ([#934](https://github.com/cloudflare/cloudflare-python/issues/934)) ([a1af91e](https://github.com/cloudflare/cloudflare-python/commit/a1af91e7e01b6e610d12f64346c5c1335c6e76c5))
* **api:** OpenAPI spec update via Stainless API ([#935](https://github.com/cloudflare/cloudflare-python/issues/935)) ([3a93f41](https://github.com/cloudflare/cloudflare-python/commit/3a93f412ba0bd69443b91c2e2c4609eb0c1ad82f))
* **api:** OpenAPI spec update via Stainless API ([#936](https://github.com/cloudflare/cloudflare-python/issues/936)) ([b852f70](https://github.com/cloudflare/cloudflare-python/commit/b852f702de447c36d347fac54b08ee052b4803f5))
* **api:** OpenAPI spec update via Stainless API ([#937](https://github.com/cloudflare/cloudflare-python/issues/937)) ([e1195ac](https://github.com/cloudflare/cloudflare-python/commit/e1195acc48a21dec20c5e59da1a3ea5263ca9f47))
* **api:** OpenAPI spec update via Stainless API ([#938](https://github.com/cloudflare/cloudflare-python/issues/938)) ([bd703b4](https://github.com/cloudflare/cloudflare-python/commit/bd703b43af9642113eb06b19934055dc8c00a251))
* **api:** OpenAPI spec update via Stainless API ([#939](https://github.com/cloudflare/cloudflare-python/issues/939)) ([ef6191f](https://github.com/cloudflare/cloudflare-python/commit/ef6191f69de92028baaa4229db1bc7f6b001f3e5))
* **api:** OpenAPI spec update via Stainless API ([#940](https://github.com/cloudflare/cloudflare-python/issues/940)) ([14b0f66](https://github.com/cloudflare/cloudflare-python/commit/14b0f6621fde28becf1e808db62fbff4dd5b0d3c))
* **api:** OpenAPI spec update via Stainless API ([#941](https://github.com/cloudflare/cloudflare-python/issues/941)) ([9da9ede](https://github.com/cloudflare/cloudflare-python/commit/9da9ede896cbed33dab7b6c94be84c8c9669508a))
* **api:** OpenAPI spec update via Stainless API ([#942](https://github.com/cloudflare/cloudflare-python/issues/942)) ([cb14149](https://github.com/cloudflare/cloudflare-python/commit/cb1414919426a182bdd69c42bf739c2b8ae31295))
* **api:** OpenAPI spec update via Stainless API ([#943](https://github.com/cloudflare/cloudflare-python/issues/943)) ([72884ce](https://github.com/cloudflare/cloudflare-python/commit/72884ce88dbb895fe462582ea9d949f079569e7e))
* **api:** OpenAPI spec update via Stainless API ([#944](https://github.com/cloudflare/cloudflare-python/issues/944)) ([d621200](https://github.com/cloudflare/cloudflare-python/commit/d62120038551a25bb438529ea4106aa8b9c9e1ac))
* **api:** OpenAPI spec update via Stainless API ([#945](https://github.com/cloudflare/cloudflare-python/issues/945)) ([5ba6aa2](https://github.com/cloudflare/cloudflare-python/commit/5ba6aa2fdcdafdef77a6bde34245383093d85e38))
* **api:** OpenAPI spec update via Stainless API ([#946](https://github.com/cloudflare/cloudflare-python/issues/946)) ([ba3959a](https://github.com/cloudflare/cloudflare-python/commit/ba3959a51ffcb40e2e1a5d34ee96ec1875bea4cd))
* **api:** OpenAPI spec update via Stainless API ([#947](https://github.com/cloudflare/cloudflare-python/issues/947)) ([efcc9eb](https://github.com/cloudflare/cloudflare-python/commit/efcc9ebccaf23f036ffa5e569aa74042c709fd64))
* **api:** OpenAPI spec update via Stainless API ([#948](https://github.com/cloudflare/cloudflare-python/issues/948)) ([c90d052](https://github.com/cloudflare/cloudflare-python/commit/c90d052713e311b792f2e8d6c1081aef615e92e8))
* **api:** OpenAPI spec update via Stainless API ([#949](https://github.com/cloudflare/cloudflare-python/issues/949)) ([7826536](https://github.com/cloudflare/cloudflare-python/commit/78265361b34ab207c70f5c9a6a43d9801a8b96c5))
* **api:** OpenAPI spec update via Stainless API ([#950](https://github.com/cloudflare/cloudflare-python/issues/950)) ([00bf600](https://github.com/cloudflare/cloudflare-python/commit/00bf60078f7158b263e7be34f56c1dff60fe518c))
* **api:** OpenAPI spec update via Stainless API ([#951](https://github.com/cloudflare/cloudflare-python/issues/951)) ([39e0aa0](https://github.com/cloudflare/cloudflare-python/commit/39e0aa0787ac55a1e7da6616724cbf4fde261bbe))
* **api:** OpenAPI spec update via Stainless API ([#952](https://github.com/cloudflare/cloudflare-python/issues/952)) ([7db30f1](https://github.com/cloudflare/cloudflare-python/commit/7db30f1a64bf0564027e0577cf992bef4c752b75))
* **api:** OpenAPI spec update via Stainless API ([#953](https://github.com/cloudflare/cloudflare-python/issues/953)) ([1b6e7fb](https://github.com/cloudflare/cloudflare-python/commit/1b6e7fb5063b1c13cc11c3f33d34baf62e77a782))
* **api:** OpenAPI spec update via Stainless API ([#954](https://github.com/cloudflare/cloudflare-python/issues/954)) ([1a54c89](https://github.com/cloudflare/cloudflare-python/commit/1a54c89f03b210722717e09169d4ffd07f6ef461))
* **api:** OpenAPI spec update via Stainless API ([#955](https://github.com/cloudflare/cloudflare-python/issues/955)) ([3062da9](https://github.com/cloudflare/cloudflare-python/commit/3062da94071e16c97847144b5cbec16b481a0b50))
* **api:** OpenAPI spec update via Stainless API ([#956](https://github.com/cloudflare/cloudflare-python/issues/956)) ([1755024](https://github.com/cloudflare/cloudflare-python/commit/1755024b6ff5d16c49b801f6b82addecc140ec36))
* **api:** OpenAPI spec update via Stainless API ([#957](https://github.com/cloudflare/cloudflare-python/issues/957)) ([da57903](https://github.com/cloudflare/cloudflare-python/commit/da5790328894a566ced0878f3b2e6d70ac27cfcd))
* **api:** OpenAPI spec update via Stainless API ([#958](https://github.com/cloudflare/cloudflare-python/issues/958)) ([578652c](https://github.com/cloudflare/cloudflare-python/commit/578652c4ac86d756a965431bbfac7d9485983a65))
* **api:** OpenAPI spec update via Stainless API ([#959](https://github.com/cloudflare/cloudflare-python/issues/959)) ([9911e8a](https://github.com/cloudflare/cloudflare-python/commit/9911e8a5ae9c075129174b9a87f057c39ca2dfca))
* **api:** OpenAPI spec update via Stainless API ([#960](https://github.com/cloudflare/cloudflare-python/issues/960)) ([f3cd3a0](https://github.com/cloudflare/cloudflare-python/commit/f3cd3a0e495e843468505ccdb9716a9cc330b785))
* **api:** OpenAPI spec update via Stainless API ([#961](https://github.com/cloudflare/cloudflare-python/issues/961)) ([3900806](https://github.com/cloudflare/cloudflare-python/commit/390080678ba70c628de15912eed8b4609436796e))
* **api:** OpenAPI spec update via Stainless API ([#962](https://github.com/cloudflare/cloudflare-python/issues/962)) ([e272f2d](https://github.com/cloudflare/cloudflare-python/commit/e272f2d2f3f59d61619ccf848085503ccaebfb06))
* **api:** OpenAPI spec update via Stainless API ([#964](https://github.com/cloudflare/cloudflare-python/issues/964)) ([66380bd](https://github.com/cloudflare/cloudflare-python/commit/66380bd32051b0f2a8ab1a5bcde8fa2973c546d7))
* **api:** OpenAPI spec update via Stainless API ([#965](https://github.com/cloudflare/cloudflare-python/issues/965)) ([6adbe9a](https://github.com/cloudflare/cloudflare-python/commit/6adbe9ad9f873f7ed67a46b412d310995947810a))
* **api:** OpenAPI spec update via Stainless API ([#966](https://github.com/cloudflare/cloudflare-python/issues/966)) ([e8189fd](https://github.com/cloudflare/cloudflare-python/commit/e8189fd35144f716a5b55dfe26194abda2f00e13))
* **api:** OpenAPI spec update via Stainless API ([#967](https://github.com/cloudflare/cloudflare-python/issues/967)) ([a4c88df](https://github.com/cloudflare/cloudflare-python/commit/a4c88dfb7e357ff1a44da1e6d75bfe05911fb577))
* **api:** OpenAPI spec update via Stainless API ([#968](https://github.com/cloudflare/cloudflare-python/issues/968)) ([cefb09f](https://github.com/cloudflare/cloudflare-python/commit/cefb09fd18869c7a25a6b02c92b489056d510f87))
* **api:** OpenAPI spec update via Stainless API ([#969](https://github.com/cloudflare/cloudflare-python/issues/969)) ([71e97aa](https://github.com/cloudflare/cloudflare-python/commit/71e97aa998ff64ea105d88198f981fb9ffcfae71))
* **api:** OpenAPI spec update via Stainless API ([#970](https://github.com/cloudflare/cloudflare-python/issues/970)) ([9ced3bb](https://github.com/cloudflare/cloudflare-python/commit/9ced3bb626f729053d508b37e233fac9df9ed909))
* **api:** OpenAPI spec update via Stainless API ([#971](https://github.com/cloudflare/cloudflare-python/issues/971)) ([843c4ab](https://github.com/cloudflare/cloudflare-python/commit/843c4ab7b0fbd684d1a90b94a4af5060d308f439))
* **api:** OpenAPI spec update via Stainless API ([#972](https://github.com/cloudflare/cloudflare-python/issues/972)) ([187d46d](https://github.com/cloudflare/cloudflare-python/commit/187d46db1fc70b7031f3d0c63569f3d49c1ea9de))
* **api:** OpenAPI spec update via Stainless API ([#973](https://github.com/cloudflare/cloudflare-python/issues/973)) ([568efe9](https://github.com/cloudflare/cloudflare-python/commit/568efe921e631808baa64520df55692e351db1ce))
* **api:** OpenAPI spec update via Stainless API ([#974](https://github.com/cloudflare/cloudflare-python/issues/974)) ([edccbd6](https://github.com/cloudflare/cloudflare-python/commit/edccbd62ef420f8a3d3fea10006e728fbaa90194))
* **api:** OpenAPI spec update via Stainless API ([#975](https://github.com/cloudflare/cloudflare-python/issues/975)) ([46f1cc1](https://github.com/cloudflare/cloudflare-python/commit/46f1cc127ba7a692d3fbd9ecabfc469b7c551a41))
* **api:** OpenAPI spec update via Stainless API ([#976](https://github.com/cloudflare/cloudflare-python/issues/976)) ([b4a7375](https://github.com/cloudflare/cloudflare-python/commit/b4a7375244c24f9635fec7a075567f0bdcd1ca2d))
* **api:** OpenAPI spec update via Stainless API ([#977](https://github.com/cloudflare/cloudflare-python/issues/977)) ([816c7b3](https://github.com/cloudflare/cloudflare-python/commit/816c7b3eaf99b4bad259a1434a07d51784fa0db7))
* **api:** OpenAPI spec update via Stainless API ([#978](https://github.com/cloudflare/cloudflare-python/issues/978)) ([2d44575](https://github.com/cloudflare/cloudflare-python/commit/2d44575915b107e5a829a869d1fc589b2d6b231b))
* **api:** OpenAPI spec update via Stainless API ([#979](https://github.com/cloudflare/cloudflare-python/issues/979)) ([c57c906](https://github.com/cloudflare/cloudflare-python/commit/c57c9060afa88e36970657fc9721c743f9b013d8))
* **api:** OpenAPI spec update via Stainless API ([#980](https://github.com/cloudflare/cloudflare-python/issues/980)) ([9742593](https://github.com/cloudflare/cloudflare-python/commit/974259348041aee050a3b00ba4f05309dd831280))
* **api:** OpenAPI spec update via Stainless API ([#981](https://github.com/cloudflare/cloudflare-python/issues/981)) ([8543fae](https://github.com/cloudflare/cloudflare-python/commit/8543fae03e0d0e700c198cf571df5f0441875a42))
* **api:** OpenAPI spec update via Stainless API ([#982](https://github.com/cloudflare/cloudflare-python/issues/982)) ([04cd78a](https://github.com/cloudflare/cloudflare-python/commit/04cd78a2fb2db9cea0fa2e7481cf88f7e8dacf43))
* **api:** OpenAPI spec update via Stainless API ([#983](https://github.com/cloudflare/cloudflare-python/issues/983)) ([06307a8](https://github.com/cloudflare/cloudflare-python/commit/06307a82040a4d26f2da6de687f9f9fcef220505))
* **api:** OpenAPI spec update via Stainless API ([#984](https://github.com/cloudflare/cloudflare-python/issues/984)) ([c702343](https://github.com/cloudflare/cloudflare-python/commit/c7023433bda54769e048b2e9f106d42e9296474e))
* **api:** OpenAPI spec update via Stainless API ([#985](https://github.com/cloudflare/cloudflare-python/issues/985)) ([6ee5e16](https://github.com/cloudflare/cloudflare-python/commit/6ee5e162f922d90b1006641505edb8284c334bf4))
* **api:** OpenAPI spec update via Stainless API ([#986](https://github.com/cloudflare/cloudflare-python/issues/986)) ([4f82091](https://github.com/cloudflare/cloudflare-python/commit/4f82091a8bcd193f25ce42b3e505d052425d9b3b))
* **api:** OpenAPI spec update via Stainless API ([#987](https://github.com/cloudflare/cloudflare-python/issues/987)) ([b1e3549](https://github.com/cloudflare/cloudflare-python/commit/b1e35493ea6456711b912450eb05f2cc28bc2a2e))
* **api:** OpenAPI spec update via Stainless API ([#988](https://github.com/cloudflare/cloudflare-python/issues/988)) ([1be11e8](https://github.com/cloudflare/cloudflare-python/commit/1be11e847dbb0966c7a2821a5faaea7bcf16f622))
* **api:** OpenAPI spec update via Stainless API ([#989](https://github.com/cloudflare/cloudflare-python/issues/989)) ([d8131ea](https://github.com/cloudflare/cloudflare-python/commit/d8131eaecc741a1f4b6b8498965bd39b4e6f2abc))
* **api:** OpenAPI spec update via Stainless API ([#990](https://github.com/cloudflare/cloudflare-python/issues/990)) ([cc76cff](https://github.com/cloudflare/cloudflare-python/commit/cc76cffbc92ab4a7c88108459723b19be60b6fd5))
* **api:** OpenAPI spec update via Stainless API ([#991](https://github.com/cloudflare/cloudflare-python/issues/991)) ([0d3feac](https://github.com/cloudflare/cloudflare-python/commit/0d3feacc6e64117014242505b3b9d4222b5cc471))
* **api:** OpenAPI spec update via Stainless API ([#992](https://github.com/cloudflare/cloudflare-python/issues/992)) ([05e0b92](https://github.com/cloudflare/cloudflare-python/commit/05e0b92bd3b15a1a89e6c390046c027cb87fa6fd))
* **api:** OpenAPI spec update via Stainless API ([#993](https://github.com/cloudflare/cloudflare-python/issues/993)) ([9cb5cd7](https://github.com/cloudflare/cloudflare-python/commit/9cb5cd7d018e59fbc6d2c069932cb222aaa81377))
* **api:** OpenAPI spec update via Stainless API ([#994](https://github.com/cloudflare/cloudflare-python/issues/994)) ([349941a](https://github.com/cloudflare/cloudflare-python/commit/349941a0f10e78688bec3cac9cab06fa22d13b68))
* **api:** update via SDK Studio ([#1011](https://github.com/cloudflare/cloudflare-python/issues/1011)) ([6a74ae1](https://github.com/cloudflare/cloudflare-python/commit/6a74ae12a6920b8572d331367774bba1a11d9966))
* **api:** update via SDK Studio ([#726](https://github.com/cloudflare/cloudflare-python/issues/726)) ([cb61101](https://github.com/cloudflare/cloudflare-python/commit/cb61101d98a02f77a21e538964b193dc33d2e9a3))
* **api:** update via SDK Studio ([#775](https://github.com/cloudflare/cloudflare-python/issues/775)) ([c8f72ed](https://github.com/cloudflare/cloudflare-python/commit/c8f72ed706ea5af7bade55a7277ce7f7867ec43a))
* **api:** update via SDK Studio ([#778](https://github.com/cloudflare/cloudflare-python/issues/778)) ([5ffaecc](https://github.com/cloudflare/cloudflare-python/commit/5ffaecc6e0a404a3df2a65d088ab500e46027256))
* **api:** update via SDK Studio ([#782](https://github.com/cloudflare/cloudflare-python/issues/782)) ([c8dc5e3](https://github.com/cloudflare/cloudflare-python/commit/c8dc5e30a180643fbf269ce5cbb276d91db36373))
* **api:** update via SDK Studio ([#783](https://github.com/cloudflare/cloudflare-python/issues/783)) ([f30af85](https://github.com/cloudflare/cloudflare-python/commit/f30af8597b0de54d7ca199a713e7e66f7fc16ec5))
* **api:** update via SDK Studio ([#784](https://github.com/cloudflare/cloudflare-python/issues/784)) ([547f900](https://github.com/cloudflare/cloudflare-python/commit/547f900a651274f74fa778bb26b12b5492179775))
* **api:** update via SDK Studio ([#809](https://github.com/cloudflare/cloudflare-python/issues/809)) ([9d23770](https://github.com/cloudflare/cloudflare-python/commit/9d23770ed3153efe957cb14a51c6bdf9545a2af7))
* **api:** update via SDK Studio ([#834](https://github.com/cloudflare/cloudflare-python/issues/834)) ([11bb6dd](https://github.com/cloudflare/cloudflare-python/commit/11bb6dd69fb5b3e8f872056580da76f62b2a2852))
* **api:** update via SDK Studio ([#835](https://github.com/cloudflare/cloudflare-python/issues/835)) ([df5ef97](https://github.com/cloudflare/cloudflare-python/commit/df5ef97507b50a14aefafd0d908ce703ae7ca075))
* **api:** update via SDK Studio ([#862](https://github.com/cloudflare/cloudflare-python/issues/862)) ([8c548f7](https://github.com/cloudflare/cloudflare-python/commit/8c548f7bb0b4447f013db23642bfaff5357d5244))
* **api:** update via SDK Studio ([#863](https://github.com/cloudflare/cloudflare-python/issues/863)) ([992e3d6](https://github.com/cloudflare/cloudflare-python/commit/992e3d68e7e40ae34819190a7deb9ef9b63d97ac))
* **api:** update via SDK Studio ([#912](https://github.com/cloudflare/cloudflare-python/issues/912)) ([03507c5](https://github.com/cloudflare/cloudflare-python/commit/03507c5c9172bb669b25ba6ba81737b8c5f8da17))
* **api:** update via SDK Studio ([#923](https://github.com/cloudflare/cloudflare-python/issues/923)) ([980ac6d](https://github.com/cloudflare/cloudflare-python/commit/980ac6dd9ed7bc345c36fd112f2be169870680ec))
* **api:** update via SDK Studio ([#963](https://github.com/cloudflare/cloudflare-python/issues/963)) ([e51ae76](https://github.com/cloudflare/cloudflare-python/commit/e51ae76cb5230e3c28f24e47ab3fa7139dc6f23c))
* **api:** update via SDK Studio ([#995](https://github.com/cloudflare/cloudflare-python/issues/995)) ([3de5454](https://github.com/cloudflare/cloudflare-python/commit/3de54540a0c98b9069eb2d61e7a2aafd76270223))
* **api:** update via SDK Studio ([#996](https://github.com/cloudflare/cloudflare-python/issues/996)) ([04b79fa](https://github.com/cloudflare/cloudflare-python/commit/04b79faf413cf05f4e73d99250d19648b3238a45))
* **api:** update via SDK Studio ([#997](https://github.com/cloudflare/cloudflare-python/issues/997)) ([f583ec8](https://github.com/cloudflare/cloudflare-python/commit/f583ec8acf38b39270a15d4eaa6ab5c24646e4ee))
* **api:** update via SDK Studio ([#998](https://github.com/cloudflare/cloudflare-python/issues/998)) ([7e2cd67](https://github.com/cloudflare/cloudflare-python/commit/7e2cd67996f60b19b131fb6dcadc99ebc7900ef4))
* **api:** update via SDK Studio ([#999](https://github.com/cloudflare/cloudflare-python/issues/999)) ([e0269bb](https://github.com/cloudflare/cloudflare-python/commit/e0269bba241cfdc1ff1ffad4f5c5ff01d79f3951))

## 3.0.0-beta.9 (2024-05-08)

Full Changelog: [v3.0.0-beta.8...v3.0.0-beta.9](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.8...v3.0.0-beta.9)

### Features

* **api:** OpenAPI spec update via Stainless API ([#361](https://github.com/cloudflare/cloudflare-python/issues/361)) ([e7b1250](https://github.com/cloudflare/cloudflare-python/commit/e7b125032096d691fef698e41d7d15d3fb393ccd))
* **api:** OpenAPI spec update via Stainless API ([#363](https://github.com/cloudflare/cloudflare-python/issues/363)) ([3e13206](https://github.com/cloudflare/cloudflare-python/commit/3e132068725ab3f2763508a74fe685ecc5275b53))
* **api:** OpenAPI spec update via Stainless API ([#364](https://github.com/cloudflare/cloudflare-python/issues/364)) ([f07a5ed](https://github.com/cloudflare/cloudflare-python/commit/f07a5ed23f26112ac8bdfde4a4f7c5fde658ffca))
* **api:** OpenAPI spec update via Stainless API ([#366](https://github.com/cloudflare/cloudflare-python/issues/366)) ([450bcb1](https://github.com/cloudflare/cloudflare-python/commit/450bcb1069cbdae51324d68de101724b4d002b32))
* **api:** OpenAPI spec update via Stainless API ([#367](https://github.com/cloudflare/cloudflare-python/issues/367)) ([667ea29](https://github.com/cloudflare/cloudflare-python/commit/667ea295f4bd8b9bbc53c67905c8c9e561f42c69))
* **api:** OpenAPI spec update via Stainless API ([#368](https://github.com/cloudflare/cloudflare-python/issues/368)) ([0f6894c](https://github.com/cloudflare/cloudflare-python/commit/0f6894ca77ca070bb97211c3011e7e5afcfb88e7))
* **api:** OpenAPI spec update via Stainless API ([#369](https://github.com/cloudflare/cloudflare-python/issues/369)) ([f4bc07d](https://github.com/cloudflare/cloudflare-python/commit/f4bc07dabd2f15a7e4f5fe8d9db6e160ca7969f4))
* **api:** OpenAPI spec update via Stainless API ([#370](https://github.com/cloudflare/cloudflare-python/issues/370)) ([4462926](https://github.com/cloudflare/cloudflare-python/commit/4462926f062b177c359d197ad4f27f5ec58ff798))
* **api:** OpenAPI spec update via Stainless API ([#371](https://github.com/cloudflare/cloudflare-python/issues/371)) ([62735a6](https://github.com/cloudflare/cloudflare-python/commit/62735a620988d3c01b621349b80d2a9f0fe70d46))
* **api:** OpenAPI spec update via Stainless API ([#373](https://github.com/cloudflare/cloudflare-python/issues/373)) ([901076d](https://github.com/cloudflare/cloudflare-python/commit/901076d63bb964e67d6bd745435fcd1530d98147))
* **api:** OpenAPI spec update via Stainless API ([#374](https://github.com/cloudflare/cloudflare-python/issues/374)) ([4c264e5](https://github.com/cloudflare/cloudflare-python/commit/4c264e57b03dce2363cc5ebd4b21cff9cbef9635))
* **api:** OpenAPI spec update via Stainless API ([#375](https://github.com/cloudflare/cloudflare-python/issues/375)) ([f47b44d](https://github.com/cloudflare/cloudflare-python/commit/f47b44ddd9844228d13670a5a11c785949ac38d6))
* **api:** OpenAPI spec update via Stainless API ([#376](https://github.com/cloudflare/cloudflare-python/issues/376)) ([2b05694](https://github.com/cloudflare/cloudflare-python/commit/2b056942ba28478f8d033e6e81fb66f1c918af5d))
* **api:** OpenAPI spec update via Stainless API ([#377](https://github.com/cloudflare/cloudflare-python/issues/377)) ([0d9658b](https://github.com/cloudflare/cloudflare-python/commit/0d9658b135a43c115677e696e292413ab4ea7313))
* **api:** OpenAPI spec update via Stainless API ([#378](https://github.com/cloudflare/cloudflare-python/issues/378)) ([1e6baac](https://github.com/cloudflare/cloudflare-python/commit/1e6baac5a2e902d74902d62adc359d603e1ff58b))
* **api:** OpenAPI spec update via Stainless API ([#379](https://github.com/cloudflare/cloudflare-python/issues/379)) ([50890de](https://github.com/cloudflare/cloudflare-python/commit/50890de604d5de56e07d8cf6798c694d529467ff))
* **api:** OpenAPI spec update via Stainless API ([#380](https://github.com/cloudflare/cloudflare-python/issues/380)) ([3791b11](https://github.com/cloudflare/cloudflare-python/commit/3791b11de048b1567404f4dc34b5c8495ddceb31))
* **api:** OpenAPI spec update via Stainless API ([#381](https://github.com/cloudflare/cloudflare-python/issues/381)) ([1b02ff2](https://github.com/cloudflare/cloudflare-python/commit/1b02ff208aa8634d417bf96617c94f0369936690))
* **api:** OpenAPI spec update via Stainless API ([#383](https://github.com/cloudflare/cloudflare-python/issues/383)) ([bcfd50b](https://github.com/cloudflare/cloudflare-python/commit/bcfd50b1877566d94b0d60e771a0de184d3b329f))
* **api:** OpenAPI spec update via Stainless API ([#384](https://github.com/cloudflare/cloudflare-python/issues/384)) ([95d2093](https://github.com/cloudflare/cloudflare-python/commit/95d2093af1abad6ca1b1d71f9638d96571a8411c))
* **api:** OpenAPI spec update via Stainless API ([#385](https://github.com/cloudflare/cloudflare-python/issues/385)) ([e879c41](https://github.com/cloudflare/cloudflare-python/commit/e879c416cca3f2bb8be87f09386946daf22f71e2))
* **api:** OpenAPI spec update via Stainless API ([#386](https://github.com/cloudflare/cloudflare-python/issues/386)) ([4131fb9](https://github.com/cloudflare/cloudflare-python/commit/4131fb98e9df6d96c814561d6b5ff9577e70c4b7))
* **api:** OpenAPI spec update via Stainless API ([#387](https://github.com/cloudflare/cloudflare-python/issues/387)) ([0c45514](https://github.com/cloudflare/cloudflare-python/commit/0c455142823215f27bc4f8ce6beee19a90fabe21))
* **api:** OpenAPI spec update via Stainless API ([#388](https://github.com/cloudflare/cloudflare-python/issues/388)) ([f0d079b](https://github.com/cloudflare/cloudflare-python/commit/f0d079b8df93494c4d609c9e92a107fa85a5d43b))
* **api:** OpenAPI spec update via Stainless API ([#389](https://github.com/cloudflare/cloudflare-python/issues/389)) ([d480ff6](https://github.com/cloudflare/cloudflare-python/commit/d480ff60e13bf433abedd3a7755fa2c36f427e15))
* **api:** OpenAPI spec update via Stainless API ([#390](https://github.com/cloudflare/cloudflare-python/issues/390)) ([e9cf58d](https://github.com/cloudflare/cloudflare-python/commit/e9cf58db573c60b4de6a364787290d716dafe429))
* **api:** OpenAPI spec update via Stainless API ([#391](https://github.com/cloudflare/cloudflare-python/issues/391)) ([4f7262f](https://github.com/cloudflare/cloudflare-python/commit/4f7262f0a98f1784b52929bcccd798c1d037f76c))
* **api:** OpenAPI spec update via Stainless API ([#392](https://github.com/cloudflare/cloudflare-python/issues/392)) ([6f6d0ee](https://github.com/cloudflare/cloudflare-python/commit/6f6d0eeddb9ac296952b8213fc00334db553f657))
* **api:** OpenAPI spec update via Stainless API ([#393](https://github.com/cloudflare/cloudflare-python/issues/393)) ([ed813ec](https://github.com/cloudflare/cloudflare-python/commit/ed813ec70cd55a369ff99872ec656f3a9d33f298))
* **api:** OpenAPI spec update via Stainless API ([#394](https://github.com/cloudflare/cloudflare-python/issues/394)) ([4f2b676](https://github.com/cloudflare/cloudflare-python/commit/4f2b676f34a2299129c10a5ab2461ef10011bd5a))
* **api:** OpenAPI spec update via Stainless API ([#395](https://github.com/cloudflare/cloudflare-python/issues/395)) ([748f5f6](https://github.com/cloudflare/cloudflare-python/commit/748f5f68a3695989b5932ab72ae7f62972aed658))
* **api:** OpenAPI spec update via Stainless API ([#396](https://github.com/cloudflare/cloudflare-python/issues/396)) ([e491374](https://github.com/cloudflare/cloudflare-python/commit/e491374ef567842e9be4e6bcb2e8ab0ad5e4984b))
* **api:** OpenAPI spec update via Stainless API ([#397](https://github.com/cloudflare/cloudflare-python/issues/397)) ([d78d4fd](https://github.com/cloudflare/cloudflare-python/commit/d78d4fd83fab971621f5f82a73e5f2e1bd701c4a))
* **api:** OpenAPI spec update via Stainless API ([#398](https://github.com/cloudflare/cloudflare-python/issues/398)) ([922ae56](https://github.com/cloudflare/cloudflare-python/commit/922ae56e0ffd0c2642db4aaa1e564f8a045f362e))
* **api:** OpenAPI spec update via Stainless API ([#399](https://github.com/cloudflare/cloudflare-python/issues/399)) ([6f51237](https://github.com/cloudflare/cloudflare-python/commit/6f512378e9b6ce98fe312f8d82ace9eefc12ad28))
* **api:** OpenAPI spec update via Stainless API ([#400](https://github.com/cloudflare/cloudflare-python/issues/400)) ([93768ad](https://github.com/cloudflare/cloudflare-python/commit/93768adee051e09cba9571c66d241a39c7f42278))
* **api:** OpenAPI spec update via Stainless API ([#402](https://github.com/cloudflare/cloudflare-python/issues/402)) ([9d3553e](https://github.com/cloudflare/cloudflare-python/commit/9d3553ea556c4af38cdbd46dfa928b15c2a797e6))
* **api:** OpenAPI spec update via Stainless API ([#404](https://github.com/cloudflare/cloudflare-python/issues/404)) ([43518fe](https://github.com/cloudflare/cloudflare-python/commit/43518fe42f2513519ae07b0ab5dacd250a8b3dc3))
* **api:** OpenAPI spec update via Stainless API ([#405](https://github.com/cloudflare/cloudflare-python/issues/405)) ([c63ecd2](https://github.com/cloudflare/cloudflare-python/commit/c63ecd227ad7f60dd749e7a1bc954ec7152a590f))
* **api:** OpenAPI spec update via Stainless API ([#406](https://github.com/cloudflare/cloudflare-python/issues/406)) ([440ed8c](https://github.com/cloudflare/cloudflare-python/commit/440ed8c9803d3caa7b553a2c2bb547b6f3f9b653))
* **api:** OpenAPI spec update via Stainless API ([#407](https://github.com/cloudflare/cloudflare-python/issues/407)) ([d710762](https://github.com/cloudflare/cloudflare-python/commit/d7107627d433ca5327ac527e7eadff36054e3dc0))
* **api:** OpenAPI spec update via Stainless API ([#408](https://github.com/cloudflare/cloudflare-python/issues/408)) ([f4b5236](https://github.com/cloudflare/cloudflare-python/commit/f4b523604583011274363b6eb5373abb2e96ee87))
* **api:** OpenAPI spec update via Stainless API ([#410](https://github.com/cloudflare/cloudflare-python/issues/410)) ([0bdab77](https://github.com/cloudflare/cloudflare-python/commit/0bdab771c63099b0a4802872beeddcee3fc13e1f))
* **api:** OpenAPI spec update via Stainless API ([#411](https://github.com/cloudflare/cloudflare-python/issues/411)) ([cc69543](https://github.com/cloudflare/cloudflare-python/commit/cc69543c892d32adb9b05c199f42f7ebf74e1663))
* **api:** OpenAPI spec update via Stainless API ([#412](https://github.com/cloudflare/cloudflare-python/issues/412)) ([bf03c16](https://github.com/cloudflare/cloudflare-python/commit/bf03c168ec44ed8274ac1c5d71447a9d7c4d7418))
* **api:** OpenAPI spec update via Stainless API ([#413](https://github.com/cloudflare/cloudflare-python/issues/413)) ([0573515](https://github.com/cloudflare/cloudflare-python/commit/05735158faa2b715c882d7e326287142abf83204))
* **api:** OpenAPI spec update via Stainless API ([#414](https://github.com/cloudflare/cloudflare-python/issues/414)) ([163b0c6](https://github.com/cloudflare/cloudflare-python/commit/163b0c6507a745dbee1f66ef39e6b24bc60ebcfe))
* **api:** OpenAPI spec update via Stainless API ([#415](https://github.com/cloudflare/cloudflare-python/issues/415)) ([2c56c7a](https://github.com/cloudflare/cloudflare-python/commit/2c56c7a85da03def8ac5e7fac79836ab5392f31b))
* **api:** OpenAPI spec update via Stainless API ([#416](https://github.com/cloudflare/cloudflare-python/issues/416)) ([04a6d48](https://github.com/cloudflare/cloudflare-python/commit/04a6d48206450abf71dff92c7afd1d77b0615cd0))
* **api:** OpenAPI spec update via Stainless API ([#418](https://github.com/cloudflare/cloudflare-python/issues/418)) ([068cc21](https://github.com/cloudflare/cloudflare-python/commit/068cc214aca1500743f82a58b1e7bf332f758233))
* **api:** OpenAPI spec update via Stainless API ([#420](https://github.com/cloudflare/cloudflare-python/issues/420)) ([e62e98e](https://github.com/cloudflare/cloudflare-python/commit/e62e98e5d89f36dbfe2f3ed440091c8f93c6edec))
* **api:** OpenAPI spec update via Stainless API ([#421](https://github.com/cloudflare/cloudflare-python/issues/421)) ([d81b910](https://github.com/cloudflare/cloudflare-python/commit/d81b910c0a3647072a5fb52eb53729f02160a975))
* **api:** OpenAPI spec update via Stainless API ([#422](https://github.com/cloudflare/cloudflare-python/issues/422)) ([251ecc8](https://github.com/cloudflare/cloudflare-python/commit/251ecc83c878483be63c2c57aaad5025bcc43a32))
* **api:** OpenAPI spec update via Stainless API ([#423](https://github.com/cloudflare/cloudflare-python/issues/423)) ([8d41200](https://github.com/cloudflare/cloudflare-python/commit/8d41200c0c4149a804e66428b7f37de710acc79f))
* **api:** OpenAPI spec update via Stainless API ([#424](https://github.com/cloudflare/cloudflare-python/issues/424)) ([b642c09](https://github.com/cloudflare/cloudflare-python/commit/b642c0972ef751616640c028488165ac874abed0))
* **api:** OpenAPI spec update via Stainless API ([#425](https://github.com/cloudflare/cloudflare-python/issues/425)) ([82d2f8f](https://github.com/cloudflare/cloudflare-python/commit/82d2f8f1b57249aadc75a53f2d0010a5abf87424))
* **api:** OpenAPI spec update via Stainless API ([#426](https://github.com/cloudflare/cloudflare-python/issues/426)) ([aeb756c](https://github.com/cloudflare/cloudflare-python/commit/aeb756c9fcc965e682ebe3a2058dda21f574a760))
* **api:** OpenAPI spec update via Stainless API ([#427](https://github.com/cloudflare/cloudflare-python/issues/427)) ([36dc827](https://github.com/cloudflare/cloudflare-python/commit/36dc82761f5541f8ef3204985ddfb7d147707994))
* **api:** OpenAPI spec update via Stainless API ([#428](https://github.com/cloudflare/cloudflare-python/issues/428)) ([745d056](https://github.com/cloudflare/cloudflare-python/commit/745d0567fda8be9a5234aefeee5f2a73d35e5c0f))
* **api:** OpenAPI spec update via Stainless API ([#429](https://github.com/cloudflare/cloudflare-python/issues/429)) ([d819bba](https://github.com/cloudflare/cloudflare-python/commit/d819bba2ee4d3c3c1d2aeb5aa496848e5bf44323))
* **api:** OpenAPI spec update via Stainless API ([#430](https://github.com/cloudflare/cloudflare-python/issues/430)) ([b40922a](https://github.com/cloudflare/cloudflare-python/commit/b40922a3cee91afe56ca943c8b2c5d47bd4262b3))
* **api:** OpenAPI spec update via Stainless API ([#431](https://github.com/cloudflare/cloudflare-python/issues/431)) ([4c49e97](https://github.com/cloudflare/cloudflare-python/commit/4c49e97f611f07749397306899b7a06969fbbec8))
* **api:** OpenAPI spec update via Stainless API ([#432](https://github.com/cloudflare/cloudflare-python/issues/432)) ([f6889f6](https://github.com/cloudflare/cloudflare-python/commit/f6889f644d1abb69343395b8239ee7320ab29932))
* **api:** OpenAPI spec update via Stainless API ([#433](https://github.com/cloudflare/cloudflare-python/issues/433)) ([e7fbd5c](https://github.com/cloudflare/cloudflare-python/commit/e7fbd5cb872fdd7cd65492ee505f3d300d8fcf30))
* **api:** OpenAPI spec update via Stainless API ([#434](https://github.com/cloudflare/cloudflare-python/issues/434)) ([44790eb](https://github.com/cloudflare/cloudflare-python/commit/44790ebc0b78c0377cc58c19407d5dbdf2e53976))
* **api:** OpenAPI spec update via Stainless API ([#435](https://github.com/cloudflare/cloudflare-python/issues/435)) ([2515c7d](https://github.com/cloudflare/cloudflare-python/commit/2515c7de55d346e495e93ecc1c232c2cf906f081))
* **api:** OpenAPI spec update via Stainless API ([#436](https://github.com/cloudflare/cloudflare-python/issues/436)) ([00ce34a](https://github.com/cloudflare/cloudflare-python/commit/00ce34a8de1963ba24ff69a4a2008cf3d9f19ac0))
* **api:** OpenAPI spec update via Stainless API ([#437](https://github.com/cloudflare/cloudflare-python/issues/437)) ([c785026](https://github.com/cloudflare/cloudflare-python/commit/c785026eca14c1f72be5f6a73de3ff1bb24cd69c))
* **api:** OpenAPI spec update via Stainless API ([#438](https://github.com/cloudflare/cloudflare-python/issues/438)) ([380ae03](https://github.com/cloudflare/cloudflare-python/commit/380ae0356175062bab9177c600b6a0d5979d1811))
* **api:** OpenAPI spec update via Stainless API ([#439](https://github.com/cloudflare/cloudflare-python/issues/439)) ([32602b7](https://github.com/cloudflare/cloudflare-python/commit/32602b7d45642d439fc0c955c1aea10f49cdd6f3))
* **api:** OpenAPI spec update via Stainless API ([#440](https://github.com/cloudflare/cloudflare-python/issues/440)) ([3f60ca4](https://github.com/cloudflare/cloudflare-python/commit/3f60ca4a3d8e14f63e277bb601c7f325b1e5a784))
* **api:** OpenAPI spec update via Stainless API ([#441](https://github.com/cloudflare/cloudflare-python/issues/441)) ([4b0f6de](https://github.com/cloudflare/cloudflare-python/commit/4b0f6dea7a67c0297362681b54801e417b3ec8c6))
* **api:** OpenAPI spec update via Stainless API ([#442](https://github.com/cloudflare/cloudflare-python/issues/442)) ([9bc4051](https://github.com/cloudflare/cloudflare-python/commit/9bc4051ec140400193b06f9abbe0031c359eabe1))
* **api:** OpenAPI spec update via Stainless API ([#443](https://github.com/cloudflare/cloudflare-python/issues/443)) ([960003f](https://github.com/cloudflare/cloudflare-python/commit/960003fd58de0baeb535258692775666125f0ec3))
* **api:** OpenAPI spec update via Stainless API ([#444](https://github.com/cloudflare/cloudflare-python/issues/444)) ([b599852](https://github.com/cloudflare/cloudflare-python/commit/b599852c03cb95a16849a5c36717e08c0fe05bf3))
* **api:** OpenAPI spec update via Stainless API ([#445](https://github.com/cloudflare/cloudflare-python/issues/445)) ([7dcadc3](https://github.com/cloudflare/cloudflare-python/commit/7dcadc30aa0c435b202dcb490b18ec162dc6b283))
* **api:** OpenAPI spec update via Stainless API ([#446](https://github.com/cloudflare/cloudflare-python/issues/446)) ([b576950](https://github.com/cloudflare/cloudflare-python/commit/b57695017af6e14802fe769c6428b481a48a3394))
* **api:** OpenAPI spec update via Stainless API ([#447](https://github.com/cloudflare/cloudflare-python/issues/447)) ([9920201](https://github.com/cloudflare/cloudflare-python/commit/99202012bf896b9056cc08a8ea475cbc8a232613))
* **api:** OpenAPI spec update via Stainless API ([#448](https://github.com/cloudflare/cloudflare-python/issues/448)) ([38532c0](https://github.com/cloudflare/cloudflare-python/commit/38532c0d8890ea956c17448073d0f4da7fe4dc7e))
* **api:** OpenAPI spec update via Stainless API ([#449](https://github.com/cloudflare/cloudflare-python/issues/449)) ([91c6d1e](https://github.com/cloudflare/cloudflare-python/commit/91c6d1e462766bad209e6e1c1fbc247ee7bfd94a))
* **api:** OpenAPI spec update via Stainless API ([#450](https://github.com/cloudflare/cloudflare-python/issues/450)) ([16afaf2](https://github.com/cloudflare/cloudflare-python/commit/16afaf21154a4cd5b8199dc8cedac6d3d0d86bfa))
* **api:** OpenAPI spec update via Stainless API ([#451](https://github.com/cloudflare/cloudflare-python/issues/451)) ([7522679](https://github.com/cloudflare/cloudflare-python/commit/7522679d40e7e001c0f2910793b6baf9bc29f5e8))
* **api:** OpenAPI spec update via Stainless API ([#452](https://github.com/cloudflare/cloudflare-python/issues/452)) ([3947c44](https://github.com/cloudflare/cloudflare-python/commit/3947c44b98f3e945d31da8f9611b358dcd30b70f))
* **api:** OpenAPI spec update via Stainless API ([#453](https://github.com/cloudflare/cloudflare-python/issues/453)) ([52e20a3](https://github.com/cloudflare/cloudflare-python/commit/52e20a3a7288ab77f7f8f724a2019f9b48d4ef9c))
* **api:** OpenAPI spec update via Stainless API ([#454](https://github.com/cloudflare/cloudflare-python/issues/454)) ([181cc9b](https://github.com/cloudflare/cloudflare-python/commit/181cc9b970a578d7852b0519ce295116597ad746))
* **api:** OpenAPI spec update via Stainless API ([#455](https://github.com/cloudflare/cloudflare-python/issues/455)) ([64acf4e](https://github.com/cloudflare/cloudflare-python/commit/64acf4e7ac532e25b91f9dd82d446765e2c4c642))
* **api:** OpenAPI spec update via Stainless API ([#457](https://github.com/cloudflare/cloudflare-python/issues/457)) ([8b0e168](https://github.com/cloudflare/cloudflare-python/commit/8b0e1686a30f9e4cf66d4b224c8018ad1d796112))
* **api:** OpenAPI spec update via Stainless API ([#458](https://github.com/cloudflare/cloudflare-python/issues/458)) ([6f64262](https://github.com/cloudflare/cloudflare-python/commit/6f642627ebf32e1c9ab48e202dc4ce4c99ed7059))
* **api:** OpenAPI spec update via Stainless API ([#460](https://github.com/cloudflare/cloudflare-python/issues/460)) ([32e92cf](https://github.com/cloudflare/cloudflare-python/commit/32e92cfeec38b615e48ca8da842365a5e57b0ac2))
* **api:** OpenAPI spec update via Stainless API ([#461](https://github.com/cloudflare/cloudflare-python/issues/461)) ([16dd159](https://github.com/cloudflare/cloudflare-python/commit/16dd159f786520deb6c01e94f1f91da5f0ef8620))
* **api:** OpenAPI spec update via Stainless API ([#462](https://github.com/cloudflare/cloudflare-python/issues/462)) ([f1ce7a5](https://github.com/cloudflare/cloudflare-python/commit/f1ce7a5afb79c5b38ce9de77240f85c8c94088aa))
* **api:** OpenAPI spec update via Stainless API ([#463](https://github.com/cloudflare/cloudflare-python/issues/463)) ([2cb4efb](https://github.com/cloudflare/cloudflare-python/commit/2cb4efb26b0f78b3f5b640bb54e62643c369206c))
* **api:** OpenAPI spec update via Stainless API ([#464](https://github.com/cloudflare/cloudflare-python/issues/464)) ([7892bb7](https://github.com/cloudflare/cloudflare-python/commit/7892bb7d1630e6973c39dfa313af9526c5b2c744))
* **api:** update via SDK Studio ([#365](https://github.com/cloudflare/cloudflare-python/issues/365)) ([14b7e5f](https://github.com/cloudflare/cloudflare-python/commit/14b7e5f00f4ac1f2260a2c34b51007dd1841afd8))
* **api:** update via SDK Studio ([#372](https://github.com/cloudflare/cloudflare-python/issues/372)) ([8c8ac04](https://github.com/cloudflare/cloudflare-python/commit/8c8ac04826c63c25b918fb66ddc0f5132b74a223))
* **api:** update via SDK Studio ([#382](https://github.com/cloudflare/cloudflare-python/issues/382)) ([271a315](https://github.com/cloudflare/cloudflare-python/commit/271a3159095426cd2083c513430228f4f4faa3f4))
* **api:** update via SDK Studio ([#403](https://github.com/cloudflare/cloudflare-python/issues/403)) ([c6b3d39](https://github.com/cloudflare/cloudflare-python/commit/c6b3d3981404c17fb94c066dd9e8f2ae5c32d20b))
* **api:** update via SDK Studio ([#409](https://github.com/cloudflare/cloudflare-python/issues/409)) ([61d3efb](https://github.com/cloudflare/cloudflare-python/commit/61d3efb5ef11b62a616e00fc8249c675f4c58a3e))
* **api:** update via SDK Studio ([#417](https://github.com/cloudflare/cloudflare-python/issues/417)) ([9312532](https://github.com/cloudflare/cloudflare-python/commit/9312532ca4dd380c1376e54ac184e3c25f968288))
* **api:** update via SDK Studio ([#419](https://github.com/cloudflare/cloudflare-python/issues/419)) ([2817348](https://github.com/cloudflare/cloudflare-python/commit/2817348bd256ddb155a745d01d5908955c36c950))
* **api:** update via SDK Studio ([#456](https://github.com/cloudflare/cloudflare-python/issues/456)) ([cc6768e](https://github.com/cloudflare/cloudflare-python/commit/cc6768e4ad310b4dcf439cdf6afa647d13d0d5ea))
* **api:** update via SDK Studio ([#459](https://github.com/cloudflare/cloudflare-python/issues/459)) ([89bb6c5](https://github.com/cloudflare/cloudflare-python/commit/89bb6c5f8c2e49e53a6847a963cdd4b28d818a76))
* **api:** update via SDK Studio ([#465](https://github.com/cloudflare/cloudflare-python/issues/465)) ([a7900a2](https://github.com/cloudflare/cloudflare-python/commit/a7900a2a5f3edb854a5773a04675cab0c0682f39))
* **api:** update via SDK Studio ([#466](https://github.com/cloudflare/cloudflare-python/issues/466)) ([8f7435e](https://github.com/cloudflare/cloudflare-python/commit/8f7435e210ddd68ae8aff9af04863a6aca5bbdd3))
* **api:** update via SDK Studio ([#467](https://github.com/cloudflare/cloudflare-python/issues/467)) ([bce1bf4](https://github.com/cloudflare/cloudflare-python/commit/bce1bf4e6cd3736b4d2f354e9b76ad688a3a26a8))
* **api:** update via SDK Studio ([#468](https://github.com/cloudflare/cloudflare-python/issues/468)) ([a6c4b4b](https://github.com/cloudflare/cloudflare-python/commit/a6c4b4bc9fde79df3b027ed8599dd85cee217b9b))
* **api:** update via SDK Studio ([#469](https://github.com/cloudflare/cloudflare-python/issues/469)) ([37db74d](https://github.com/cloudflare/cloudflare-python/commit/37db74ddacb5adc258985c22b5e27b605b7f3e64))
* **api:** update via SDK Studio ([#470](https://github.com/cloudflare/cloudflare-python/issues/470)) ([6b8c3c3](https://github.com/cloudflare/cloudflare-python/commit/6b8c3c32276b4db1e24941a120eaf09de69460bb))
* **api:** update via SDK Studio ([#471](https://github.com/cloudflare/cloudflare-python/issues/471)) ([7fc60d8](https://github.com/cloudflare/cloudflare-python/commit/7fc60d8c253a50ff314228ef650a22e58417f745))
* **api:** update via SDK Studio ([#472](https://github.com/cloudflare/cloudflare-python/issues/472)) ([b8e303b](https://github.com/cloudflare/cloudflare-python/commit/b8e303bc9a9f8af90160f0953513afebf781ac97))
* **api:** update via SDK Studio ([#473](https://github.com/cloudflare/cloudflare-python/issues/473)) ([535bdb6](https://github.com/cloudflare/cloudflare-python/commit/535bdb63517125b81a1d1ddbafeccbeb579581fe))
* **api:** update via SDK Studio ([#474](https://github.com/cloudflare/cloudflare-python/issues/474)) ([dbf1fc7](https://github.com/cloudflare/cloudflare-python/commit/dbf1fc7a0b71db898130e45727cf0322f44619b6))
* **api:** update via SDK Studio ([#475](https://github.com/cloudflare/cloudflare-python/issues/475)) ([52fc220](https://github.com/cloudflare/cloudflare-python/commit/52fc220fc3d0b067ea743583e2c1c1802fbcb820))
* **api:** update via SDK Studio ([#476](https://github.com/cloudflare/cloudflare-python/issues/476)) ([ab74d84](https://github.com/cloudflare/cloudflare-python/commit/ab74d847efc696796cef40e387d8e1bc23adff16))
* **api:** update via SDK Studio ([#477](https://github.com/cloudflare/cloudflare-python/issues/477)) ([2dc376e](https://github.com/cloudflare/cloudflare-python/commit/2dc376ed1effac78c98bf1f781ea86f368f931ab))
* **api:** update via SDK Studio ([#478](https://github.com/cloudflare/cloudflare-python/issues/478)) ([cbd5196](https://github.com/cloudflare/cloudflare-python/commit/cbd51962761922a5efdadc90efbb084aba01a12d))
* **api:** update via SDK Studio ([#479](https://github.com/cloudflare/cloudflare-python/issues/479)) ([18505d8](https://github.com/cloudflare/cloudflare-python/commit/18505d808f5e430ee974b4200bfbffc12204c876))
* **api:** update via SDK Studio ([#480](https://github.com/cloudflare/cloudflare-python/issues/480)) ([72ff19a](https://github.com/cloudflare/cloudflare-python/commit/72ff19adb0d96a481850856aa9fd6f0e9a8ed2f7))


### Chores

* rebuild project due to oas spec rename ([#401](https://github.com/cloudflare/cloudflare-python/issues/401)) ([4f30fd4](https://github.com/cloudflare/cloudflare-python/commit/4f30fd4c1e09811c7dd3904e9d7179cfd4ceebe5))

## 3.0.0-beta.8 (2024-04-24)

Full Changelog: [v3.0.0-beta.7...v3.0.0-beta.8](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.7...v3.0.0-beta.8)

### Features

* **api:** OpenAPI spec update via Stainless API ([#196](https://github.com/cloudflare/cloudflare-python/issues/196)) ([ac53439](https://github.com/cloudflare/cloudflare-python/commit/ac534395d4df4399d88690e63e9363b9f1efeccd))
* **api:** OpenAPI spec update via Stainless API ([#198](https://github.com/cloudflare/cloudflare-python/issues/198)) ([436ce30](https://github.com/cloudflare/cloudflare-python/commit/436ce30103c5db2251599ceff7b58ca03f039a02))
* **api:** OpenAPI spec update via Stainless API ([#199](https://github.com/cloudflare/cloudflare-python/issues/199)) ([6c908fc](https://github.com/cloudflare/cloudflare-python/commit/6c908fc3bac7cdf0bd79e7753d49d081f1e13119))
* **api:** OpenAPI spec update via Stainless API ([#200](https://github.com/cloudflare/cloudflare-python/issues/200)) ([683552a](https://github.com/cloudflare/cloudflare-python/commit/683552a810b1619f4de9c27dcea155e772347b95))
* **api:** OpenAPI spec update via Stainless API ([#201](https://github.com/cloudflare/cloudflare-python/issues/201)) ([c2b9b35](https://github.com/cloudflare/cloudflare-python/commit/c2b9b354458ccec2c7b77306077385a26a6a2225))
* **api:** OpenAPI spec update via Stainless API ([#202](https://github.com/cloudflare/cloudflare-python/issues/202)) ([3a3a661](https://github.com/cloudflare/cloudflare-python/commit/3a3a661f25fe70a4d5b7e3515414932658499364))
* **api:** OpenAPI spec update via Stainless API ([#212](https://github.com/cloudflare/cloudflare-python/issues/212)) ([c3f0e24](https://github.com/cloudflare/cloudflare-python/commit/c3f0e2403bb33942466a2f422133aaef844ea162))
* **api:** OpenAPI spec update via Stainless API ([#213](https://github.com/cloudflare/cloudflare-python/issues/213)) ([e612347](https://github.com/cloudflare/cloudflare-python/commit/e6123474838034fb2d6a74c9040a11935a2b03b7))
* **api:** OpenAPI spec update via Stainless API ([#214](https://github.com/cloudflare/cloudflare-python/issues/214)) ([51159f5](https://github.com/cloudflare/cloudflare-python/commit/51159f56ac80116c286524f22ed871911f9bf647))
* **api:** OpenAPI spec update via Stainless API ([#215](https://github.com/cloudflare/cloudflare-python/issues/215)) ([6bf76e3](https://github.com/cloudflare/cloudflare-python/commit/6bf76e3521120dd7ed201cd498fa95811744ccba))
* **api:** OpenAPI spec update via Stainless API ([#224](https://github.com/cloudflare/cloudflare-python/issues/224)) ([e06ef4e](https://github.com/cloudflare/cloudflare-python/commit/e06ef4ece8e9bf99bba088fa30b7bdcbff2b8792))
* **api:** OpenAPI spec update via Stainless API ([#246](https://github.com/cloudflare/cloudflare-python/issues/246)) ([3ea7393](https://github.com/cloudflare/cloudflare-python/commit/3ea7393919e9d6ea24de0542073fa6cc6f4cddf3))
* **api:** OpenAPI spec update via Stainless API ([#267](https://github.com/cloudflare/cloudflare-python/issues/267)) ([89f4f0c](https://github.com/cloudflare/cloudflare-python/commit/89f4f0c2a0e68cfa4679dc60a9b5bdc59053d8c1))
* **api:** OpenAPI spec update via Stainless API ([#272](https://github.com/cloudflare/cloudflare-python/issues/272)) ([cbbb0be](https://github.com/cloudflare/cloudflare-python/commit/cbbb0be05a757a661092cfecd18927c6f6ca724e))
* **api:** OpenAPI spec update via Stainless API ([#273](https://github.com/cloudflare/cloudflare-python/issues/273)) ([72a3b86](https://github.com/cloudflare/cloudflare-python/commit/72a3b864aa2de37fb576934d3ff9343a51436b60))
* **api:** OpenAPI spec update via Stainless API ([#274](https://github.com/cloudflare/cloudflare-python/issues/274)) ([2a11bb1](https://github.com/cloudflare/cloudflare-python/commit/2a11bb192211357e0c122f131f5f84782e69f0bb))
* **api:** OpenAPI spec update via Stainless API ([#275](https://github.com/cloudflare/cloudflare-python/issues/275)) ([9683250](https://github.com/cloudflare/cloudflare-python/commit/96832503a555a976ffafde3c6bbebf55fd5f296b))
* **api:** OpenAPI spec update via Stainless API ([#276](https://github.com/cloudflare/cloudflare-python/issues/276)) ([02dc91c](https://github.com/cloudflare/cloudflare-python/commit/02dc91c727d7c01b8d0fe3be2a920e9cff5031d0))
* **api:** OpenAPI spec update via Stainless API ([#277](https://github.com/cloudflare/cloudflare-python/issues/277)) ([f3e3ce8](https://github.com/cloudflare/cloudflare-python/commit/f3e3ce861d66d402f4577b0406586d96087b0e05))
* **api:** OpenAPI spec update via Stainless API ([#295](https://github.com/cloudflare/cloudflare-python/issues/295)) ([db173b7](https://github.com/cloudflare/cloudflare-python/commit/db173b7b12320a0ee07de447124ee998721caf21))
* **api:** OpenAPI spec update via Stainless API ([#296](https://github.com/cloudflare/cloudflare-python/issues/296)) ([bef513f](https://github.com/cloudflare/cloudflare-python/commit/bef513fbe9c99abc3fcac9bae5661bdaca516493))
* **api:** OpenAPI spec update via Stainless API ([#297](https://github.com/cloudflare/cloudflare-python/issues/297)) ([f408b80](https://github.com/cloudflare/cloudflare-python/commit/f408b80215d98169e47be32bf5afaf9dc7975d27))
* **api:** OpenAPI spec update via Stainless API ([#309](https://github.com/cloudflare/cloudflare-python/issues/309)) ([ddd0ea3](https://github.com/cloudflare/cloudflare-python/commit/ddd0ea3624922ec4a12284b6c8838b301804abb9))
* **api:** OpenAPI spec update via Stainless API ([#310](https://github.com/cloudflare/cloudflare-python/issues/310)) ([6fedcdb](https://github.com/cloudflare/cloudflare-python/commit/6fedcdb6fc05c2a63fa63118bf2a52d624c68fe1))
* **api:** OpenAPI spec update via Stainless API ([#311](https://github.com/cloudflare/cloudflare-python/issues/311)) ([6bc0063](https://github.com/cloudflare/cloudflare-python/commit/6bc0063cabc235bbf664322e53473c989a1e9030))
* **api:** OpenAPI spec update via Stainless API ([#312](https://github.com/cloudflare/cloudflare-python/issues/312)) ([b0fa819](https://github.com/cloudflare/cloudflare-python/commit/b0fa819bc0e5a89a18dca07d5ba154126cf9def2))
* **api:** OpenAPI spec update via Stainless API ([#313](https://github.com/cloudflare/cloudflare-python/issues/313)) ([df9cab4](https://github.com/cloudflare/cloudflare-python/commit/df9cab4ec5d39b154c368bdd0d732e54ddea7722))
* **api:** OpenAPI spec update via Stainless API ([#314](https://github.com/cloudflare/cloudflare-python/issues/314)) ([51169d3](https://github.com/cloudflare/cloudflare-python/commit/51169d3b8ef3004959b81ef1e7b8713177b48a6e))
* **api:** OpenAPI spec update via Stainless API ([#315](https://github.com/cloudflare/cloudflare-python/issues/315)) ([d42b574](https://github.com/cloudflare/cloudflare-python/commit/d42b574176c2adb67d22473f210da9663335a285))
* **api:** OpenAPI spec update via Stainless API ([#316](https://github.com/cloudflare/cloudflare-python/issues/316)) ([032d4ea](https://github.com/cloudflare/cloudflare-python/commit/032d4ea77e666d175088bc09af3d302fd2ccf926))
* **api:** OpenAPI spec update via Stainless API ([#317](https://github.com/cloudflare/cloudflare-python/issues/317)) ([e553303](https://github.com/cloudflare/cloudflare-python/commit/e553303aa8bce8e31e8ab3c19334c6618b6bafc2))
* **api:** OpenAPI spec update via Stainless API ([#318](https://github.com/cloudflare/cloudflare-python/issues/318)) ([8766ffb](https://github.com/cloudflare/cloudflare-python/commit/8766ffb81abdad21f59091bf4f1a4f42a301218d))
* **api:** OpenAPI spec update via Stainless API ([#319](https://github.com/cloudflare/cloudflare-python/issues/319)) ([f8b8339](https://github.com/cloudflare/cloudflare-python/commit/f8b8339988f4834a9372e5d0e034104cbdc8c853))
* **api:** OpenAPI spec update via Stainless API ([#320](https://github.com/cloudflare/cloudflare-python/issues/320)) ([9a5ecf5](https://github.com/cloudflare/cloudflare-python/commit/9a5ecf542934b991c1a695faf0d001771f21ae8d))
* **api:** OpenAPI spec update via Stainless API ([#321](https://github.com/cloudflare/cloudflare-python/issues/321)) ([49fca30](https://github.com/cloudflare/cloudflare-python/commit/49fca3098d2869b63c025a91a667f00996964a1b))
* **api:** OpenAPI spec update via Stainless API ([#322](https://github.com/cloudflare/cloudflare-python/issues/322)) ([9e78a68](https://github.com/cloudflare/cloudflare-python/commit/9e78a68d881b4274d89f1fae0692c10ce9b7eafa))
* **api:** OpenAPI spec update via Stainless API ([#323](https://github.com/cloudflare/cloudflare-python/issues/323)) ([c9914bc](https://github.com/cloudflare/cloudflare-python/commit/c9914bcd420ec35260ed22fef282c6a5fe4b3356))
* **api:** OpenAPI spec update via Stainless API ([#324](https://github.com/cloudflare/cloudflare-python/issues/324)) ([e3a9d7f](https://github.com/cloudflare/cloudflare-python/commit/e3a9d7ff46edc3ec7e86f50f7f2936cf49d59a75))
* **api:** OpenAPI spec update via Stainless API ([#325](https://github.com/cloudflare/cloudflare-python/issues/325)) ([892540a](https://github.com/cloudflare/cloudflare-python/commit/892540a6e2c3fc01be3313dbb37a151e4d998058))
* **api:** OpenAPI spec update via Stainless API ([#326](https://github.com/cloudflare/cloudflare-python/issues/326)) ([a8d801a](https://github.com/cloudflare/cloudflare-python/commit/a8d801a93318aa7c91ea9644b693f6f548d366b4))
* **api:** OpenAPI spec update via Stainless API ([#327](https://github.com/cloudflare/cloudflare-python/issues/327)) ([1740e2f](https://github.com/cloudflare/cloudflare-python/commit/1740e2f667f6adb32cc56b0a9edb202b79ed81bb))
* **api:** OpenAPI spec update via Stainless API ([#328](https://github.com/cloudflare/cloudflare-python/issues/328)) ([dff460b](https://github.com/cloudflare/cloudflare-python/commit/dff460bb4d024c3dbc08cde8607ac5009e1d7375))
* **api:** OpenAPI spec update via Stainless API ([#329](https://github.com/cloudflare/cloudflare-python/issues/329)) ([0c0db5b](https://github.com/cloudflare/cloudflare-python/commit/0c0db5b10da5f1092c337b21f71acf2a284bb63d))
* **api:** OpenAPI spec update via Stainless API ([#330](https://github.com/cloudflare/cloudflare-python/issues/330)) ([4c6b0ce](https://github.com/cloudflare/cloudflare-python/commit/4c6b0ce1d9d4486be7bfc59537fcc2ce914a07ee))
* **api:** OpenAPI spec update via Stainless API ([#331](https://github.com/cloudflare/cloudflare-python/issues/331)) ([dc9f277](https://github.com/cloudflare/cloudflare-python/commit/dc9f277c142af2eac5fe626bed1d0fb53306dfec))
* **api:** OpenAPI spec update via Stainless API ([#333](https://github.com/cloudflare/cloudflare-python/issues/333)) ([81d95a5](https://github.com/cloudflare/cloudflare-python/commit/81d95a51ae5617f6d91c92fbc53e39ab66c45a92))
* **api:** OpenAPI spec update via Stainless API ([#337](https://github.com/cloudflare/cloudflare-python/issues/337)) ([0b41651](https://github.com/cloudflare/cloudflare-python/commit/0b416515225e190c527319d3c608c103910b6843))
* **api:** OpenAPI spec update via Stainless API ([#338](https://github.com/cloudflare/cloudflare-python/issues/338)) ([8aa19d4](https://github.com/cloudflare/cloudflare-python/commit/8aa19d4eb56567851b667fedaa5991d5349d1032))
* **api:** OpenAPI spec update via Stainless API ([#340](https://github.com/cloudflare/cloudflare-python/issues/340)) ([9f6893c](https://github.com/cloudflare/cloudflare-python/commit/9f6893c71fe9163b625d782fa0da31be057d7c84))
* **api:** OpenAPI spec update via Stainless API ([#341](https://github.com/cloudflare/cloudflare-python/issues/341)) ([3d2205f](https://github.com/cloudflare/cloudflare-python/commit/3d2205f292a1ef3c7f71cab7b2ec43fc3f56446b))
* **api:** OpenAPI spec update via Stainless API ([#350](https://github.com/cloudflare/cloudflare-python/issues/350)) ([55a52b3](https://github.com/cloudflare/cloudflare-python/commit/55a52b3e56bb691c9b0d57191458154afc28f7d4))
* **api:** OpenAPI spec update via Stainless API ([#351](https://github.com/cloudflare/cloudflare-python/issues/351)) ([5683c75](https://github.com/cloudflare/cloudflare-python/commit/5683c7571f675f949dde17fb7adc75b86bb9eccb))
* **api:** OpenAPI spec update via Stainless API ([#352](https://github.com/cloudflare/cloudflare-python/issues/352)) ([42e0458](https://github.com/cloudflare/cloudflare-python/commit/42e04581041efd0ad1cf956a486ef565fa93b87c))
* **api:** OpenAPI spec update via Stainless API ([#355](https://github.com/cloudflare/cloudflare-python/issues/355)) ([f168068](https://github.com/cloudflare/cloudflare-python/commit/f1680687486e5e6fbef8ccf618605718f41e86fd))
* **api:** OpenAPI spec update via Stainless API ([#358](https://github.com/cloudflare/cloudflare-python/issues/358)) ([0c9946d](https://github.com/cloudflare/cloudflare-python/commit/0c9946daa1ea73c41e5abb10ce33e35c914c7b48))
* **api:** OpenAPI spec update via Stainless API ([#359](https://github.com/cloudflare/cloudflare-python/issues/359)) ([5467248](https://github.com/cloudflare/cloudflare-python/commit/54672482f5923187d12e6bdbcf8aff955c6f13a0))
* **api:** update via SDK Studio ([#203](https://github.com/cloudflare/cloudflare-python/issues/203)) ([7ecac59](https://github.com/cloudflare/cloudflare-python/commit/7ecac5941855b0bdd4b5bb0b692d039315daf09b))
* **api:** update via SDK Studio ([#207](https://github.com/cloudflare/cloudflare-python/issues/207)) ([9e8b61a](https://github.com/cloudflare/cloudflare-python/commit/9e8b61a01a4893aa7e59cf0c72f54124b06a532a))
* **api:** update via SDK Studio ([#208](https://github.com/cloudflare/cloudflare-python/issues/208)) ([9a2ec53](https://github.com/cloudflare/cloudflare-python/commit/9a2ec5309e7d6630bf7e1280b9e2ffc0d8d38b23))
* **api:** update via SDK Studio ([#209](https://github.com/cloudflare/cloudflare-python/issues/209)) ([70bd1e4](https://github.com/cloudflare/cloudflare-python/commit/70bd1e4cb34e6320d3415a8b7819316d7f6ad2e8))
* **api:** update via SDK Studio ([#210](https://github.com/cloudflare/cloudflare-python/issues/210)) ([033c962](https://github.com/cloudflare/cloudflare-python/commit/033c962142b78ebc8b55bd74062d36142388bb85))
* **api:** update via SDK Studio ([#211](https://github.com/cloudflare/cloudflare-python/issues/211)) ([87add37](https://github.com/cloudflare/cloudflare-python/commit/87add37925e39073bf880b062c25c02f72a0ba4a))
* **api:** update via SDK Studio ([#216](https://github.com/cloudflare/cloudflare-python/issues/216)) ([f1c1451](https://github.com/cloudflare/cloudflare-python/commit/f1c145118f2a0717361ed08de091eb8919cb19d0))
* **api:** update via SDK Studio ([#217](https://github.com/cloudflare/cloudflare-python/issues/217)) ([9b10753](https://github.com/cloudflare/cloudflare-python/commit/9b10753553afe631509fc5711ec335c4d0a6cbe1))
* **api:** update via SDK Studio ([#218](https://github.com/cloudflare/cloudflare-python/issues/218)) ([c1e3025](https://github.com/cloudflare/cloudflare-python/commit/c1e3025ace99b487e5db205b567a0325ae3d9979))
* **api:** update via SDK Studio ([#219](https://github.com/cloudflare/cloudflare-python/issues/219)) ([23e38ea](https://github.com/cloudflare/cloudflare-python/commit/23e38ea1de70d202bddc0226a905539381b7e5dd))
* **api:** update via SDK Studio ([#220](https://github.com/cloudflare/cloudflare-python/issues/220)) ([df86b06](https://github.com/cloudflare/cloudflare-python/commit/df86b067c027779da989b236bae9a7635a955df7))
* **api:** update via SDK Studio ([#221](https://github.com/cloudflare/cloudflare-python/issues/221)) ([737e6e4](https://github.com/cloudflare/cloudflare-python/commit/737e6e45729579e125c027ad8c24e3331c238863))
* **api:** update via SDK Studio ([#222](https://github.com/cloudflare/cloudflare-python/issues/222)) ([522d336](https://github.com/cloudflare/cloudflare-python/commit/522d336a746e44d40249c995df0164cba1047b35))
* **api:** update via SDK Studio ([#223](https://github.com/cloudflare/cloudflare-python/issues/223)) ([dfa9884](https://github.com/cloudflare/cloudflare-python/commit/dfa9884af530e37d51f58edac5be4e7f03ad28c5))
* **api:** update via SDK Studio ([#225](https://github.com/cloudflare/cloudflare-python/issues/225)) ([5dadedb](https://github.com/cloudflare/cloudflare-python/commit/5dadedbe26889e699652ea3928ca5f17c7a9af20))
* **api:** update via SDK Studio ([#226](https://github.com/cloudflare/cloudflare-python/issues/226)) ([dc229bd](https://github.com/cloudflare/cloudflare-python/commit/dc229bdd5b0e921e85b1f973dbb13b17397d538b))
* **api:** update via SDK Studio ([#227](https://github.com/cloudflare/cloudflare-python/issues/227)) ([fba97f2](https://github.com/cloudflare/cloudflare-python/commit/fba97f2258212f565300a04d78280f488ba8b3b3))
* **api:** update via SDK Studio ([#228](https://github.com/cloudflare/cloudflare-python/issues/228)) ([c774af3](https://github.com/cloudflare/cloudflare-python/commit/c774af3e25c470342493c03fb33b62421f7d5ef1))
* **api:** update via SDK Studio ([#229](https://github.com/cloudflare/cloudflare-python/issues/229)) ([dd6a5b7](https://github.com/cloudflare/cloudflare-python/commit/dd6a5b707307ee105f9937bc0c2ac0ed2656e640))
* **api:** update via SDK Studio ([#230](https://github.com/cloudflare/cloudflare-python/issues/230)) ([f90dc3a](https://github.com/cloudflare/cloudflare-python/commit/f90dc3aea9a047b95667313eb68331d4477f325f))
* **api:** update via SDK Studio ([#233](https://github.com/cloudflare/cloudflare-python/issues/233)) ([defd55e](https://github.com/cloudflare/cloudflare-python/commit/defd55e51765a3f9ba1fceea112fb1d6ec610382))
* **api:** update via SDK Studio ([#234](https://github.com/cloudflare/cloudflare-python/issues/234)) ([27c7d71](https://github.com/cloudflare/cloudflare-python/commit/27c7d71f276ea8330a9aeee0f011a34e39f85759))
* **api:** update via SDK Studio ([#235](https://github.com/cloudflare/cloudflare-python/issues/235)) ([47f9f56](https://github.com/cloudflare/cloudflare-python/commit/47f9f568cac93e8a4252724e116aefabc7602ac6))
* **api:** update via SDK Studio ([#236](https://github.com/cloudflare/cloudflare-python/issues/236)) ([8ba08ef](https://github.com/cloudflare/cloudflare-python/commit/8ba08ef334e411aa3d8f7a9f0a70d8f166017097))
* **api:** update via SDK Studio ([#237](https://github.com/cloudflare/cloudflare-python/issues/237)) ([a333132](https://github.com/cloudflare/cloudflare-python/commit/a3331321ce02a9652e76a0bb28654cab4d0b4b8a))
* **api:** update via SDK Studio ([#238](https://github.com/cloudflare/cloudflare-python/issues/238)) ([b4310a5](https://github.com/cloudflare/cloudflare-python/commit/b4310a5b02956bf51995521376ba7299339de0e8))
* **api:** update via SDK Studio ([#239](https://github.com/cloudflare/cloudflare-python/issues/239)) ([f44f877](https://github.com/cloudflare/cloudflare-python/commit/f44f8775470d00c1acd6eb194bf16f3bf39a5e35))
* **api:** update via SDK Studio ([#240](https://github.com/cloudflare/cloudflare-python/issues/240)) ([dd33a93](https://github.com/cloudflare/cloudflare-python/commit/dd33a931a6ae83ec5348aa6740386f866a303a9c))
* **api:** update via SDK Studio ([#241](https://github.com/cloudflare/cloudflare-python/issues/241)) ([9e1e430](https://github.com/cloudflare/cloudflare-python/commit/9e1e43003451f49637a449afbbd2e3c5d6a44ef7))
* **api:** update via SDK Studio ([#242](https://github.com/cloudflare/cloudflare-python/issues/242)) ([7eba978](https://github.com/cloudflare/cloudflare-python/commit/7eba9787b411d8b40ca721a23853b6f2bdf1580c))
* **api:** update via SDK Studio ([#243](https://github.com/cloudflare/cloudflare-python/issues/243)) ([cc646b9](https://github.com/cloudflare/cloudflare-python/commit/cc646b935d7367471dbc03a4cbe4cbcc60c9874a))
* **api:** update via SDK Studio ([#244](https://github.com/cloudflare/cloudflare-python/issues/244)) ([268e06c](https://github.com/cloudflare/cloudflare-python/commit/268e06ce5e360c93bbf3fdac4d4bac3fe6f50201))
* **api:** update via SDK Studio ([#245](https://github.com/cloudflare/cloudflare-python/issues/245)) ([2ed1953](https://github.com/cloudflare/cloudflare-python/commit/2ed1953f5b6c73448ecc43440597c96c224b5ee7))
* **api:** update via SDK Studio ([#247](https://github.com/cloudflare/cloudflare-python/issues/247)) ([eee2f14](https://github.com/cloudflare/cloudflare-python/commit/eee2f142875c5f13a16197946d86be1c93317665))
* **api:** update via SDK Studio ([#248](https://github.com/cloudflare/cloudflare-python/issues/248)) ([d17c894](https://github.com/cloudflare/cloudflare-python/commit/d17c8943cfe687ef8c9d58f8beb2aca64d96d2b0))
* **api:** update via SDK Studio ([#249](https://github.com/cloudflare/cloudflare-python/issues/249)) ([7ad459c](https://github.com/cloudflare/cloudflare-python/commit/7ad459c05e7c2a1c10c5b6b7b0aa0d4737461733))
* **api:** update via SDK Studio ([#250](https://github.com/cloudflare/cloudflare-python/issues/250)) ([b4fbc33](https://github.com/cloudflare/cloudflare-python/commit/b4fbc3392079fc1544de0bd64c8fce2b05d5e64f))
* **api:** update via SDK Studio ([#251](https://github.com/cloudflare/cloudflare-python/issues/251)) ([4964d0e](https://github.com/cloudflare/cloudflare-python/commit/4964d0eabb87c8d17be15ab9166d0087a3d88026))
* **api:** update via SDK Studio ([#252](https://github.com/cloudflare/cloudflare-python/issues/252)) ([d4bfe4e](https://github.com/cloudflare/cloudflare-python/commit/d4bfe4efbe9b21dc8bf855b9919013f3f7299a6e))
* **api:** update via SDK Studio ([#253](https://github.com/cloudflare/cloudflare-python/issues/253)) ([124a709](https://github.com/cloudflare/cloudflare-python/commit/124a7098e025d456de1cee15f6a59985b0f5f12c))
* **api:** update via SDK Studio ([#254](https://github.com/cloudflare/cloudflare-python/issues/254)) ([04f7e9d](https://github.com/cloudflare/cloudflare-python/commit/04f7e9d1ac6b696fe5042f5c2554dbd4e8d4b0ae))
* **api:** update via SDK Studio ([#255](https://github.com/cloudflare/cloudflare-python/issues/255)) ([a9f75be](https://github.com/cloudflare/cloudflare-python/commit/a9f75be0b5a6d6f01f07a718929a8bce3278500b))
* **api:** update via SDK Studio ([#256](https://github.com/cloudflare/cloudflare-python/issues/256)) ([c31e274](https://github.com/cloudflare/cloudflare-python/commit/c31e2749e3b33fb3cf7bdc8d3d8d23a33909d642))
* **api:** update via SDK Studio ([#257](https://github.com/cloudflare/cloudflare-python/issues/257)) ([a138540](https://github.com/cloudflare/cloudflare-python/commit/a13854073aaea4ef65d3da1365f778d7955551cd))
* **api:** update via SDK Studio ([#258](https://github.com/cloudflare/cloudflare-python/issues/258)) ([33da158](https://github.com/cloudflare/cloudflare-python/commit/33da1589061bca6a35fb856f485849184f4a0b48))
* **api:** update via SDK Studio ([#259](https://github.com/cloudflare/cloudflare-python/issues/259)) ([1e66658](https://github.com/cloudflare/cloudflare-python/commit/1e66658d44652c592c52d6363ec22b7ae6036e39))
* **api:** update via SDK Studio ([#260](https://github.com/cloudflare/cloudflare-python/issues/260)) ([ec56e67](https://github.com/cloudflare/cloudflare-python/commit/ec56e6778fa17e2e7d0169be8a7fd7754590ffe8))
* **api:** update via SDK Studio ([#261](https://github.com/cloudflare/cloudflare-python/issues/261)) ([952514e](https://github.com/cloudflare/cloudflare-python/commit/952514ea2d59fae4326b896da800398192190bc6))
* **api:** update via SDK Studio ([#262](https://github.com/cloudflare/cloudflare-python/issues/262)) ([df8af97](https://github.com/cloudflare/cloudflare-python/commit/df8af972998ade946f05319d4936c33fc406f556))
* **api:** update via SDK Studio ([#263](https://github.com/cloudflare/cloudflare-python/issues/263)) ([dfc5fef](https://github.com/cloudflare/cloudflare-python/commit/dfc5fef143398129927d5f01cb20bc14d8cc6101))
* **api:** update via SDK Studio ([#264](https://github.com/cloudflare/cloudflare-python/issues/264)) ([adeb5fa](https://github.com/cloudflare/cloudflare-python/commit/adeb5faa6f4d5e2cfdd64d652ceb219905d7886d))
* **api:** update via SDK Studio ([#265](https://github.com/cloudflare/cloudflare-python/issues/265)) ([4cdc7ea](https://github.com/cloudflare/cloudflare-python/commit/4cdc7ea999bdacc99986310a05ed217b74b97e79))
* **api:** update via SDK Studio ([#266](https://github.com/cloudflare/cloudflare-python/issues/266)) ([45906d2](https://github.com/cloudflare/cloudflare-python/commit/45906d23ad740951b38a4d9476946d21ca816598))
* **api:** update via SDK Studio ([#268](https://github.com/cloudflare/cloudflare-python/issues/268)) ([7006adb](https://github.com/cloudflare/cloudflare-python/commit/7006adbef8391a216a11f4fb971e6ef2f271d059))
* **api:** update via SDK Studio ([#269](https://github.com/cloudflare/cloudflare-python/issues/269)) ([947dd45](https://github.com/cloudflare/cloudflare-python/commit/947dd45bf4f36b1cbdd14b5dfb44bd315218e587))
* **api:** update via SDK Studio ([#270](https://github.com/cloudflare/cloudflare-python/issues/270)) ([794ddc0](https://github.com/cloudflare/cloudflare-python/commit/794ddc052cc033e2365e8b9c05277adc739a9df1))
* **api:** update via SDK Studio ([#271](https://github.com/cloudflare/cloudflare-python/issues/271)) ([11d4f1d](https://github.com/cloudflare/cloudflare-python/commit/11d4f1de055f5e55279519723e4280153a821368))
* **api:** update via SDK Studio ([#278](https://github.com/cloudflare/cloudflare-python/issues/278)) ([192ef64](https://github.com/cloudflare/cloudflare-python/commit/192ef64dcf6dc38f2ea250ef31e907860fce5d9d))
* **api:** update via SDK Studio ([#279](https://github.com/cloudflare/cloudflare-python/issues/279)) ([e2478c5](https://github.com/cloudflare/cloudflare-python/commit/e2478c520118901aa7bba9c99c3a9f8b7ba963b7))
* **api:** update via SDK Studio ([#280](https://github.com/cloudflare/cloudflare-python/issues/280)) ([2fc1388](https://github.com/cloudflare/cloudflare-python/commit/2fc138870646d8a790f7c6d450eb6dac9668a4e4))
* **api:** update via SDK Studio ([#281](https://github.com/cloudflare/cloudflare-python/issues/281)) ([2c2219f](https://github.com/cloudflare/cloudflare-python/commit/2c2219fa1e30c1a40926b0c72e3d65b68e1bd0e7))
* **api:** update via SDK Studio ([#282](https://github.com/cloudflare/cloudflare-python/issues/282)) ([17adfbc](https://github.com/cloudflare/cloudflare-python/commit/17adfbca0b1c0d3677a302f3f367e4cd27b99847))
* **api:** update via SDK Studio ([#283](https://github.com/cloudflare/cloudflare-python/issues/283)) ([9b2178a](https://github.com/cloudflare/cloudflare-python/commit/9b2178ac60ba5ddfe16a2df2f9c9c80d53c5cb7f))
* **api:** update via SDK Studio ([#284](https://github.com/cloudflare/cloudflare-python/issues/284)) ([f46eebe](https://github.com/cloudflare/cloudflare-python/commit/f46eebe1cab65fcab4992872664c70b3d1ae20c5))
* **api:** update via SDK Studio ([#285](https://github.com/cloudflare/cloudflare-python/issues/285)) ([ad4380d](https://github.com/cloudflare/cloudflare-python/commit/ad4380d9df7eae780e329141b185d7de4020f6f1))
* **api:** update via SDK Studio ([#286](https://github.com/cloudflare/cloudflare-python/issues/286)) ([e4f36e1](https://github.com/cloudflare/cloudflare-python/commit/e4f36e18a3e5939cc9c3045a6606ce37ece5c952))
* **api:** update via SDK Studio ([#287](https://github.com/cloudflare/cloudflare-python/issues/287)) ([14b8cac](https://github.com/cloudflare/cloudflare-python/commit/14b8cacf52a513b21eacb435ebe766057c4a6242))
* **api:** update via SDK Studio ([#288](https://github.com/cloudflare/cloudflare-python/issues/288)) ([f4891c0](https://github.com/cloudflare/cloudflare-python/commit/f4891c0a1b26fc2f1da94f42de3d5782940ab3cb))
* **api:** update via SDK Studio ([#289](https://github.com/cloudflare/cloudflare-python/issues/289)) ([b6008f2](https://github.com/cloudflare/cloudflare-python/commit/b6008f288434b60852c589aa55f511b132687ed6))
* **api:** update via SDK Studio ([#290](https://github.com/cloudflare/cloudflare-python/issues/290)) ([c6c81d4](https://github.com/cloudflare/cloudflare-python/commit/c6c81d4d82a072945d4a8a3582afe6b9f8d43e1f))
* **api:** update via SDK Studio ([#291](https://github.com/cloudflare/cloudflare-python/issues/291)) ([39eabf7](https://github.com/cloudflare/cloudflare-python/commit/39eabf704918bffe3fb8328d07c05c4eafc5ccb0))
* **api:** update via SDK Studio ([#292](https://github.com/cloudflare/cloudflare-python/issues/292)) ([39eb096](https://github.com/cloudflare/cloudflare-python/commit/39eb096e42f95c1a9a949991ec8e22909bc21970))
* **api:** update via SDK Studio ([#293](https://github.com/cloudflare/cloudflare-python/issues/293)) ([f7797bc](https://github.com/cloudflare/cloudflare-python/commit/f7797bcde70567d145f7bd01385187b759b942e5))
* **api:** update via SDK Studio ([#294](https://github.com/cloudflare/cloudflare-python/issues/294)) ([f01d46e](https://github.com/cloudflare/cloudflare-python/commit/f01d46e18df0a590ffa1c189bb7e442542f42bae))
* **api:** update via SDK Studio ([#298](https://github.com/cloudflare/cloudflare-python/issues/298)) ([413836b](https://github.com/cloudflare/cloudflare-python/commit/413836ba4a24f6ffcee7677666ec339a617a0c79))
* **api:** update via SDK Studio ([#299](https://github.com/cloudflare/cloudflare-python/issues/299)) ([fb43f24](https://github.com/cloudflare/cloudflare-python/commit/fb43f2409b92d7b209d8ab3cc9678c2a4548dc07))
* **api:** update via SDK Studio ([#300](https://github.com/cloudflare/cloudflare-python/issues/300)) ([0e084cf](https://github.com/cloudflare/cloudflare-python/commit/0e084cf7237b36fe2c27ced366bc98aa2b99084b))
* **api:** update via SDK Studio ([#301](https://github.com/cloudflare/cloudflare-python/issues/301)) ([c5ea97f](https://github.com/cloudflare/cloudflare-python/commit/c5ea97f6737613d657df507012f59361cdcb8c05))
* **api:** update via SDK Studio ([#302](https://github.com/cloudflare/cloudflare-python/issues/302)) ([6be0122](https://github.com/cloudflare/cloudflare-python/commit/6be012210168b0881bff84a405d40d0e2251ba3f))
* **api:** update via SDK Studio ([#303](https://github.com/cloudflare/cloudflare-python/issues/303)) ([8e31a5a](https://github.com/cloudflare/cloudflare-python/commit/8e31a5a886dca29818caf58b2dd777d23481d888))
* **api:** update via SDK Studio ([#304](https://github.com/cloudflare/cloudflare-python/issues/304)) ([6ca31f1](https://github.com/cloudflare/cloudflare-python/commit/6ca31f15f455196c5aeda63976211a624941e8f0))
* **api:** update via SDK Studio ([#305](https://github.com/cloudflare/cloudflare-python/issues/305)) ([8e45d94](https://github.com/cloudflare/cloudflare-python/commit/8e45d94577bdd2b3940ac79c97cfb32ba3cfdaaa))
* **api:** update via SDK Studio ([#306](https://github.com/cloudflare/cloudflare-python/issues/306)) ([f74e151](https://github.com/cloudflare/cloudflare-python/commit/f74e151ded6be0e02863e32fd69d3af02f59b7b9))
* **api:** update via SDK Studio ([#307](https://github.com/cloudflare/cloudflare-python/issues/307)) ([289d760](https://github.com/cloudflare/cloudflare-python/commit/289d7601d509522196ebb33047fbf093c1e5c01a))
* **api:** update via SDK Studio ([#308](https://github.com/cloudflare/cloudflare-python/issues/308)) ([5a49713](https://github.com/cloudflare/cloudflare-python/commit/5a497132195d7c1b63775c9aa3b649490000019d))
* **api:** update via SDK Studio ([#332](https://github.com/cloudflare/cloudflare-python/issues/332)) ([8b4c1a0](https://github.com/cloudflare/cloudflare-python/commit/8b4c1a01af3b35de9bf4f416b5e88633535e4e6a))
* **api:** update via SDK Studio ([#334](https://github.com/cloudflare/cloudflare-python/issues/334)) ([9bf6572](https://github.com/cloudflare/cloudflare-python/commit/9bf65720396f6aec80f115919389475c0d0bd668))
* **api:** update via SDK Studio ([#335](https://github.com/cloudflare/cloudflare-python/issues/335)) ([266c0dc](https://github.com/cloudflare/cloudflare-python/commit/266c0dcc20cfe75610ecf21598b2c4ae33602d6f))
* **api:** update via SDK Studio ([#336](https://github.com/cloudflare/cloudflare-python/issues/336)) ([0b9bdab](https://github.com/cloudflare/cloudflare-python/commit/0b9bdab39018ce07f8cc4298c211391ee56cd5a2))
* **api:** update via SDK Studio ([#339](https://github.com/cloudflare/cloudflare-python/issues/339)) ([13403a2](https://github.com/cloudflare/cloudflare-python/commit/13403a2410e6a5ec98e7dc9bbb7d3b0e750eb9a6))
* **api:** update via SDK Studio ([#342](https://github.com/cloudflare/cloudflare-python/issues/342)) ([91dbab3](https://github.com/cloudflare/cloudflare-python/commit/91dbab32a6e306d47a5e6c0aaff76ec74f345668))
* **api:** update via SDK Studio ([#343](https://github.com/cloudflare/cloudflare-python/issues/343)) ([ac1e643](https://github.com/cloudflare/cloudflare-python/commit/ac1e643ce90a4aad902bf27e01c73df9b838e1e1))
* **api:** update via SDK Studio ([#344](https://github.com/cloudflare/cloudflare-python/issues/344)) ([3ba27b3](https://github.com/cloudflare/cloudflare-python/commit/3ba27b3a8415e27cde3c0c42c13010f6731b09bc))
* **api:** update via SDK Studio ([#345](https://github.com/cloudflare/cloudflare-python/issues/345)) ([50a9207](https://github.com/cloudflare/cloudflare-python/commit/50a920779df46fd600bbc0d077ecaab79fcb3a55))
* **api:** update via SDK Studio ([#346](https://github.com/cloudflare/cloudflare-python/issues/346)) ([b6f0062](https://github.com/cloudflare/cloudflare-python/commit/b6f0062cc6db00e9d424bd9082ba3e4c284ae241))
* **api:** update via SDK Studio ([#348](https://github.com/cloudflare/cloudflare-python/issues/348)) ([5b9a07e](https://github.com/cloudflare/cloudflare-python/commit/5b9a07e11f2eb2ff1f59d64171b22689d9a6590f))
* **api:** update via SDK Studio ([#349](https://github.com/cloudflare/cloudflare-python/issues/349)) ([5a4d204](https://github.com/cloudflare/cloudflare-python/commit/5a4d204a475cbcc5692fc9cf617e873601db08db))
* **api:** update via SDK Studio ([#353](https://github.com/cloudflare/cloudflare-python/issues/353)) ([477c21a](https://github.com/cloudflare/cloudflare-python/commit/477c21ab02daceb7db34531f45ce74b44b5495d0))
* **api:** update via SDK Studio ([#354](https://github.com/cloudflare/cloudflare-python/issues/354)) ([c0f7159](https://github.com/cloudflare/cloudflare-python/commit/c0f7159e0e37f0bcaf0d514df29b18d45c4b8034))
* **api:** update via SDK Studio ([#356](https://github.com/cloudflare/cloudflare-python/issues/356)) ([e6e5f2d](https://github.com/cloudflare/cloudflare-python/commit/e6e5f2d835f7108bedfdc17255223241c25cf726))
* **api:** update via SDK Studio ([#357](https://github.com/cloudflare/cloudflare-python/issues/357)) ([d7aa7ad](https://github.com/cloudflare/cloudflare-python/commit/d7aa7ad0d70f5716a0476330b1e382706ca51857))
* **api:** update via SDK Studio ([#360](https://github.com/cloudflare/cloudflare-python/issues/360)) ([327dd08](https://github.com/cloudflare/cloudflare-python/commit/327dd08f4a69d2b9667c7c46c4fb110eb0f92cfa))

## 3.0.0-beta.7 (2024-04-01)

Full Changelog: [v3.0.0-beta.6...v3.0.0-beta.7](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.6...v3.0.0-beta.7)

### Features

* **api:** OpenAPI spec update via Stainless API ([#189](https://github.com/cloudflare/cloudflare-python/issues/189)) ([4058dbb](https://github.com/cloudflare/cloudflare-python/commit/4058dbb8f270873b49bb12bd5c56186c9a74b380))
* **api:** OpenAPI spec update via Stainless API ([#191](https://github.com/cloudflare/cloudflare-python/issues/191)) ([b705bb6](https://github.com/cloudflare/cloudflare-python/commit/b705bb679ef127492d0eac9abc54669c4c4263b0))
* **api:** OpenAPI spec update via Stainless API ([#193](https://github.com/cloudflare/cloudflare-python/issues/193)) ([d19970f](https://github.com/cloudflare/cloudflare-python/commit/d19970f8a9bc6ae9bbd30b59b8406007a79a3401))
* **api:** OpenAPI spec update via Stainless API ([#194](https://github.com/cloudflare/cloudflare-python/issues/194)) ([d2bad01](https://github.com/cloudflare/cloudflare-python/commit/d2bad015a9a95405d4f770bdd579a2de821e835f))
* **api:** OpenAPI spec update via Stainless API ([#195](https://github.com/cloudflare/cloudflare-python/issues/195)) ([7b2beb3](https://github.com/cloudflare/cloudflare-python/commit/7b2beb3e0cf0bf5415b3cf434ab36cf54546c864))
* **api:** update via SDK Studio ([#180](https://github.com/cloudflare/cloudflare-python/issues/180)) ([0ad46e1](https://github.com/cloudflare/cloudflare-python/commit/0ad46e17772a799cd8a3be894f5a81da0d055ad0))
* **api:** update via SDK Studio ([#182](https://github.com/cloudflare/cloudflare-python/issues/182)) ([5fd3378](https://github.com/cloudflare/cloudflare-python/commit/5fd33784fbb92a0ac2b98f6835287cc6397cb955))
* **api:** update via SDK Studio ([#183](https://github.com/cloudflare/cloudflare-python/issues/183)) ([1fecb6d](https://github.com/cloudflare/cloudflare-python/commit/1fecb6d96a53f2139d152e0374b08c2eb068592b))
* **api:** update via SDK Studio ([#184](https://github.com/cloudflare/cloudflare-python/issues/184)) ([f0b4983](https://github.com/cloudflare/cloudflare-python/commit/f0b49831d42186dc6b187b274e23f2f03907070f))
* **api:** update via SDK Studio ([#185](https://github.com/cloudflare/cloudflare-python/issues/185)) ([2df49c1](https://github.com/cloudflare/cloudflare-python/commit/2df49c12d18c610d41497c56013f4e4eb9e0124b))
* **api:** update via SDK Studio ([#186](https://github.com/cloudflare/cloudflare-python/issues/186)) ([c2435a8](https://github.com/cloudflare/cloudflare-python/commit/c2435a8988667dbfb08810f26507cd2f21a7faf2))
* **api:** update via SDK Studio ([#187](https://github.com/cloudflare/cloudflare-python/issues/187)) ([16b6e68](https://github.com/cloudflare/cloudflare-python/commit/16b6e68d27670f443c9cd01c65a6006e839db8a9))
* **api:** update via SDK Studio ([#188](https://github.com/cloudflare/cloudflare-python/issues/188)) ([71da3ed](https://github.com/cloudflare/cloudflare-python/commit/71da3ed76c65bcb5e14bb964c98327f797ad1c1c))
* **api:** update via SDK Studio ([#190](https://github.com/cloudflare/cloudflare-python/issues/190)) ([54b6344](https://github.com/cloudflare/cloudflare-python/commit/54b63444f5d4492dbb12c4736936f82e66ef07c2))
* **api:** update via SDK Studio ([#192](https://github.com/cloudflare/cloudflare-python/issues/192)) ([5d528fc](https://github.com/cloudflare/cloudflare-python/commit/5d528fcf8a7f45e7b5394bed02997a0c91b2d55d))

## 3.0.0-beta.6 (2024-03-27)

Full Changelog: [v3.0.0-beta.5...v3.0.0-beta.6](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.5...v3.0.0-beta.6)

### Features

* **api:** OpenAPI spec update via Stainless API ([#171](https://github.com/cloudflare/cloudflare-python/issues/171)) ([d5e5eb5](https://github.com/cloudflare/cloudflare-python/commit/d5e5eb5f310f886f8a1bb0d36b3e05d8c8c0fc23))
* **api:** OpenAPI spec update via Stainless API ([#172](https://github.com/cloudflare/cloudflare-python/issues/172)) ([ff93dde](https://github.com/cloudflare/cloudflare-python/commit/ff93dde5a007660a62e666d0b0b8691821492967))
* **api:** OpenAPI spec update via Stainless API ([#173](https://github.com/cloudflare/cloudflare-python/issues/173)) ([53029a6](https://github.com/cloudflare/cloudflare-python/commit/53029a601a0dd715920ffb00036f4e6da61809ff))
* **api:** OpenAPI spec update via Stainless API ([#179](https://github.com/cloudflare/cloudflare-python/issues/179)) ([2101d6d](https://github.com/cloudflare/cloudflare-python/commit/2101d6d1b63d262fc3b032b95cdea30ffe9b3b2c))
* **api:** update via SDK Studio ([#169](https://github.com/cloudflare/cloudflare-python/issues/169)) ([e5d8845](https://github.com/cloudflare/cloudflare-python/commit/e5d88458c90569e470a0acd531493aa8da85fe28))
* **api:** update via SDK Studio ([#174](https://github.com/cloudflare/cloudflare-python/issues/174)) ([9f7f690](https://github.com/cloudflare/cloudflare-python/commit/9f7f690bfa2902258b21b2f7fafda3256f309922))
* **api:** update via SDK Studio ([#175](https://github.com/cloudflare/cloudflare-python/issues/175)) ([1979faa](https://github.com/cloudflare/cloudflare-python/commit/1979faa2c5399fade29263566551b9a39acdcb24))
* **api:** update via SDK Studio ([#176](https://github.com/cloudflare/cloudflare-python/issues/176)) ([b661313](https://github.com/cloudflare/cloudflare-python/commit/b661313060586bfb98f019edd532b79fd169801f))
* **api:** update via SDK Studio ([#177](https://github.com/cloudflare/cloudflare-python/issues/177)) ([04b1ca7](https://github.com/cloudflare/cloudflare-python/commit/04b1ca7061d7ed7641fdc144ad5c6e7f48949e7b))
* **api:** update via SDK Studio ([#178](https://github.com/cloudflare/cloudflare-python/issues/178)) ([422ccbc](https://github.com/cloudflare/cloudflare-python/commit/422ccbcc1fd89034ebb149012720a0618cdc6cfa))

## 3.0.0-beta.5 (2024-03-22)

Full Changelog: [v3.0.0-beta.4...v3.0.0-beta.5](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.4...v3.0.0-beta.5)

### Features

* **api:** OpenAPI spec update via Stainless API ([#160](https://github.com/cloudflare/cloudflare-python/issues/160)) ([643c8ba](https://github.com/cloudflare/cloudflare-python/commit/643c8ba84324e07b43eb93fe62b1838bf1ff2abf))
* **api:** OpenAPI spec update via Stainless API ([#161](https://github.com/cloudflare/cloudflare-python/issues/161)) ([df27c86](https://github.com/cloudflare/cloudflare-python/commit/df27c862c5679893d137f93a40ff311c8dab379f))
* **api:** OpenAPI spec update via Stainless API ([#162](https://github.com/cloudflare/cloudflare-python/issues/162)) ([0798a30](https://github.com/cloudflare/cloudflare-python/commit/0798a30695a05d5b0287f09e50c340d916ceb8c1))
* **api:** OpenAPI spec update via Stainless API ([#163](https://github.com/cloudflare/cloudflare-python/issues/163)) ([6fed697](https://github.com/cloudflare/cloudflare-python/commit/6fed697d19f554b1da5852f88f823f187c5afe03))
* **api:** OpenAPI spec update via Stainless API ([#164](https://github.com/cloudflare/cloudflare-python/issues/164)) ([5b83748](https://github.com/cloudflare/cloudflare-python/commit/5b837480481d86a1dfde84aa51fcbc4d94faf273))
* **api:** OpenAPI spec update via Stainless API ([#165](https://github.com/cloudflare/cloudflare-python/issues/165)) ([9872fdf](https://github.com/cloudflare/cloudflare-python/commit/9872fdfdedd7890d829755070a4b8617c275974a))
* **api:** OpenAPI spec update via Stainless API ([#166](https://github.com/cloudflare/cloudflare-python/issues/166)) ([fdc599e](https://github.com/cloudflare/cloudflare-python/commit/fdc599eb4803544505bd07f8359705373808efb2))
* **api:** OpenAPI spec update via Stainless API ([#167](https://github.com/cloudflare/cloudflare-python/issues/167)) ([0de118b](https://github.com/cloudflare/cloudflare-python/commit/0de118b0b3137fd3bbf41bd10fc9080f76c2632a))
* **api:** update via SDK Studio ([#156](https://github.com/cloudflare/cloudflare-python/issues/156)) ([3c1de95](https://github.com/cloudflare/cloudflare-python/commit/3c1de95c64fa9bf729385a73797286a9cece4aef))
* **api:** update via SDK Studio ([#158](https://github.com/cloudflare/cloudflare-python/issues/158)) ([15686e4](https://github.com/cloudflare/cloudflare-python/commit/15686e43fbade3aeeddde96b4bddca8c4c234afa))
* **api:** update via SDK Studio ([#159](https://github.com/cloudflare/cloudflare-python/issues/159)) ([abb60d4](https://github.com/cloudflare/cloudflare-python/commit/abb60d42cd24133dfc8e9e26bb42c8031333939c))
* **api:** update via SDK Studio ([#168](https://github.com/cloudflare/cloudflare-python/issues/168)) ([a0562cc](https://github.com/cloudflare/cloudflare-python/commit/a0562ccea6066c7408e3ba5068201f51f371ee06))

## 3.0.0-beta.4 (2024-03-20)

Full Changelog: [v3.0.0-beta.3...v3.0.0-beta.4](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.3...v3.0.0-beta.4)

### Features

* **api:** OpenAPI spec update via Stainless API ([#153](https://github.com/cloudflare/cloudflare-python/issues/153)) ([a953222](https://github.com/cloudflare/cloudflare-python/commit/a953222e49491b1940c19003bf712f1e6fdc6b0a))
* **api:** OpenAPI spec update via Stainless API ([#155](https://github.com/cloudflare/cloudflare-python/issues/155)) ([0d24683](https://github.com/cloudflare/cloudflare-python/commit/0d246838daf95d8803c4b0385efd21037cb9ee2e))

## 3.0.0-beta.3 (2024-03-19)

Full Changelog: [v3.0.0-beta.2...v3.0.0-beta.3](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.2...v3.0.0-beta.3)

### Features

* **api:** OpenAPI spec update via Stainless API ([#145](https://github.com/cloudflare/cloudflare-python/issues/145)) ([33d58b1](https://github.com/cloudflare/cloudflare-python/commit/33d58b178fc2249fa8f6da32be863b5b7acfe4ab))
* **api:** OpenAPI spec update via Stainless API ([#147](https://github.com/cloudflare/cloudflare-python/issues/147)) ([cfb5305](https://github.com/cloudflare/cloudflare-python/commit/cfb5305aa11c7bca12d8f4c107e5c0abd62493ce))
* **api:** OpenAPI spec update via Stainless API ([#148](https://github.com/cloudflare/cloudflare-python/issues/148)) ([9f3a5e7](https://github.com/cloudflare/cloudflare-python/commit/9f3a5e7f010ab9e8544ac8132ce7fff857b72b59))
* **api:** OpenAPI spec update via Stainless API ([#149](https://github.com/cloudflare/cloudflare-python/issues/149)) ([626d7c3](https://github.com/cloudflare/cloudflare-python/commit/626d7c354caeb131738f7f42954da25d7166b969))
* **api:** OpenAPI spec update via Stainless API ([#150](https://github.com/cloudflare/cloudflare-python/issues/150)) ([452f567](https://github.com/cloudflare/cloudflare-python/commit/452f5678f486bcf483a604dc3dbc0a89d92e71f4))
* **api:** update via SDK Studio ([#151](https://github.com/cloudflare/cloudflare-python/issues/151)) ([1616873](https://github.com/cloudflare/cloudflare-python/commit/16168738ee91f8b5ef57470c5cc93b34d3eccda6))
* **api:** update via SDK Studio ([#152](https://github.com/cloudflare/cloudflare-python/issues/152)) ([aca570e](https://github.com/cloudflare/cloudflare-python/commit/aca570e2d13ad8bbef9fe8595d119d9e78c6bdc9))

## 3.0.0-beta.2 (2024-03-18)

Full Changelog: [v3.0.0-beta.1...v3.0.0-beta.2](https://github.com/cloudflare/cloudflare-python/compare/v3.0.0-beta.1...v3.0.0-beta.2)

### Features

* **api:** OpenAPI spec update via Stainless API ([#137](https://github.com/cloudflare/cloudflare-python/issues/137)) ([30ecf48](https://github.com/cloudflare/cloudflare-python/commit/30ecf488b1fe2305f7fd22fed8fa667052ca4c0e))
* **api:** OpenAPI spec update via Stainless API ([#138](https://github.com/cloudflare/cloudflare-python/issues/138)) ([4856e0e](https://github.com/cloudflare/cloudflare-python/commit/4856e0e4af5b57bce918aec60eb44f8690512734))
* **api:** OpenAPI spec update via Stainless API ([#140](https://github.com/cloudflare/cloudflare-python/issues/140)) ([7fd2e70](https://github.com/cloudflare/cloudflare-python/commit/7fd2e70044307b590cc3bfc2085321c68c8753f4))
* **api:** OpenAPI spec update via Stainless API ([#141](https://github.com/cloudflare/cloudflare-python/issues/141)) ([e7abd85](https://github.com/cloudflare/cloudflare-python/commit/e7abd856623e8d4a63ef6166bed7781875771701))
* **api:** update via SDK Studio ([#142](https://github.com/cloudflare/cloudflare-python/issues/142)) ([d4d9e55](https://github.com/cloudflare/cloudflare-python/commit/d4d9e55eb214c6fa23b1ffb764fe286298b331b9))
* **api:** update via SDK Studio ([#143](https://github.com/cloudflare/cloudflare-python/issues/143)) ([2bae762](https://github.com/cloudflare/cloudflare-python/commit/2bae762927071a1c33647100e60ac43341fe7773))

## 3.0.0-beta.1 (2024-03-15)

Full Changelog: [v0.0.1...v3.0.0-beta.1](https://github.com/cloudflare/cloudflare-python/compare/v0.0.1...v3.0.0-beta.1)

### Features

* Add initial Stainless SDK ([c6bb056](https://github.com/cloudflare/cloudflare-python/commit/c6bb0560d076b63668364df8d8b5140220691eba))
* **api:** OpenAPI spec update via Stainless API ([#134](https://github.com/cloudflare/cloudflare-python/issues/134)) ([7a89e81](https://github.com/cloudflare/cloudflare-python/commit/7a89e81c93f11cbc124478ad5ff7497721e43f2b))
* **api:** OpenAPI spec update via Stainless API ([#135](https://github.com/cloudflare/cloudflare-python/issues/135)) ([6c1163d](https://github.com/cloudflare/cloudflare-python/commit/6c1163db0905b16798f5bd3f015174714d1bd6ee))
* **api:** update via SDK Studio ([#133](https://github.com/cloudflare/cloudflare-python/issues/133)) ([92ce29b](https://github.com/cloudflare/cloudflare-python/commit/92ce29b44d36c09014b8de152a8526f9fdf08f74))
* create default branch ([ac661ef](https://github.com/cloudflare/cloudflare-python/commit/ac661efa84535f75545a6f700c79862bc34826b5))
* OpenAPI spec update via Stainless API ([#10](https://github.com/cloudflare/cloudflare-python/issues/10)) ([27a1aca](https://github.com/cloudflare/cloudflare-python/commit/27a1acaee0ee2a36ba1b44d73a76d47ccbc9366f))
* OpenAPI spec update via Stainless API ([#101](https://github.com/cloudflare/cloudflare-python/issues/101)) ([3a40be7](https://github.com/cloudflare/cloudflare-python/commit/3a40be730812354af46b0b4fac7f15d7e53f3552))
* OpenAPI spec update via Stainless API ([#102](https://github.com/cloudflare/cloudflare-python/issues/102)) ([1cf42d6](https://github.com/cloudflare/cloudflare-python/commit/1cf42d6ae76093fa54ff35446704b13d1d02f57f))
* OpenAPI spec update via Stainless API ([#103](https://github.com/cloudflare/cloudflare-python/issues/103)) ([994ce19](https://github.com/cloudflare/cloudflare-python/commit/994ce19d42b5a731be3f58027be01a74f5e79697))
* OpenAPI spec update via Stainless API ([#107](https://github.com/cloudflare/cloudflare-python/issues/107)) ([aa58312](https://github.com/cloudflare/cloudflare-python/commit/aa583121b993636c13e8ddc684603b54b387a206))
* OpenAPI spec update via Stainless API ([#115](https://github.com/cloudflare/cloudflare-python/issues/115)) ([37b3038](https://github.com/cloudflare/cloudflare-python/commit/37b30382a38e15f031482e70487be0c76f496fa5))
* OpenAPI spec update via Stainless API ([#117](https://github.com/cloudflare/cloudflare-python/issues/117)) ([a915dbf](https://github.com/cloudflare/cloudflare-python/commit/a915dbfcf0cef18f6da15d480372be4db25583dd))
* OpenAPI spec update via Stainless API ([#12](https://github.com/cloudflare/cloudflare-python/issues/12)) ([4427628](https://github.com/cloudflare/cloudflare-python/commit/44276283da6b80ac9f9f97d1ef2c77ec7135633a))
* OpenAPI spec update via Stainless API ([#121](https://github.com/cloudflare/cloudflare-python/issues/121)) ([fe420e5](https://github.com/cloudflare/cloudflare-python/commit/fe420e57b0d95daff403b871cfb4a1c3ca4cc8b0))
* OpenAPI spec update via Stainless API ([#122](https://github.com/cloudflare/cloudflare-python/issues/122)) ([0180839](https://github.com/cloudflare/cloudflare-python/commit/01808399b7a39ac06107ed63ec44e556aaf7fbf1))
* OpenAPI spec update via Stainless API ([#123](https://github.com/cloudflare/cloudflare-python/issues/123)) ([f4e805c](https://github.com/cloudflare/cloudflare-python/commit/f4e805c88bd7b3a863c819b8cdd8d41fdacc066f))
* OpenAPI spec update via Stainless API ([#124](https://github.com/cloudflare/cloudflare-python/issues/124)) ([edea7f0](https://github.com/cloudflare/cloudflare-python/commit/edea7f0ed63a78f9dd509a85af5dea55c7fd84f8))
* OpenAPI spec update via Stainless API ([#127](https://github.com/cloudflare/cloudflare-python/issues/127)) ([7807ef7](https://github.com/cloudflare/cloudflare-python/commit/7807ef75c597d6a28703427d182c23b827e86db8))
* OpenAPI spec update via Stainless API ([#128](https://github.com/cloudflare/cloudflare-python/issues/128)) ([30271cd](https://github.com/cloudflare/cloudflare-python/commit/30271cd4fd04c43669d341cee3278c90751a8b9d))
* OpenAPI spec update via Stainless API ([#129](https://github.com/cloudflare/cloudflare-python/issues/129)) ([ffee5fb](https://github.com/cloudflare/cloudflare-python/commit/ffee5fb3d680a688b2a79676bd07c77f1a1b9eb6))
* OpenAPI spec update via Stainless API ([#13](https://github.com/cloudflare/cloudflare-python/issues/13)) ([602a67a](https://github.com/cloudflare/cloudflare-python/commit/602a67a65d78c2c8a2a8d85a85da2f7ecf2519dd))
* OpenAPI spec update via Stainless API ([#14](https://github.com/cloudflare/cloudflare-python/issues/14)) ([dcc21aa](https://github.com/cloudflare/cloudflare-python/commit/dcc21aa98f30df4fd0f441ce63d0904786dc01ad))
* OpenAPI spec update via Stainless API ([#15](https://github.com/cloudflare/cloudflare-python/issues/15)) ([400ad93](https://github.com/cloudflare/cloudflare-python/commit/400ad9335464875a924b4310d2a20ff29dfa3ac2))
* OpenAPI spec update via Stainless API ([#17](https://github.com/cloudflare/cloudflare-python/issues/17)) ([03aa0f5](https://github.com/cloudflare/cloudflare-python/commit/03aa0f52fc25ad114cca45895557dc3596332664))
* OpenAPI spec update via Stainless API ([#18](https://github.com/cloudflare/cloudflare-python/issues/18)) ([5a26364](https://github.com/cloudflare/cloudflare-python/commit/5a26364ad5ca07abce8cce308f0a4986bde807b2))
* OpenAPI spec update via Stainless API ([#19](https://github.com/cloudflare/cloudflare-python/issues/19)) ([64a9e9b](https://github.com/cloudflare/cloudflare-python/commit/64a9e9b34b25cc739e7e0507bdad5b945a6382d6))
* OpenAPI spec update via Stainless API ([#20](https://github.com/cloudflare/cloudflare-python/issues/20)) ([ef6de2a](https://github.com/cloudflare/cloudflare-python/commit/ef6de2a9b24312e07cadfb98701992c1b8051b2f))
* OpenAPI spec update via Stainless API ([#21](https://github.com/cloudflare/cloudflare-python/issues/21)) ([e70422b](https://github.com/cloudflare/cloudflare-python/commit/e70422bc56b868be37656ea883d7cc503018e88a))
* OpenAPI spec update via Stainless API ([#22](https://github.com/cloudflare/cloudflare-python/issues/22)) ([4b6524e](https://github.com/cloudflare/cloudflare-python/commit/4b6524e23942ee871aceeb219ac598592669a3d7))
* OpenAPI spec update via Stainless API ([#23](https://github.com/cloudflare/cloudflare-python/issues/23)) ([ca45cc5](https://github.com/cloudflare/cloudflare-python/commit/ca45cc56dd8b63bba2e42c334959ff62fdca0669))
* OpenAPI spec update via Stainless API ([#24](https://github.com/cloudflare/cloudflare-python/issues/24)) ([5095163](https://github.com/cloudflare/cloudflare-python/commit/5095163353db54e0cfd15ffca3de92d966eefa14))
* OpenAPI spec update via Stainless API ([#25](https://github.com/cloudflare/cloudflare-python/issues/25)) ([8effbba](https://github.com/cloudflare/cloudflare-python/commit/8effbba64c2334639154259d8e42a931c294e39e))
* OpenAPI spec update via Stainless API ([#26](https://github.com/cloudflare/cloudflare-python/issues/26)) ([29217c9](https://github.com/cloudflare/cloudflare-python/commit/29217c99010fe967c5c294acc0a18037272ba5d1))
* OpenAPI spec update via Stainless API ([#27](https://github.com/cloudflare/cloudflare-python/issues/27)) ([e8f6be2](https://github.com/cloudflare/cloudflare-python/commit/e8f6be2751a7c1cb96ab0187414ac8ee94fb74d6))
* OpenAPI spec update via Stainless API ([#29](https://github.com/cloudflare/cloudflare-python/issues/29)) ([aca5723](https://github.com/cloudflare/cloudflare-python/commit/aca57232e107336892c570b68f7b23a251d03019))
* OpenAPI spec update via Stainless API ([#3](https://github.com/cloudflare/cloudflare-python/issues/3)) ([378afe9](https://github.com/cloudflare/cloudflare-python/commit/378afe990e4be8811ce51651ff4c521984a8e2a1))
* OpenAPI spec update via Stainless API ([#30](https://github.com/cloudflare/cloudflare-python/issues/30)) ([437b56d](https://github.com/cloudflare/cloudflare-python/commit/437b56daf7a1d6fd91277d831ae74d7cecffd269))
* OpenAPI spec update via Stainless API ([#31](https://github.com/cloudflare/cloudflare-python/issues/31)) ([570e41a](https://github.com/cloudflare/cloudflare-python/commit/570e41a8293722e0499571c8869cba8f27f39340))
* OpenAPI spec update via Stainless API ([#32](https://github.com/cloudflare/cloudflare-python/issues/32)) ([cbe9143](https://github.com/cloudflare/cloudflare-python/commit/cbe914378c276175b43f56b9ce9777ab20b38cbc))
* OpenAPI spec update via Stainless API ([#33](https://github.com/cloudflare/cloudflare-python/issues/33)) ([ceeba27](https://github.com/cloudflare/cloudflare-python/commit/ceeba271e3203d63fae71a27fb5159f9e3150e98))
* OpenAPI spec update via Stainless API ([#35](https://github.com/cloudflare/cloudflare-python/issues/35)) ([8fa23bb](https://github.com/cloudflare/cloudflare-python/commit/8fa23bb7951d0da6751b19dd88b5b247e72c1f89))
* OpenAPI spec update via Stainless API ([#36](https://github.com/cloudflare/cloudflare-python/issues/36)) ([0fc0851](https://github.com/cloudflare/cloudflare-python/commit/0fc0851069322cb46c5b9da70de392ad3007b0f0))
* OpenAPI spec update via Stainless API ([#37](https://github.com/cloudflare/cloudflare-python/issues/37)) ([eb5e2e0](https://github.com/cloudflare/cloudflare-python/commit/eb5e2e06aeb74d9d2e75da5d6e194c81cf801caa))
* OpenAPI spec update via Stainless API ([#38](https://github.com/cloudflare/cloudflare-python/issues/38)) ([f6c6d66](https://github.com/cloudflare/cloudflare-python/commit/f6c6d6658049274ff5b7df43197128209a1741af))
* OpenAPI spec update via Stainless API ([#4](https://github.com/cloudflare/cloudflare-python/issues/4)) ([0f09240](https://github.com/cloudflare/cloudflare-python/commit/0f09240f33f822c75e718b8e7979fec42d7bc399))
* OpenAPI spec update via Stainless API ([#44](https://github.com/cloudflare/cloudflare-python/issues/44)) ([5de9c02](https://github.com/cloudflare/cloudflare-python/commit/5de9c02b6abb6b25559154ce24d245611d1b8233))
* OpenAPI spec update via Stainless API ([#45](https://github.com/cloudflare/cloudflare-python/issues/45)) ([b8506cd](https://github.com/cloudflare/cloudflare-python/commit/b8506cd7d8b800e714403a80b4e55ab07d38aae7))
* OpenAPI spec update via Stainless API ([#46](https://github.com/cloudflare/cloudflare-python/issues/46)) ([036928a](https://github.com/cloudflare/cloudflare-python/commit/036928a4ee91bfde82134d9f4b4c53c5377a6eec))
* OpenAPI spec update via Stainless API ([#47](https://github.com/cloudflare/cloudflare-python/issues/47)) ([58b16f2](https://github.com/cloudflare/cloudflare-python/commit/58b16f2ed06e3bd0fe093ef45c99678df7a70bb3))
* OpenAPI spec update via Stainless API ([#48](https://github.com/cloudflare/cloudflare-python/issues/48)) ([826d496](https://github.com/cloudflare/cloudflare-python/commit/826d4969a8949128308552e67ddf0f5ee8ffb2fb))
* OpenAPI spec update via Stainless API ([#49](https://github.com/cloudflare/cloudflare-python/issues/49)) ([b0f30c1](https://github.com/cloudflare/cloudflare-python/commit/b0f30c1ebe918477cf4c7a5a7191acb1ffa78e76))
* OpenAPI spec update via Stainless API ([#5](https://github.com/cloudflare/cloudflare-python/issues/5)) ([25cdbce](https://github.com/cloudflare/cloudflare-python/commit/25cdbced97a207b07c1856dbc83f58ce6add83be))
* OpenAPI spec update via Stainless API ([#50](https://github.com/cloudflare/cloudflare-python/issues/50)) ([f71924d](https://github.com/cloudflare/cloudflare-python/commit/f71924d3c0b439ebe309e059b6cbaa366bb4a7a6))
* OpenAPI spec update via Stainless API ([#51](https://github.com/cloudflare/cloudflare-python/issues/51)) ([9804d2f](https://github.com/cloudflare/cloudflare-python/commit/9804d2fbd6a46c9c8c8f84964a1f260e895ed38c))
* OpenAPI spec update via Stainless API ([#52](https://github.com/cloudflare/cloudflare-python/issues/52)) ([3553244](https://github.com/cloudflare/cloudflare-python/commit/3553244147974559d855cd13b6e8c3475ce6d396))
* OpenAPI spec update via Stainless API ([#53](https://github.com/cloudflare/cloudflare-python/issues/53)) ([edfd968](https://github.com/cloudflare/cloudflare-python/commit/edfd9688c3aeaeec684ac704b8703027c636a0d9))
* OpenAPI spec update via Stainless API ([#54](https://github.com/cloudflare/cloudflare-python/issues/54)) ([a62dd4b](https://github.com/cloudflare/cloudflare-python/commit/a62dd4b276479ea36f5ede267ba841485edbb528))
* OpenAPI spec update via Stainless API ([#55](https://github.com/cloudflare/cloudflare-python/issues/55)) ([049be73](https://github.com/cloudflare/cloudflare-python/commit/049be7347f5d1fef2bc92fff73d3ef383cacc9ea))
* OpenAPI spec update via Stainless API ([#56](https://github.com/cloudflare/cloudflare-python/issues/56)) ([ff5a66e](https://github.com/cloudflare/cloudflare-python/commit/ff5a66ea0793b24137045b2e00ff5de2be17d862))
* OpenAPI spec update via Stainless API ([#57](https://github.com/cloudflare/cloudflare-python/issues/57)) ([389aba9](https://github.com/cloudflare/cloudflare-python/commit/389aba9588d58f6583b95f9a4a213a02fafddbdd))
* OpenAPI spec update via Stainless API ([#58](https://github.com/cloudflare/cloudflare-python/issues/58)) ([82292fd](https://github.com/cloudflare/cloudflare-python/commit/82292fdd77a870728585bc8fb66e956c427465dc))
* OpenAPI spec update via Stainless API ([#6](https://github.com/cloudflare/cloudflare-python/issues/6)) ([3559963](https://github.com/cloudflare/cloudflare-python/commit/35599638a8eb7dfce0c612006fc23f5ebe593b77))
* OpenAPI spec update via Stainless API ([#60](https://github.com/cloudflare/cloudflare-python/issues/60)) ([4aec658](https://github.com/cloudflare/cloudflare-python/commit/4aec658151225747d4e30cabf12734417f23a323))
* OpenAPI spec update via Stainless API ([#62](https://github.com/cloudflare/cloudflare-python/issues/62)) ([e439c4a](https://github.com/cloudflare/cloudflare-python/commit/e439c4a4179a55d4f79de6e12d0f78825e26d00d))
* OpenAPI spec update via Stainless API ([#63](https://github.com/cloudflare/cloudflare-python/issues/63)) ([8c3d60b](https://github.com/cloudflare/cloudflare-python/commit/8c3d60b3e87323ed154395f53d417baa5314a051))
* OpenAPI spec update via Stainless API ([#64](https://github.com/cloudflare/cloudflare-python/issues/64)) ([413c159](https://github.com/cloudflare/cloudflare-python/commit/413c1596e1e930376d9e0c308f5ed5b9dd823bd0))
* OpenAPI spec update via Stainless API ([#65](https://github.com/cloudflare/cloudflare-python/issues/65)) ([4d6fa5a](https://github.com/cloudflare/cloudflare-python/commit/4d6fa5a5f6538a67c9d89df0d3f4c0fc231094bb))
* OpenAPI spec update via Stainless API ([#66](https://github.com/cloudflare/cloudflare-python/issues/66)) ([8477214](https://github.com/cloudflare/cloudflare-python/commit/84772143d7dc420e5bec74dad51062827fdf0427))
* OpenAPI spec update via Stainless API ([#67](https://github.com/cloudflare/cloudflare-python/issues/67)) ([f7751e3](https://github.com/cloudflare/cloudflare-python/commit/f7751e3588c17d28e62f21df6018b45e0a160e40))
* OpenAPI spec update via Stainless API ([#68](https://github.com/cloudflare/cloudflare-python/issues/68)) ([944417f](https://github.com/cloudflare/cloudflare-python/commit/944417fbff03115814be8d5d48bdf6c5e9edf779))
* OpenAPI spec update via Stainless API ([#69](https://github.com/cloudflare/cloudflare-python/issues/69)) ([b28434f](https://github.com/cloudflare/cloudflare-python/commit/b28434fd66addff044c416b1892915f60b0c9b20))
* OpenAPI spec update via Stainless API ([#7](https://github.com/cloudflare/cloudflare-python/issues/7)) ([60cf7c4](https://github.com/cloudflare/cloudflare-python/commit/60cf7c4d19fcc44a3e0a192e8ddcfb76004dca8d))
* OpenAPI spec update via Stainless API ([#71](https://github.com/cloudflare/cloudflare-python/issues/71)) ([4f697b3](https://github.com/cloudflare/cloudflare-python/commit/4f697b33cfdeaa628d8625416c7bb087451566b6))
* OpenAPI spec update via Stainless API ([#73](https://github.com/cloudflare/cloudflare-python/issues/73)) ([1ee44ae](https://github.com/cloudflare/cloudflare-python/commit/1ee44ae27862e34c7a5f6d376e0515a36a50f7a1))
* OpenAPI spec update via Stainless API ([#74](https://github.com/cloudflare/cloudflare-python/issues/74)) ([124f713](https://github.com/cloudflare/cloudflare-python/commit/124f713b5c945a4196769dab76641264ca2ae5fb))
* OpenAPI spec update via Stainless API ([#75](https://github.com/cloudflare/cloudflare-python/issues/75)) ([a1abed6](https://github.com/cloudflare/cloudflare-python/commit/a1abed6a146e8d5977079b1de08669fd76b1a3ed))
* OpenAPI spec update via Stainless API ([#76](https://github.com/cloudflare/cloudflare-python/issues/76)) ([68721f4](https://github.com/cloudflare/cloudflare-python/commit/68721f43df5df1f1b2575815541bb9ce111684ed))
* OpenAPI spec update via Stainless API ([#77](https://github.com/cloudflare/cloudflare-python/issues/77)) ([0c07c52](https://github.com/cloudflare/cloudflare-python/commit/0c07c523adcd74aeb02378889c6558e0965e2885))
* OpenAPI spec update via Stainless API ([#8](https://github.com/cloudflare/cloudflare-python/issues/8)) ([9d95e76](https://github.com/cloudflare/cloudflare-python/commit/9d95e76dbfd9d261593aec3ac4792d2fdacf6a00))
* OpenAPI spec update via Stainless API ([#80](https://github.com/cloudflare/cloudflare-python/issues/80)) ([69f5ff6](https://github.com/cloudflare/cloudflare-python/commit/69f5ff625dbe136327746d855df7f373ff92a807))
* OpenAPI spec update via Stainless API ([#81](https://github.com/cloudflare/cloudflare-python/issues/81)) ([a80642b](https://github.com/cloudflare/cloudflare-python/commit/a80642b9a5441378a3c903dc153f84e3774964b7))
* OpenAPI spec update via Stainless API ([#85](https://github.com/cloudflare/cloudflare-python/issues/85)) ([5a676f5](https://github.com/cloudflare/cloudflare-python/commit/5a676f5b0a7186cf97d3025b8062f20d8b7db7e4))
* OpenAPI spec update via Stainless API ([#89](https://github.com/cloudflare/cloudflare-python/issues/89)) ([ea506d7](https://github.com/cloudflare/cloudflare-python/commit/ea506d71ee987b2dfe59cb7b7b407ae888b05357))
* OpenAPI spec update via Stainless API ([#9](https://github.com/cloudflare/cloudflare-python/issues/9)) ([2f214d4](https://github.com/cloudflare/cloudflare-python/commit/2f214d4c05b58a7eed2b0874009f7e51adbd8e52))
* OpenAPI spec update via Stainless API ([#91](https://github.com/cloudflare/cloudflare-python/issues/91)) ([30f3423](https://github.com/cloudflare/cloudflare-python/commit/30f3423a0dc65913f96247069f5393a4e1a2ad65))
* OpenAPI spec update via Stainless API ([#95](https://github.com/cloudflare/cloudflare-python/issues/95)) ([b759eb6](https://github.com/cloudflare/cloudflare-python/commit/b759eb6216eaffda5e1f5b9af71b5927b786ec79))
* OpenAPI spec update via Stainless API ([#96](https://github.com/cloudflare/cloudflare-python/issues/96)) ([8b51b34](https://github.com/cloudflare/cloudflare-python/commit/8b51b34530a38fd2069c8bcc0838582b02723b2f))
* OpenAPI spec update via Stainless API ([#97](https://github.com/cloudflare/cloudflare-python/issues/97)) ([47a3df5](https://github.com/cloudflare/cloudflare-python/commit/47a3df51773e7428370b7837ede2efa9e5bf74dd))
* OpenAPI spec update via Stainless API ([#98](https://github.com/cloudflare/cloudflare-python/issues/98)) ([424dbc2](https://github.com/cloudflare/cloudflare-python/commit/424dbc2372b985e8d0217a1562f3d07be5ea1b6f))
* OpenAPI spec update via Stainless API ([#99](https://github.com/cloudflare/cloudflare-python/issues/99)) ([e1e1e56](https://github.com/cloudflare/cloudflare-python/commit/e1e1e564d762e3c4f63c9f617051841ae1186c13))
* update via SDK Studio ([#1](https://github.com/cloudflare/cloudflare-python/issues/1)) ([f69c76b](https://github.com/cloudflare/cloudflare-python/commit/f69c76b518077890eb800f7c6f272d18e8f3cf3f))
* update via SDK Studio ([#100](https://github.com/cloudflare/cloudflare-python/issues/100)) ([fc281d0](https://github.com/cloudflare/cloudflare-python/commit/fc281d0e2eba3c78f9ee2240c0f84eb51e8453eb))
* update via SDK Studio ([#104](https://github.com/cloudflare/cloudflare-python/issues/104)) ([ee72c2f](https://github.com/cloudflare/cloudflare-python/commit/ee72c2ff19fbec6cb31eb594f834593af6ae3f6e))
* update via SDK Studio ([#105](https://github.com/cloudflare/cloudflare-python/issues/105)) ([7c51aa2](https://github.com/cloudflare/cloudflare-python/commit/7c51aa21e74ec556f48b8b386152e1861f2bf0d7))
* update via SDK Studio ([#106](https://github.com/cloudflare/cloudflare-python/issues/106)) ([a0b3761](https://github.com/cloudflare/cloudflare-python/commit/a0b37611dc47230ed232f841bf7893bd60b4d1e6))
* update via SDK Studio ([#108](https://github.com/cloudflare/cloudflare-python/issues/108)) ([54e4772](https://github.com/cloudflare/cloudflare-python/commit/54e4772b8eda2b8ab8a8becb72a2f26c9df7a0f9))
* update via SDK Studio ([#109](https://github.com/cloudflare/cloudflare-python/issues/109)) ([a4232de](https://github.com/cloudflare/cloudflare-python/commit/a4232de00d3426ba7cc9cb21f76486a62384bb7e))
* update via SDK Studio ([#11](https://github.com/cloudflare/cloudflare-python/issues/11)) ([1a1186d](https://github.com/cloudflare/cloudflare-python/commit/1a1186d980190b0d68d6825fb8408af15bfa7cd5))
* update via SDK Studio ([#110](https://github.com/cloudflare/cloudflare-python/issues/110)) ([04b0894](https://github.com/cloudflare/cloudflare-python/commit/04b08940392e42222653c7a41c9cbaa1ea52d830))
* update via SDK Studio ([#111](https://github.com/cloudflare/cloudflare-python/issues/111)) ([fe49636](https://github.com/cloudflare/cloudflare-python/commit/fe49636b9482b23381a93d5cf7a7475edf2ed6f2))
* update via SDK Studio ([#112](https://github.com/cloudflare/cloudflare-python/issues/112)) ([3870130](https://github.com/cloudflare/cloudflare-python/commit/3870130f7abe7ea6a386512821f1a5dfe1cc7ee7))
* update via SDK Studio ([#113](https://github.com/cloudflare/cloudflare-python/issues/113)) ([1c53f03](https://github.com/cloudflare/cloudflare-python/commit/1c53f03d252be3f4569544365bb638c95a40643c))
* update via SDK Studio ([#114](https://github.com/cloudflare/cloudflare-python/issues/114)) ([a93e4df](https://github.com/cloudflare/cloudflare-python/commit/a93e4df6a7473735d6b074fce6299d9c248d7534))
* update via SDK Studio ([#118](https://github.com/cloudflare/cloudflare-python/issues/118)) ([4063a86](https://github.com/cloudflare/cloudflare-python/commit/4063a8621565475bf68f77ae7896fbdec6f7cbd8))
* update via SDK Studio ([#119](https://github.com/cloudflare/cloudflare-python/issues/119)) ([26812a8](https://github.com/cloudflare/cloudflare-python/commit/26812a8eca0b5be383b6bfdd63e8e43a1cb4f337))
* update via SDK Studio ([#120](https://github.com/cloudflare/cloudflare-python/issues/120)) ([ad17dce](https://github.com/cloudflare/cloudflare-python/commit/ad17dce4687471c3b1e5da9ed4f296d841dc7991))
* update via SDK Studio ([#126](https://github.com/cloudflare/cloudflare-python/issues/126)) ([a992666](https://github.com/cloudflare/cloudflare-python/commit/a9926664f25c82a5b3068cc9e72ace94c1ed435c))
* update via SDK Studio ([#130](https://github.com/cloudflare/cloudflare-python/issues/130)) ([4f9f997](https://github.com/cloudflare/cloudflare-python/commit/4f9f9974ee36767910a867e3cd4931b51d1ad1a4))
* update via SDK Studio ([#131](https://github.com/cloudflare/cloudflare-python/issues/131)) ([9585d18](https://github.com/cloudflare/cloudflare-python/commit/9585d1866f0f47a5c82f6b1c91d67522d1db8c42))
* update via SDK Studio ([#132](https://github.com/cloudflare/cloudflare-python/issues/132)) ([2f42526](https://github.com/cloudflare/cloudflare-python/commit/2f4252639eb556f31456c70c9916040a8418b0cb))
* update via SDK Studio ([#16](https://github.com/cloudflare/cloudflare-python/issues/16)) ([eecdf85](https://github.com/cloudflare/cloudflare-python/commit/eecdf858a8e9090e8e120a6f046078a182b32139))
* update via SDK Studio ([#34](https://github.com/cloudflare/cloudflare-python/issues/34)) ([d7ac661](https://github.com/cloudflare/cloudflare-python/commit/d7ac661cb4e55d595b5676c3d9ed4ae8d9b77994))
* update via SDK Studio ([#39](https://github.com/cloudflare/cloudflare-python/issues/39)) ([05937c9](https://github.com/cloudflare/cloudflare-python/commit/05937c955a2c748e59b786cd7c687daf2a60d0c9))
* update via SDK Studio ([#40](https://github.com/cloudflare/cloudflare-python/issues/40)) ([54338dc](https://github.com/cloudflare/cloudflare-python/commit/54338dc81dd88df5e67c155673b2befbf856a7c4))
* update via SDK Studio ([#41](https://github.com/cloudflare/cloudflare-python/issues/41)) ([ea9117b](https://github.com/cloudflare/cloudflare-python/commit/ea9117bcb2ae2223c63acd26dfd1b9229bdd0879))
* update via SDK Studio ([#42](https://github.com/cloudflare/cloudflare-python/issues/42)) ([eef87b1](https://github.com/cloudflare/cloudflare-python/commit/eef87b17a5de692b2dab6cc821cc7f897a4a96aa))
* update via SDK Studio ([#43](https://github.com/cloudflare/cloudflare-python/issues/43)) ([bef1ec0](https://github.com/cloudflare/cloudflare-python/commit/bef1ec0936adeea9ccd544ab2426f5ba3b7634a0))
* update via SDK Studio ([#59](https://github.com/cloudflare/cloudflare-python/issues/59)) ([b9690dc](https://github.com/cloudflare/cloudflare-python/commit/b9690dce248c852548df35a5e38ccc33a081dfee))
* update via SDK Studio ([#61](https://github.com/cloudflare/cloudflare-python/issues/61)) ([ae504a1](https://github.com/cloudflare/cloudflare-python/commit/ae504a174f1a65038b4d89be4edff0dbe1e69099))
* update via SDK Studio ([#70](https://github.com/cloudflare/cloudflare-python/issues/70)) ([c5ce2f3](https://github.com/cloudflare/cloudflare-python/commit/c5ce2f3c272f6f254ac5a6c624bf51db9f6332c3))
* update via SDK Studio ([#72](https://github.com/cloudflare/cloudflare-python/issues/72)) ([aa3b032](https://github.com/cloudflare/cloudflare-python/commit/aa3b032bb38fe066cbce137485f376e166dc6a83))
* update via SDK Studio ([#78](https://github.com/cloudflare/cloudflare-python/issues/78)) ([6dc7edc](https://github.com/cloudflare/cloudflare-python/commit/6dc7edc01b1bef942fe65967d8bec6dc0f4c3871))
* update via SDK Studio ([#79](https://github.com/cloudflare/cloudflare-python/issues/79)) ([400d4d0](https://github.com/cloudflare/cloudflare-python/commit/400d4d04c15caf57b790855f5eedc383fc0f0f49))
* update via SDK Studio ([#82](https://github.com/cloudflare/cloudflare-python/issues/82)) ([53a9d5b](https://github.com/cloudflare/cloudflare-python/commit/53a9d5b4658d8f71b17d0a22c7102c75ebe69dcf))
* update via SDK Studio ([#83](https://github.com/cloudflare/cloudflare-python/issues/83)) ([074cbd4](https://github.com/cloudflare/cloudflare-python/commit/074cbd40ebc15734ce43898105a51a8e70b127fb))
* update via SDK Studio ([#84](https://github.com/cloudflare/cloudflare-python/issues/84)) ([68a9ed1](https://github.com/cloudflare/cloudflare-python/commit/68a9ed1243662c49a28bdcf2365c81f99c1e0f4e))
* update via SDK Studio ([#86](https://github.com/cloudflare/cloudflare-python/issues/86)) ([ab28f3d](https://github.com/cloudflare/cloudflare-python/commit/ab28f3d267769791718571da92520efb68e3e012))
* update via SDK Studio ([#87](https://github.com/cloudflare/cloudflare-python/issues/87)) ([3c16623](https://github.com/cloudflare/cloudflare-python/commit/3c1662323f566d0916d665933b6c31640e8039ee))
* update via SDK Studio ([#88](https://github.com/cloudflare/cloudflare-python/issues/88)) ([792e1ec](https://github.com/cloudflare/cloudflare-python/commit/792e1ecab6baa823919458952169ad98721c66d3))
* update via SDK Studio ([#90](https://github.com/cloudflare/cloudflare-python/issues/90)) ([9e133f3](https://github.com/cloudflare/cloudflare-python/commit/9e133f3b952ae282637d1aab369655f5052b654f))
* update via SDK Studio ([#92](https://github.com/cloudflare/cloudflare-python/issues/92)) ([eeb3152](https://github.com/cloudflare/cloudflare-python/commit/eeb31525f222d351e9cc2c98d361f024b094401f))
* update via SDK Studio ([#93](https://github.com/cloudflare/cloudflare-python/issues/93)) ([a7ef582](https://github.com/cloudflare/cloudflare-python/commit/a7ef5822aa7bb64bb619ef6f66be34004016ea96))
* update via SDK Studio ([#94](https://github.com/cloudflare/cloudflare-python/issues/94)) ([be04917](https://github.com/cloudflare/cloudflare-python/commit/be049171cc6aaeb1edfa58c76430e3977941824d))


### Chores

* add github pr template ([a772910](https://github.com/cloudflare/cloudflare-python/commit/a7729102c8f99c02c876c7a591bf616c0b153089))
