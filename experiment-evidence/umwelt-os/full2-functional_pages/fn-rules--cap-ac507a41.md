# Business Rules: Dashboards, Daily Briefs and Data Sources

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-DAS2-01 | Auto source ids may contain at most 64 items [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) | validation | api |  |
| BR-DAS2-02 | Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) | validation | api |  |
| BR-DAS2-03 | Data Source name must be between 1 and 200 characters long [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) | validation | api |  |
| BR-DAS2-04 | Preview fingerprint must match the required format [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) | validation | api |  |
| BR-DAS2-05 | Provider is not registered [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | validation | api |  |
| BR-DAS2-06 | Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) | validation | api |  |
| BR-DAS2-07 | Rejected with "Weather tile: ${response.status}" when the load response is not successful and the state is status [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116) | validation | — |  |
| BR-DAS2-08 | Rejected with "Operation not found" when the exception status code is 401, 403, or 409, and the state is status [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) | validation | — |  |
| BR-DAS2-09 | Rejected with "Source type does not match the registered provider" when an expected value is supplied and the object's type differs from the expected type; the state is None [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) | validation | — |  |
| BR-DAS2-10 | Rejected with "Brief not found" when the requested item is not found [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958) | validation | — |  |
| BR-DAS2-11 | Rejected with "slot {slot_id} must contain distinct source IDs" when the source identifiers contain duplicate values [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433) | validation | — |  |
| BR-DAS2-12 | Rejected with "Operation not found" when the operation is missing for a source purge view or search [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58) | validation | — |  |
| BR-DAS2-13 | Rejected when the provider is a built-in provider and sources already exist for it in the public provider listing (code builtin_already_added) [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) | validation | — |  |
| BR-DAS2-14 | Rejected with "Local-service connectors are restricted to the instance operator" when the provider is a local service provider and the user is not an instance operator [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) | validation | — |  |
| BR-DAS2-15 | Rejected with "Source impact includes private activity counts" when the access role is the admin viewer role [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174) | validation | — |  |
| BR-DAS2-16 | Rejected with "Provider is not registered" when a provider is selected and no expected value is provided [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) | validation | — |  |
| BR-DAS2-17 | Rejected with "replace mode requires target, expected_revision, and replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is not confirmed [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478) | validation | — |  |
| BR-DAS2-18 | Rejected with "append mode requires target and expected_revision, without replace_confirmed" when the target dashboard ID is missing, or the expected revision is missing, or the replacement is confirmed (only when `self.mode == "append"`) [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470) | validation | — |  |
| BR-DAS2-19 | Rejected with "create mode cannot include replacement fields" when the target dashboard ID is provided, or the expected revision is provided, or the replacement is confirmed (only when `self.mode == "create"`) [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461) | validation | — |  |
| BR-DAS2-20 | Source Purge Run can change from any state to failed. [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) | state | — |  |
| BR-DAS2-21 | Source Purge Run can change from queued to deleted. [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) | state | — |  |
| BR-DAS2-22 | Source Purge Run can change from any state to failed. [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) | state | — |  |
| BR-DAS2-23 | Source Purge Run can change from any state to running. [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) | state | — |  |
| BR-DAS2-24 | Source Purge Run can change from any state to succeeded. [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) | state | — |  |
| BR-DAS2-25 | Source Purge Run can change from any state to failed. [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) | state | — |  |
| BR-DAS2-26 | Source Purge Run can change from any state to succeeded. [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) | state | — |  |
| BR-DAS2-27 | This calculation rule applies to no specific operation, screen, or actor. [_worker/cleanup.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L106-L106) | calculation | — |  |
| BR-DAS2-28 | Memory unresolved count must be at least 0 [documents/models.py:317-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L317-L319) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-DAS2-01 | `auto_source_ids (max_length)` [dashboard/schemas.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L414-L414) |
| BR-DAS2-02 | `SourceCreate.name (max_length)` [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) |
| BR-DAS2-03 | `SourceCreate.name (min_length)` [sources/schemas.py:21-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L21-L21) |
| BR-DAS2-04 | `preview_fingerprint (pattern)` [dashboard/schemas.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L442-L442) |
| BR-DAS2-05 | `SourceCreate.provider (custom)` [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) |
| BR-DAS2-06 | `SourceCreate.type (custom)`, `type (custom)` [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) |
| BR-DAS2-07 | `weather-tile-response-not-ok` [gadgets/weather-raster.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/weather-raster.ts#L116-L116) |
| BR-DAS2-08 | `access-lost-maps-to-404` [sources/system_routes.py:48-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L48-L53) |
| BR-DAS2-09 | `SourceCreate.validate_provider_type.guard_type_mismatch` [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) |
| BR-DAS2-10 | `brief not found` [dashboard/routes.py:957-958](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L957-L958) |
| BR-DAS2-11 | `PresetPreviewRequest.ensure_unique_slot_sources.slot` [dashboard/schemas.py:432-433](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L432-L433) |
| BR-DAS2-12 | `unknown-operation-not-found` [sources/system_routes.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/system_routes.py#L57-L58) |
| BR-DAS2-13 | `guard:builtin-already-added` [sources/routes.py:125-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L125-L131) |
| BR-DAS2-14 | `guard:local-service-operator` [sources/routes.py:118-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L118-L124) |
| BR-DAS2-15 | `guard:impact-admin-viewer` [sources/routes.py:171-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L171-L174) |
| BR-DAS2-16 | `SourceCreate.validate_provider_type.guard_unregistered` [sources/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L33-L34) |
| BR-DAS2-17 | `PresetApplyRequest.ensure_mode_fields_match:replace` [dashboard/schemas.py:471-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L471-L478) |
| BR-DAS2-18 | `PresetApplyRequest.ensure_mode_fields_match:append` [dashboard/schemas.py:463-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L463-L470) |
| BR-DAS2-19 | `PresetApplyRequest.ensure_mode_fields_match:create` [dashboard/schemas.py:456-461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L456-L461) |
| BR-DAS2-20 | `rule.state_transition:554:documents_status` [sources/worker.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L554-L554) |
| BR-DAS2-21 | `rule.state_transition:685:documents_status` [sources/worker.py:685-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L685-L685) |
| BR-DAS2-22 | `SourcePurgeOperation.memory_status->failed` [sources/worker.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L1301-L1301) |
| BR-DAS2-23 | `transition:memory_status_running` [sources/worker.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L884-L884) |
| BR-DAS2-24 | `transition:memory_status_succeeded` [sources/worker.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L912-L912) |
| BR-DAS2-25 | `SourcePurgeOperation.status->failed`, `rule.state_transition:555:status` [sources/worker.py:488-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L488-L488) [sources/worker.py:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L555-L555) |
| BR-DAS2-26 | `SourcePurgeOperation.status->succeeded` [sources/worker.py:441-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/worker.py#L441-L442) |
| BR-DAS2-27 | `memory_unresolved_accumulate` [_worker/cleanup.py:106-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_worker/cleanup.py#L106-L106) |
| BR-DAS2-28 | `memory_unresolved_count (min)` [documents/models.py:317-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/models.py#L317-L319) |
