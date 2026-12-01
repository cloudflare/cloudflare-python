# Shared Types

```python
from cloudflare.types import (
    ASN,
    AuditLog,
    CertificateCA,
    CertificateRequestType,
    CloudflareTunnel,
    ErrorData,
    Identifier,
    Member,
    PaginationInfo,
    Permission,
    PermissionGrant,
    RatePlan,
    ResponseInfo,
    Result,
    Role,
    SortDirection,
    Subscription,
    SubscriptionComponent,
    SubscriptionZone,
    Token,
    TokenConditionCIDRList,
    TokenPolicy,
    TokenValue,
)
```

# [Accounts](src/cloudflare/resources/accounts/api.md)

# [Organizations](src/cloudflare/resources/organizations/api.md)

# [Tenants](src/cloudflare/resources/tenants/api.md)

# [OriginCACertificates](src/cloudflare/resources/origin_ca_certificates/api.md)

# [IPs](src/cloudflare/resources/ips/api.md)

# [Memberships](src/cloudflare/resources/memberships/api.md)

# [User](src/cloudflare/resources/user/api.md)

# [Zones](src/cloudflare/resources/zones/api.md)

# [LoadBalancers](src/cloudflare/resources/load_balancers/api.md)

# [Cache](src/cloudflare/resources/cache/api.md)

# [SSL](src/cloudflare/resources/ssl/api.md)

# [ACM](src/cloudflare/resources/acm/api.md)

# AnalyticsQuery

Types:

```python
from cloudflare.types import (
    AnalyticsQuerySummaryResponse,
    AnalyticsQueryTimeseriesResponse,
    AnalyticsQueryTopNResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/analytics/query/{dataset}/summary">client.analytics_query.<a href="./src/cloudflare/resources/analytics_query/analytics_query.py">summary</a>(dataset, \*, account_id, \*\*<a href="src/cloudflare/types/analytics_query_summary_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query_summary_response.py">AnalyticsQuerySummaryResponse</a></code>
- <code title="post /accounts/{account_id}/analytics/query/{dataset}/timeseries">client.analytics_query.<a href="./src/cloudflare/resources/analytics_query/analytics_query.py">timeseries</a>(dataset, \*, account_id, \*\*<a href="src/cloudflare/types/analytics_query_timeseries_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query_timeseries_response.py">AnalyticsQueryTimeseriesResponse</a></code>
- <code title="post /accounts/{account_id}/analytics/query/{dataset}/top-n">client.analytics_query.<a href="./src/cloudflare/resources/analytics_query/analytics_query.py">top_n</a>(dataset, \*, account_id, \*\*<a href="src/cloudflare/types/analytics_query_top_n_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query_top_n_response.py">SyncSinglePage[AnalyticsQueryTopNResponse]</a></code>

## DataSecurity

### ContentFindings

Types:

```python
from cloudflare.types.analytics_query.data_security import ContentFindingTopNResponse
```

Methods:

- <code title="post /accounts/{account_id}/analytics/query/data-security/content-findings/top-n">client.analytics_query.data_security.content_findings.<a href="./src/cloudflare/resources/analytics_query/data_security/content_findings.py">top_n</a>(\*, account_id, \*\*<a href="src/cloudflare/types/analytics_query/data_security/content_finding_top_n_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query/data_security/content_finding_top_n_response.py">SyncSinglePage[ContentFindingTopNResponse]</a></code>

### Findings

Types:

```python
from cloudflare.types.analytics_query.data_security import (
    FindingSummaryResponse,
    FindingTimeseriesResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/analytics/query/data-security/findings/summary">client.analytics_query.data_security.findings.<a href="./src/cloudflare/resources/analytics_query/data_security/findings.py">summary</a>(\*, account_id, \*\*<a href="src/cloudflare/types/analytics_query/data_security/finding_summary_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query/data_security/finding_summary_response.py">FindingSummaryResponse</a></code>
- <code title="post /accounts/{account_id}/analytics/query/data-security/findings/timeseries">client.analytics_query.data_security.findings.<a href="./src/cloudflare/resources/analytics_query/data_security/findings.py">timeseries</a>(\*, account_id, \*\*<a href="src/cloudflare/types/analytics_query/data_security/finding_timeseries_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_query/data_security/finding_timeseries_response.py">FindingTimeseriesResponse</a></code>

# AnalyticsEngine

## Sql

Types:

```python
from cloudflare.types.analytics_engine import SqlQueryResponse
```

Methods:

- <code title="post /accounts/{account_id}/analytics_engine/sql">client.analytics_engine.sql.<a href="./src/cloudflare/resources/analytics_engine/sql.py">query</a>(\*, account_id, \*\*<a href="src/cloudflare/types/analytics_engine/sql_query_params.py">params</a>) -> <a href="./src/cloudflare/types/analytics_engine/sql_query_response.py">SqlQueryResponse</a></code>

# [Argo](src/cloudflare/resources/argo/api.md)

# [CertificateAuthorities](src/cloudflare/resources/certificate_authorities/api.md)

# [ClientCertificates](src/cloudflare/resources/client_certificates/api.md)

# [CustomCertificates](src/cloudflare/resources/custom_certificates/api.md)

# [CustomCsrs](src/cloudflare/resources/custom_csrs/api.md)

# [CustomHostnames](src/cloudflare/resources/custom_hostnames/api.md)

# [CustomNameservers](src/cloudflare/resources/custom_nameservers/api.md)

# [TenantCustomNameservers](src/cloudflare/resources/tenant_custom_nameservers/api.md)

# [DNSFirewall](src/cloudflare/resources/dns_firewall/api.md)

# [DNS](src/cloudflare/resources/dns/api.md)

# [EmailSecurity](src/cloudflare/resources/email_security/api.md)

# [EmailAuth](src/cloudflare/resources/email_auth/api.md)

# [EmailRouting](src/cloudflare/resources/email_routing/api.md)

# [EmailSending](src/cloudflare/resources/email_sending/api.md)

# [Filters](src/cloudflare/resources/filters/api.md)

# [Firewall](src/cloudflare/resources/firewall/api.md)

# [Healthchecks](src/cloudflare/resources/healthchecks/api.md)

# [KeylessCertificates](src/cloudflare/resources/keyless_certificates/api.md)

# [Logpush](src/cloudflare/resources/logpush/api.md)

# [Logs](src/cloudflare/resources/logs/api.md)

# [OriginTLSClientAuth](src/cloudflare/resources/origin_tls_client_auth/api.md)

# [PageRules](src/cloudflare/resources/page_rules/api.md)

# [RateLimits](src/cloudflare/resources/rate_limits/api.md)

# [WaitingRooms](src/cloudflare/resources/waiting_rooms/api.md)

# [Web3](src/cloudflare/resources/web3/api.md)

# [Workers](src/cloudflare/resources/workers/api.md)

# [KV](src/cloudflare/resources/kv/api.md)

# [DurableObjects](src/cloudflare/resources/durable_objects/api.md)

# [Containers](src/cloudflare/resources/containers/api.md)

# [Queues](src/cloudflare/resources/queues/api.md)

# [APIGateway](src/cloudflare/resources/api_gateway/api.md)

# [ManagedTransforms](src/cloudflare/resources/managed_transforms/api.md)

# [PageShield](src/cloudflare/resources/page_shield/api.md)

# [Rulesets](src/cloudflare/resources/rulesets/api.md)

# [URLNormalization](src/cloudflare/resources/url_normalization/api.md)

# [Spectrum](src/cloudflare/resources/spectrum/api.md)

# [Addressing](src/cloudflare/resources/addressing/api.md)

# [DLS](src/cloudflare/resources/dls/api.md)

# [AuditLogs](src/cloudflare/resources/audit_logs/api.md)

# [Billing](src/cloudflare/resources/billing/api.md)

# [BrandProtection](src/cloudflare/resources/brand_protection/api.md)

# [Diagnostics](src/cloudflare/resources/diagnostics/api.md)

# [Images](src/cloudflare/resources/images/api.md)

# [Intel](src/cloudflare/resources/intel/api.md)

# [MagicTransit](src/cloudflare/resources/magic_transit/api.md)

# [DDoSProtection](src/cloudflare/resources/ddos_protection/api.md)

# [MagicNetworkMonitoring](src/cloudflare/resources/magic_network_monitoring/api.md)

# [Monetization](src/cloudflare/resources/monetization/api.md)

# [NetworkInterconnects](src/cloudflare/resources/network_interconnects/api.md)

# [MTLSCertificates](src/cloudflare/resources/mtls_certificates/api.md)

# [Pages](src/cloudflare/resources/pages/api.md)

# [Registrar](src/cloudflare/resources/registrar/api.md)

# [RegistrarSandbox](src/cloudflare/resources/registrar_sandbox/api.md)

# [RequestTracers](src/cloudflare/resources/request_tracers/api.md)

# [Rules](src/cloudflare/resources/rules/api.md)

# [Stream](src/cloudflare/resources/stream/api.md)

# [Alerting](src/cloudflare/resources/alerting/api.md)

# [D1](src/cloudflare/resources/d1/api.md)

# [R2](src/cloudflare/resources/r2/api.md)

# [R2DataCatalog](src/cloudflare/resources/r2_data_catalog/api.md)

# [BasinCatalog](src/cloudflare/resources/basin_catalog/api.md)

# [WorkersForPlatforms](src/cloudflare/resources/workers_for_platforms/api.md)

# [ZeroTrust](src/cloudflare/resources/zero_trust/api.md)

# [Turnstile](src/cloudflare/resources/turnstile/api.md)

# [Connectivity](src/cloudflare/resources/connectivity/api.md)

# [Hyperdrive](src/cloudflare/resources/hyperdrive/api.md)

# [RUM](src/cloudflare/resources/rum/api.md)

# [Vectorize](src/cloudflare/resources/vectorize/api.md)

# [URLScanner](src/cloudflare/resources/url_scanner/api.md)

# [VulnerabilityScanner](src/cloudflare/resources/vulnerability_scanner/api.md)

# [Radar](src/cloudflare/resources/radar/api.md)

# [BotManagement](src/cloudflare/resources/bot_management/api.md)

# [Fraud](src/cloudflare/resources/fraud/api.md)

# [Precursor](src/cloudflare/resources/precursor/api.md)

# [OriginPostQuantumEncryption](src/cloudflare/resources/origin_post_quantum_encryption/api.md)

# [OriginTLSComplianceModes](src/cloudflare/resources/origin_tls_compliance_modes/api.md)

# [GoogleTagGateway](src/cloudflare/resources/google_tag_gateway/api.md)

# [Zaraz](src/cloudflare/resources/zaraz/api.md)

# [Speed](src/cloudflare/resources/speed/api.md)

# [DCVDelegation](src/cloudflare/resources/dcv_delegation/api.md)

# [Hostnames](src/cloudflare/resources/hostnames/api.md)

# [Snippets](src/cloudflare/resources/snippets/api.md)

# [RealtimeKit](src/cloudflare/resources/realtime_kit/api.md)

# [Calls](src/cloudflare/resources/calls/api.md)

# [MoQ](src/cloudflare/resources/moq/api.md)

# [ManagedDefense](src/cloudflare/resources/managed_defense/api.md)

# [CloudforceOne](src/cloudflare/resources/cloudforce_one/api.md)

# [AIGateway](src/cloudflare/resources/ai_gateway/api.md)

# [Flagship](src/cloudflare/resources/flagship/api.md)

# [IAM](src/cloudflare/resources/iam/api.md)

# [CloudConnector](src/cloudflare/resources/cloud_connector/api.md)

# [BotnetFeed](src/cloudflare/resources/botnet_feed/api.md)

# [SecurityTXT](src/cloudflare/resources/security_txt/api.md)

# [Workflows](src/cloudflare/resources/workflows/api.md)

# [ResourceSharing](src/cloudflare/resources/resource_sharing/api.md)

# [ResourceTagging](src/cloudflare/resources/resource_tagging/api.md)

# [LeakedCredentialChecks](src/cloudflare/resources/leaked_credential_checks/api.md)

# [ContentScanning](src/cloudflare/resources/content_scanning/api.md)

# [AISecurity](src/cloudflare/resources/ai_security/api.md)

# [CsamScanner](src/cloudflare/resources/csam_scanner/api.md)

# [AbuseReports](src/cloudflare/resources/abuse_reports/api.md)

# [AI](src/cloudflare/resources/ai/api.md)

# [AIAudit](src/cloudflare/resources/ai_audit/api.md)

# [AISearch](src/cloudflare/resources/aisearch/api.md)

# [SecurityCenter](src/cloudflare/resources/security_center/api.md)

# [BrowserRendering](src/cloudflare/resources/browser_rendering/api.md)

# [CustomPages](src/cloudflare/resources/custom_pages/api.md)

# [SecretsStore](src/cloudflare/resources/secrets_store/api.md)

# [Pipelines](src/cloudflare/resources/pipelines/api.md)

# [K2](src/cloudflare/resources/k2/api.md)

# [SchemaValidation](src/cloudflare/resources/schema_validation/api.md)

# [TokenValidation](src/cloudflare/resources/token_validation/api.md)

# [FieldExtractors](src/cloudflare/resources/field_extractors/api.md)
