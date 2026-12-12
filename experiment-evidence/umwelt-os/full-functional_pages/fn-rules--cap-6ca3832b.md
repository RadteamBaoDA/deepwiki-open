# Business Rules: Connector data source management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-CONN-01 | Rule name must be between 1 and 160 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) | validation | api |  |
| BR-CONN-02 | Rule name must be between 1 and 160 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) | validation | api |  |
| BR-CONN-03 | Rule name must be between 1 and 160 characters long [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45) | validation | api |  |
| BR-CONN-04 | Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | validation | api |  |
| BR-CONN-05 | Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) | validation | api |  |
| BR-CONN-06 | Rejected with "Alpha Vantage source generation changed" [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335) | validation | — |  |
| BR-CONN-07 | Rejected with "Operation not found" when the exception status code is 401, 403 or 409, with state status [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) | validation | — |  |
| BR-CONN-08 | Rejected with "Source type does not match the registered provider" when an expected type is provided and the source type differs from the expected type (state None) [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | validation | — |  |
| BR-CONN-09 | Rejected with "An explicit Source scope is required" when the request scope is not a workspace context, an admin workspace read context, or an internal job scope [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21) | validation | — |  |
| BR-CONN-10 | Rejected with "Admin workspace access is read-only" when a lock is held and the scope is an admin workspace read context [relationships/_common.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L54-L55) [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67) | validation | — |  |
| BR-CONN-11 | Rejected with "Provider credential encryption is unavailable" when no key is provided while the credential is in the unavailable state [connectors/routes.py:218-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L218-L219) | validation | — |  |
| BR-CONN-12 | Rejected with "At least one non-null field is required" when the update sets no fields, or any field it sets has the value None in the None state [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208) | validation | — |  |
| BR-CONN-13 | Rejected with "Operation not found" when the operation is missing [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58) | validation | — |  |
| BR-CONN-14 | Rejected with "Source generation changed; reload before sampling" when the expected source generation in the payload differs from the source's generation [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335) | validation | — |  |
| BR-CONN-15 | The condition of this rule could not be worded in business terms. (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | validation | — |  |
| BR-CONN-16 | Rejected with "Local-service connectors are restricted to the instance operator" [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | validation | — |  |
| BR-CONN-17 | Rejected with "Connector configuration revision changed" when the provisioning row is missing or its desired revision differs from the expected connector revision, in the None or provisioning state [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216) | validation | — |  |
| BR-CONN-18 | Rejected with "Source impact includes private activity counts" when the scope role is admin viewer [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174) | validation | — |  |
| BR-CONN-19 | Rejected with "Provider is not registered" when a provider is selected but no expected value is available [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | validation | — |  |
| BR-CONN-20 | Source purge run can change from any state to failed. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) | state | — |  |
| BR-CONN-21 | Source purge run can change from queued to deleted. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) | state | — |  |
| BR-CONN-22 | Source purge run can change from any state to failed. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) | state | — |  |
| BR-CONN-23 | Source purge run can change from any state to running. [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) | state | — |  |
| BR-CONN-24 | Source purge run can change from any state to succeeded. [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) | state | — |  |
| BR-CONN-25 | Source purge run can change from any state to failed. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) | state | — |  |
| BR-CONN-26 | Source purge run can change from any state to succeeded. [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) | state | — |  |
| BR-CONN-27 | The system derives the connector calculation result for this rule. [_worker/cleanup.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L106-L106) | calculation | — |  |
| BR-CONN-28 | Memory unresolved count must be at least 0 [documents/models.py:317-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L317-L319) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-CONN-01 | `SourceCreate.name (max_length)` [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) |
| BR-CONN-02 | `SourceCreate.name (min_length)` [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) |
| BR-CONN-03 | `SourcePatch.name (min_length)` [sources/schemas.py:45-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L45-L45) |
| BR-CONN-04 | `SourceCreate.provider (custom)` [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) |
| BR-CONN-05 | `SourceCreate.type (custom)`, `type (custom)` [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) |
| BR-CONN-06 | `source generation changed` [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335) |
| BR-CONN-07 | `access-lost-maps-to-404` [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) |
| BR-CONN-08 | `SourceCreate.validate_provider_type.guard_type_mismatch` [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) |
| BR-CONN-09 | `scope_type_must_be_admitted` [sources/_scope.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L20-L21) |
| BR-CONN-10 | `_admit.read_only_admin`, `admin_context_cannot_lock` [relationships/_common.py:54-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L54-L55) [sources/_scope.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/_scope.py#L66-L67) |
| BR-CONN-11 | `encryption key missing` [connectors/routes.py:218-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L218-L219) |
| BR-CONN-12 | `guard:patch-non-null-field` [sources/routes.py:205-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L205-L208) |
| BR-CONN-13 | `unknown-operation-not-found` [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58) |
| BR-CONN-14 | `source generation changed` [_routes/config.py:332-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L332-L335) |
| BR-CONN-15 | `guard:builtin-already-added` Condition: `payload.provider in connectors.BUILTIN_PROVIDERS and await public.list_provider_sources(...)` [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) |
| BR-CONN-16 | `guard:local-service-operator` [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) |
| BR-CONN-17 | `connector revision changed` [connectors/routes.py:212-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L212-L216) |
| BR-CONN-18 | `guard:impact-admin-viewer` [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174) |
| BR-CONN-19 | `SourceCreate.validate_provider_type.guard_unregistered` [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) |
| BR-CONN-20 | `rule.state_transition:554:documents_status` [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) |
| BR-CONN-21 | `rule.state_transition:685:documents_status` [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) |
| BR-CONN-22 | `SourcePurgeOperation.memory_status->failed` [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) |
| BR-CONN-23 | `transition:memory_status_running` [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) |
| BR-CONN-24 | `transition:memory_status_succeeded` [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) |
| BR-CONN-25 | `SourcePurgeOperation.status->failed`, `rule.state_transition:555:status` [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) |
| BR-CONN-26 | `SourcePurgeOperation.status->succeeded` [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) |
| BR-CONN-27 | `memory_unresolved_accumulate` [_worker/cleanup.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L106-L106) |
| BR-CONN-28 | `memory_unresolved_count (min)` [documents/models.py:317-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L317-L319) |
