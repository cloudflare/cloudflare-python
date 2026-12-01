# EmailSecurity

## Investigate

Types:

```python
from cloudflare.types.email_security import InvestigateListResponse, InvestigateGetResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/investigate">client.email_security.investigate.<a href="./src/cloudflare/resources/email_security/investigate/investigate.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate_list_response.py">SyncV4PagePaginationArray[InvestigateListResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/investigate/{investigate_id}">client.email_security.investigate.<a href="./src/cloudflare/resources/email_security/investigate/investigate.py">get</a>(investigate_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate_get_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate_get_response.py">InvestigateGetResponse</a></code>

### Detections

Types:

```python
from cloudflare.types.email_security.investigate import DetectionGetResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/investigate/{investigate_id}/detections">client.email_security.investigate.detections.<a href="./src/cloudflare/resources/email_security/investigate/detections.py">get</a>(investigate_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/detection_get_response.py">DetectionGetResponse</a></code>

### Preview

Types:

```python
from cloudflare.types.email_security.investigate import PreviewCreateResponse, PreviewGetResponse
```

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/preview">client.email_security.investigate.preview.<a href="./src/cloudflare/resources/email_security/investigate/preview.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/preview_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/preview_create_response.py">PreviewCreateResponse</a></code>
- <code title="get /accounts/{account_id}/email-security/investigate/{investigate_id}/preview">client.email_security.investigate.preview.<a href="./src/cloudflare/resources/email_security/investigate/preview.py">get</a>(investigate_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/preview_get_response.py">PreviewGetResponse</a></code>

### Raw

Types:

```python
from cloudflare.types.email_security.investigate import RawGetResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/investigate/{investigate_id}/raw">client.email_security.investigate.raw.<a href="./src/cloudflare/resources/email_security/investigate/raw.py">get</a>(investigate_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/raw_get_response.py">RawGetResponse</a></code>

### Trace

Types:

```python
from cloudflare.types.email_security.investigate import TraceGetResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/investigate/{investigate_id}/trace">client.email_security.investigate.trace.<a href="./src/cloudflare/resources/email_security/investigate/trace.py">get</a>(investigate_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/trace_get_response.py">TraceGetResponse</a></code>

### Move

Types:

```python
from cloudflare.types.email_security.investigate import MoveCreateResponse, MoveBulkResponse
```

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/{investigate_id}/move">client.email_security.investigate.move.<a href="./src/cloudflare/resources/email_security/investigate/move.py">create</a>(investigate_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/move_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/move_create_response.py">SyncSinglePage[MoveCreateResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/investigate/move">client.email_security.investigate.move.<a href="./src/cloudflare/resources/email_security/investigate/move.py">bulk</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/move_bulk_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/move_bulk_response.py">SyncSinglePage[MoveBulkResponse]</a></code>

### Reclassify

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/{investigate_id}/reclassify">client.email_security.investigate.reclassify.<a href="./src/cloudflare/resources/email_security/investigate/reclassify.py">create</a>(investigate_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/reclassify_create_params.py">params</a>) -> object</code>

### Release

Types:

```python
from cloudflare.types.email_security.investigate import ReleaseBulkResponse
```

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/release">client.email_security.investigate.release.<a href="./src/cloudflare/resources/email_security/investigate/release.py">bulk</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/release_bulk_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/release_bulk_response.py">SyncSinglePage[ReleaseBulkResponse]</a></code>

### Bulk

Types:

```python
from cloudflare.types.email_security.investigate import (
    BulkCreateResponse,
    BulkListResponse,
    BulkDeleteResponse,
    BulkGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/bulk">client.email_security.investigate.bulk.<a href="./src/cloudflare/resources/email_security/investigate/bulk/bulk.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/bulk_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/bulk_create_response.py">BulkCreateResponse</a></code>
- <code title="get /accounts/{account_id}/email-security/investigate/bulk">client.email_security.investigate.bulk.<a href="./src/cloudflare/resources/email_security/investigate/bulk/bulk.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/bulk_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/bulk_list_response.py">SyncV4PagePaginationArray[BulkListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/investigate/bulk/{job_id}">client.email_security.investigate.bulk.<a href="./src/cloudflare/resources/email_security/investigate/bulk/bulk.py">delete</a>(job_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/bulk_delete_response.py">BulkDeleteResponse</a></code>
- <code title="get /accounts/{account_id}/email-security/investigate/bulk/{job_id}">client.email_security.investigate.bulk.<a href="./src/cloudflare/resources/email_security/investigate/bulk/bulk.py">get</a>(job_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/bulk_get_response.py">BulkGetResponse</a></code>

#### Cancel

Types:

```python
from cloudflare.types.email_security.investigate.bulk import CancelCreateResponse
```

Methods:

- <code title="post /accounts/{account_id}/email-security/investigate/bulk/{job_id}/cancel">client.email_security.investigate.bulk.cancel.<a href="./src/cloudflare/resources/email_security/investigate/bulk/cancel.py">create</a>(job_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/investigate/bulk/cancel_create_response.py">CancelCreateResponse</a></code>

#### Messages

Types:

```python
from cloudflare.types.email_security.investigate.bulk import MessageListResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/investigate/bulk/{job_id}/messages">client.email_security.investigate.bulk.messages.<a href="./src/cloudflare/resources/email_security/investigate/bulk/messages.py">list</a>(job_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/investigate/bulk/message_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/investigate/bulk/message_list_response.py">SyncV4PagePaginationArray[MessageListResponse]</a></code>

## Phishguard

### Reports

Types:

```python
from cloudflare.types.email_security.phishguard import ReportListResponse
```

Methods:

- <code title="get /accounts/{account_id}/email-security/phishguard/reports">client.email_security.phishguard.reports.<a href="./src/cloudflare/resources/email_security/phishguard/reports.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/phishguard/report_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/phishguard/report_list_response.py">SyncV4PagePaginationArray[ReportListResponse]</a></code>

## Settings

### AllowPolicies

Types:

```python
from cloudflare.types.email_security.settings import (
    AllowPolicyCreateResponse,
    AllowPolicyListResponse,
    AllowPolicyDeleteResponse,
    AllowPolicyBatchResponse,
    AllowPolicyEditResponse,
    AllowPolicyGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/allow_policies">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/allow_policy_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_create_response.py">Optional[AllowPolicyCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/allow_policies">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/allow_policy_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_list_response.py">SyncV4PagePaginationArray[AllowPolicyListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/allow_policies/{policy_id}">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">delete</a>(policy_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_delete_response.py">Optional[AllowPolicyDeleteResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/settings/allow_policies/batch">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">batch</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/allow_policy_batch_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_batch_response.py">Optional[AllowPolicyBatchResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/allow_policies/{policy_id}">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">edit</a>(policy_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/allow_policy_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_edit_response.py">Optional[AllowPolicyEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/allow_policies/{policy_id}">client.email_security.settings.allow_policies.<a href="./src/cloudflare/resources/email_security/settings/allow_policies.py">get</a>(policy_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/allow_policy_get_response.py">Optional[AllowPolicyGetResponse]</a></code>

### BlockSenders

Types:

```python
from cloudflare.types.email_security.settings import (
    BlockSenderCreateResponse,
    BlockSenderListResponse,
    BlockSenderDeleteResponse,
    BlockSenderBatchResponse,
    BlockSenderEditResponse,
    BlockSenderGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/block_senders">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/block_sender_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_create_response.py">Optional[BlockSenderCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/block_senders">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/block_sender_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_list_response.py">SyncV4PagePaginationArray[BlockSenderListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/block_senders/{pattern_id}">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">delete</a>(pattern_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_delete_response.py">Optional[BlockSenderDeleteResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/settings/block_senders/batch">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">batch</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/block_sender_batch_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_batch_response.py">Optional[BlockSenderBatchResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/block_senders/{pattern_id}">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">edit</a>(pattern_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/block_sender_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_edit_response.py">Optional[BlockSenderEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/block_senders/{pattern_id}">client.email_security.settings.block_senders.<a href="./src/cloudflare/resources/email_security/settings/block_senders.py">get</a>(pattern_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/block_sender_get_response.py">Optional[BlockSenderGetResponse]</a></code>

### ContentPolicies

Types:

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

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/content_policies">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/content_policy_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_create_response.py">Optional[ContentPolicyCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/content_policies">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/content_policy_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_list_response.py">SyncV4PagePaginationArray[ContentPolicyListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/content_policies/{policy_id}">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">delete</a>(policy_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_delete_response.py">Optional[ContentPolicyDeleteResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/settings/content_policies/batch">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">batch</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/content_policy_batch_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_batch_response.py">Optional[ContentPolicyBatchResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/content_policies/{policy_id}">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">edit</a>(policy_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/content_policy_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_edit_response.py">Optional[ContentPolicyEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/content_policies/{policy_id}">client.email_security.settings.content_policies.<a href="./src/cloudflare/resources/email_security/settings/content_policies.py">get</a>(policy_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/content_policy_get_response.py">Optional[ContentPolicyGetResponse]</a></code>

### Domains

Types:

```python
from cloudflare.types.email_security.settings import (
    DomainCreateResponse,
    DomainUpdateResponse,
    DomainListResponse,
    DomainDeleteResponse,
    DomainBatchResponse,
    DomainBulkDeleteResponse,
    DomainEditResponse,
    DomainGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/domains">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/domain_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/domain_create_response.py">Optional[DomainCreateResponse]</a></code>
- <code title="put /accounts/{account_id}/email-security/settings/domains/{domain_id}">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">update</a>(domain_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/domain_update_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/domain_update_response.py">Optional[DomainUpdateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/domains">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/domain_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/domain_list_response.py">SyncV4PagePaginationArray[DomainListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/domains/{domain_id}">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">delete</a>(domain_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/domain_delete_response.py">Optional[DomainDeleteResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/settings/domains/batch">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">batch</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/domain_batch_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/domain_batch_response.py">Optional[DomainBatchResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/domains">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">bulk_delete</a>(\*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/domain_bulk_delete_response.py">SyncSinglePage[DomainBulkDeleteResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/domains/{domain_id}">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">edit</a>(domain_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/domain_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/domain_edit_response.py">Optional[DomainEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/domains/{domain_id}">client.email_security.settings.domains.<a href="./src/cloudflare/resources/email_security/settings/domains.py">get</a>(domain_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/domain_get_response.py">Optional[DomainGetResponse]</a></code>

### ImpersonationRegistry

Types:

```python
from cloudflare.types.email_security.settings import (
    ImpersonationRegistryCreateResponse,
    ImpersonationRegistryListResponse,
    ImpersonationRegistryDeleteResponse,
    ImpersonationRegistryEditResponse,
    ImpersonationRegistryGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/impersonation_registry">client.email_security.settings.impersonation_registry.<a href="./src/cloudflare/resources/email_security/settings/impersonation_registry.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/impersonation_registry_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/impersonation_registry_create_response.py">Optional[ImpersonationRegistryCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/impersonation_registry">client.email_security.settings.impersonation_registry.<a href="./src/cloudflare/resources/email_security/settings/impersonation_registry.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/impersonation_registry_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/impersonation_registry_list_response.py">SyncV4PagePaginationArray[ImpersonationRegistryListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/impersonation_registry/{impersonation_registry_id}">client.email_security.settings.impersonation_registry.<a href="./src/cloudflare/resources/email_security/settings/impersonation_registry.py">delete</a>(impersonation_registry_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/impersonation_registry_delete_response.py">Optional[ImpersonationRegistryDeleteResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/impersonation_registry/{impersonation_registry_id}">client.email_security.settings.impersonation_registry.<a href="./src/cloudflare/resources/email_security/settings/impersonation_registry.py">edit</a>(impersonation_registry_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/impersonation_registry_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/impersonation_registry_edit_response.py">Optional[ImpersonationRegistryEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/impersonation_registry/{impersonation_registry_id}">client.email_security.settings.impersonation_registry.<a href="./src/cloudflare/resources/email_security/settings/impersonation_registry.py">get</a>(impersonation_registry_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/impersonation_registry_get_response.py">Optional[ImpersonationRegistryGetResponse]</a></code>

### SendingDomainRestrictions

Types:

```python
from cloudflare.types.email_security.settings import (
    SendingDomainRestrictionCreateResponse,
    SendingDomainRestrictionListResponse,
    SendingDomainRestrictionDeleteResponse,
    SendingDomainRestrictionEditResponse,
    SendingDomainRestrictionGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/sending_domain_restrictions">client.email_security.settings.sending_domain_restrictions.<a href="./src/cloudflare/resources/email_security/settings/sending_domain_restrictions.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/sending_domain_restriction_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/sending_domain_restriction_create_response.py">Optional[SendingDomainRestrictionCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/sending_domain_restrictions">client.email_security.settings.sending_domain_restrictions.<a href="./src/cloudflare/resources/email_security/settings/sending_domain_restrictions.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/sending_domain_restriction_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/sending_domain_restriction_list_response.py">SyncV4PagePaginationArray[SendingDomainRestrictionListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/sending_domain_restrictions/{sending_domain_restriction_id}">client.email_security.settings.sending_domain_restrictions.<a href="./src/cloudflare/resources/email_security/settings/sending_domain_restrictions.py">delete</a>(sending_domain_restriction_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/sending_domain_restriction_delete_response.py">Optional[SendingDomainRestrictionDeleteResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/sending_domain_restrictions/{sending_domain_restriction_id}">client.email_security.settings.sending_domain_restrictions.<a href="./src/cloudflare/resources/email_security/settings/sending_domain_restrictions.py">edit</a>(sending_domain_restriction_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/sending_domain_restriction_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/sending_domain_restriction_edit_response.py">Optional[SendingDomainRestrictionEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/sending_domain_restrictions/{sending_domain_restriction_id}">client.email_security.settings.sending_domain_restrictions.<a href="./src/cloudflare/resources/email_security/settings/sending_domain_restrictions.py">get</a>(sending_domain_restriction_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/sending_domain_restriction_get_response.py">Optional[SendingDomainRestrictionGetResponse]</a></code>

### TrustedDomains

Types:

```python
from cloudflare.types.email_security.settings import (
    TrustedDomainCreateResponse,
    TrustedDomainListResponse,
    TrustedDomainDeleteResponse,
    TrustedDomainBatchResponse,
    TrustedDomainEditResponse,
    TrustedDomainGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/trusted_domains">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/trusted_domain_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_create_response.py">Optional[TrustedDomainCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/trusted_domains">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/trusted_domain_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_list_response.py">SyncV4PagePaginationArray[TrustedDomainListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/trusted_domains/{trusted_domain_id}">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">delete</a>(trusted_domain_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_delete_response.py">Optional[TrustedDomainDeleteResponse]</a></code>
- <code title="post /accounts/{account_id}/email-security/settings/trusted_domains/batch">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">batch</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/trusted_domain_batch_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_batch_response.py">Optional[TrustedDomainBatchResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/trusted_domains/{trusted_domain_id}">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">edit</a>(trusted_domain_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/trusted_domain_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_edit_response.py">Optional[TrustedDomainEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/trusted_domains/{trusted_domain_id}">client.email_security.settings.trusted_domains.<a href="./src/cloudflare/resources/email_security/settings/trusted_domains.py">get</a>(trusted_domain_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/trusted_domain_get_response.py">Optional[TrustedDomainGetResponse]</a></code>

### URLIgnorePatterns

Types:

```python
from cloudflare.types.email_security.settings import (
    URLIgnorePatternCreateResponse,
    URLIgnorePatternListResponse,
    URLIgnorePatternDeleteResponse,
    URLIgnorePatternEditResponse,
    URLIgnorePatternGetResponse,
)
```

Methods:

- <code title="post /accounts/{account_id}/email-security/settings/url_ignore_patterns">client.email_security.settings.url_ignore_patterns.<a href="./src/cloudflare/resources/email_security/settings/url_ignore_patterns.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/url_ignore_pattern_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/url_ignore_pattern_create_response.py">Optional[URLIgnorePatternCreateResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/url_ignore_patterns">client.email_security.settings.url_ignore_patterns.<a href="./src/cloudflare/resources/email_security/settings/url_ignore_patterns.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/url_ignore_pattern_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/url_ignore_pattern_list_response.py">SyncV4PagePaginationArray[URLIgnorePatternListResponse]</a></code>
- <code title="delete /accounts/{account_id}/email-security/settings/url_ignore_patterns/{pattern_id}">client.email_security.settings.url_ignore_patterns.<a href="./src/cloudflare/resources/email_security/settings/url_ignore_patterns.py">delete</a>(pattern_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/url_ignore_pattern_delete_response.py">Optional[URLIgnorePatternDeleteResponse]</a></code>
- <code title="patch /accounts/{account_id}/email-security/settings/url_ignore_patterns/{pattern_id}">client.email_security.settings.url_ignore_patterns.<a href="./src/cloudflare/resources/email_security/settings/url_ignore_patterns.py">edit</a>(pattern_id, \*, account_id, \*\*<a href="src/cloudflare/types/email_security/settings/url_ignore_pattern_edit_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/settings/url_ignore_pattern_edit_response.py">Optional[URLIgnorePatternEditResponse]</a></code>
- <code title="get /accounts/{account_id}/email-security/settings/url_ignore_patterns/{pattern_id}">client.email_security.settings.url_ignore_patterns.<a href="./src/cloudflare/resources/email_security/settings/url_ignore_patterns.py">get</a>(pattern_id, \*, account_id) -> <a href="./src/cloudflare/types/email_security/settings/url_ignore_pattern_get_response.py">Optional[URLIgnorePatternGetResponse]</a></code>

## Submissions

Types:

```python
from cloudflare.types.email_security import SubmissionCreateResponse, SubmissionListResponse
```

Methods:

- <code title="post /accounts/{account_id}/email-security/submissions">client.email_security.submissions.<a href="./src/cloudflare/resources/email_security/submissions.py">create</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/submission_create_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/submission_create_response.py">SubmissionCreateResponse</a></code>
- <code title="get /accounts/{account_id}/email-security/submissions">client.email_security.submissions.<a href="./src/cloudflare/resources/email_security/submissions.py">list</a>(\*, account_id, \*\*<a href="src/cloudflare/types/email_security/submission_list_params.py">params</a>) -> <a href="./src/cloudflare/types/email_security/submission_list_response.py">SyncV4PagePaginationArray[SubmissionListResponse]</a></code>
