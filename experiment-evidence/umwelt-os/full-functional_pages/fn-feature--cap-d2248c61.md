# Data ingestion and agent approvals

## What It Is For

External clients can submit documents, chat attachments, finance data, and validated batches of external records for ingestion. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) The ingestion service accepts collection batches, uploads, chat attachments, and finance imports, then normalizes that content into documents. [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) An external client can retrieve an attachment only after its identity and workspace membership have been validated, and attachment reads are limited to owners. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) An external client can retrieve a single approval by its identifier. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) The records describe the decision step only as a check that a request does not break a defined rule, so the exact approval criteria are not fully specified here. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) A signed-in user can retry an ingestion stage from the source editor, but only while the workspace context is still current and the run still exists. Retry requests for a stage or an activation fail when the ingestion run cannot be found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) Collector credentials are issued by the system, and managed collector grants rotate when a connector is activated. [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)

## Who Uses It

- External client
- owner_admin_viewer_role
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-ING-04 | Read an approval | command | External client [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |
| UC-ING-02 | Retrieve a chat attachment for an external client | command | External client [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |
| UC-ING-05 | Receive external data batch | command | External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-ING-10 | Submit a chat attachment for ingestion | command | External client [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |
| UC-ING-12 | Import finance data from an external client | command | External client [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |
| UC-ING-03 | Issue collector credential for data source | command | External client [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |
| UC-ING-11 | Upload a document for ingestion | command | External client [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |
| UC-ING-01 | Decide approval | command | Any authenticated user [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |
| UC-ING-06 | Retry stage: {stage} | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-07 | Retry a source ingestion run from the source editor | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-08 | Retry activation | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-09 | Retry activation | command | Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-14 | Refresh document list | query | Any authenticated user [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |
| UC-ING-13 | Retry stage: {stage} | query | Any authenticated user [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |

### UC-ING-04: Read an approval

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-04 [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Goal: An external client retrieves one approval by its identifier. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Actors: External client [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Trigger: GET /api/v1/approvals/{approval_id} [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
- Confidence: inferred [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)

#### Main Flow

1. The external client requests one approval by its identifier. [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)
2. The system checks that the approval identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293)



### UC-ING-02: Retrieve a chat attachment for an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-02 [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Goal: Give an external client access to a chat attachment document after validating the caller's identity and workspace membership. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Actors: External client [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Trigger: GET /api/v1/ingestion/chat-attachments/{document_id} [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
- Confidence: inferred [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)

#### Preconditions

- Requires default workspace read. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)

#### Main Flow

1. An external client requests a chat attachment by its document identifier. [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)
2. The system checks that the actor identifier is a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that the membership revision is a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Chat attachment not found". [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)

#### Business Rules

- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-75: Rejected with "Chat attachment not found" when the document is None or the source is not a chat attachments source; states None [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684)



### UC-ING-05: Receive external data batch

#### Summary

- Id: UC-ING-05 [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Goal: Accept a validated batch of external records for ingestion while rejecting oversized, malformed, or trust-violating submissions. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Actors: External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Trigger: POST /api/v1/ingestion/batches [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Confidence: confirmed [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Main Flow

1. The external client submits a batch of records to the ingestion intake. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
2. The system validates the batch against the required ID format, a batch key of 1 to 255 characters, a connector revision of at least 1, a source generation of at least 1 within its value limit, a cursor after value of at most 4096 characters, and a records list of 1 to 500 items. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks whether the cursor value exceeds 4096 UTF-8 bytes. [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
4. The system checks whether the serialized batch payload exceeds 10 MiB. [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
5. The system checks that the request does not break this rule: provider record metadata is reserved for trusted normalization. [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
6. The system re-checks the request limits: batch key length of 1 to 255 characters, connector revision of at least 1, cursor before and cursor after of at most 4096 characters, records count of 1 to 500 items, and source generation of at least 1. [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Cursor exceeds 4096 UTF-8 bytes". [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- If the condition is not met, the system shows "Batch payload exceeds 10 MiB". [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- If the condition is not met, the system shows "provider record metadata is reserved for trusted normalization". [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- If records is invalid, the system shows "alpha_vantage_result_exceeds_point_limit". [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-517: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-81: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-ING-01: Batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-ING-02: Batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-ING-06: Connector revision must be at least 1 [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)
- BR-ING-09: Cursor after must be at most 4096 characters long [ingestion/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L63-L63)
- BR-ING-106: Rejected with "Batch payload exceeds 10 MiB" when the UTF-8 encoded size of the batch payload is greater than 10 * 1024 * 1024 bytes [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- BR-ING-12: Cursor before must be at most 4096 characters long [ingestion/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L62-L62)
- BR-ING-210: Rejected with "Cursor exceeds 4096 UTF-8 bytes" when the value is present and its UTF-8 encoding is longer than 4096 bytes [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- BR-ING-218: Rejected with "provider record metadata is reserved for trusted normalization" when the record metadata contains any reserved key for provider records, world data, owner Telegram proof, or native Telegram data (states: native, owner, reserved; roles: owner) [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- BR-ING-24: Records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-ING-25: Records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-ING-29: Source generation must be at least 1 [ingestion/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L59-L59)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)



### UC-ING-10: Submit a chat attachment for ingestion

#### Summary

- Id: UC-ING-10 [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Goal: Let an external client send a chat attachment into the personal knowledge base for ingestion. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Actors: External client [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Trigger: POST /api/v1/ingestion/chat-attachments [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)
- Confidence: confirmed [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

#### Main Flow

1. The external client submits a chat attachment to the ingestion service. [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-12: Import finance data from an external client

#### Summary

- Id: UC-ING-12 [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Goal: Let an external client submit finance data to the ingestion service for import into the knowledge base. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Actors: External client [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Trigger: POST /api/v1/ingestion/finance-import [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)
- Confidence: confirmed [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)

#### Main Flow

1. The external client submits a finance data import request to the ingestion service. [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-03: Issue collector credential for data source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-03 [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Goal: The system checks that the request does not break this rule: Managed collector grants rotate during connector activation. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Actors: External client [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Trigger: POST /api/v1/ingestion/sources/{source_id}/collector-credential [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
- Confidence: inferred [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)

#### Main Flow

1. An external client submits a request to issue a collector credential for a specified data source. [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)
2. The system checks that the source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the acting user is identified by a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that managed collector grants can be rotated during connector activation. [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Managed collector grants rotate during connector activation". [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-125: Rejected with "Managed collector grants rotate during connector activation" [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78)



### UC-ING-11: Upload a document for ingestion

#### Summary

- Id: UC-ING-11 [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Goal: An external client submits a document so that it enters the ingestion pipeline. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Actors: External client [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Trigger: POST /api/v1/ingestion/upload [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)
- Confidence: confirmed [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)

#### Main Flow

1. The external client submits a document upload to the ingestion service. [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485)


> Coverage: the analysed code path for this use case is incomplete.


### UC-ING-01: Decide approval

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-01 [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Goal: The system checks that the request does not break this rule: response.ok. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Actors: Any authenticated user [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Trigger: Any authenticated user starts "Decide approval" on Conversation agent activity [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
- Confidence: inferred [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Main Flow

1. Any authenticated user starts a decision on an approval from the Conversation agent activity screen. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
2. The system sends the chosen decision for that approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server reported success, and if it did not, it reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the chosen decision for that approval to the server. [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Conversation agent activity [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125)



### UC-ING-06: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-06 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry stage: {stage}" on Sync history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists before returning its receipt. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If no ingestion run matches the request, the system returns "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-182: Rejected with "Ingestion run not found" when the run is None [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Screens

- Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-07: Retry a source ingestion run from the source editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-07 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: Let a signed-in user retry an ingestion stage from the source editor only while the workspace context is still current and the run exists. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry" on Source editor body [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. The user chooses Retry in the Source editor body. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run to be retried exists. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- The system rejects the request when the actor ID is not a positive whole number, with the message 'A positive actor ID is required'. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system rejects the request when the membership revision is not a positive whole number, with the message 'A positive membership revision is required'. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- The system returns the message 'Ingestion run not found' when the run does not exist. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-182: Rejected with "Ingestion run not found" when the run is None [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Screens

- Source editor body [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-08: Retry activation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-08 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry activation" on Editor history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Editor history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists, and if it does not, the request fails with "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-182: Rejected with "Ingestion run not found" when the run is None [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Screens

- Editor history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-09: Retry activation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-09 [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Goal: The system checks that the request does not break this rule: Ingestion run not found. [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Actors: Any authenticated user [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Trigger: Any authenticated user chooses "Retry activation" on Run history [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
- Confidence: inferred [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)

#### Main Flow

1. Any authenticated user opens Run history and chooses "Retry activation". [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the ingestion run exists for the given run and stage. [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-182: Rejected with "Ingestion run not found" when the run is None [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251)

#### Screens

- Run history [sources/source-entry.tsx:628-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/source-entry.tsx#L628-L643)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030)



### UC-ING-14: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-14 [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Goal: not stated [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Actors: Any authenticated user [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Trigger: Any authenticated user chooses "Refresh document list" on Upload [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
- Confidence: inferred [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)

#### Preconditions

- Requires workspace observer read. [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)

#### Main Flow

1. Any authenticated user opens Upload and chooses "Refresh document list". [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Ingestion run not found. [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Ingestion run not found". [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "Workspace owner required". [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2862: Rejected with "Workspace owner required" when the caller's scope role is not owner or admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-ING-173: Rejected with "Ingestion run not found" when the result is None and the states are None [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180)

#### Screens

- Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478)



### UC-ING-13: Retry stage: {stage}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ING-13 [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Goal: not stated [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Actors: Any authenticated user [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Trigger: Any authenticated user chooses "Retry stage: {stage}" on Sync history [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
- Confidence: inferred [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)

#### Main Flow

1. Any authenticated user opens Sync history and chooses "Retry stage: {stage}". [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Source not found. [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [ingestion/routes.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L72-L73)
- If the condition is not met, the system shows "Source not found". [ingestion/routes.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L224-L225)

#### Business Rules

- BR-GEN-1013: Rejected with "Source not found" when the connector source cannot be found, state None [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2732: Rejected with "Source not found" when the result is None [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2996: Rejected with "Connector source not found" when the source does not exist or its provider is not in the supported provider scopes [_routes/peers.py:523-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L523-L529)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-883: Rejected with "Workspace owner required" when the requester's role is not owner (states: owner; roles: owner, workspace owner) [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)
- BR-GEN-909: Rejected with "Workspace owner required" [workspaces/access.py:89-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L89-L94)

#### Screens

- Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183)

#### Test Scenarios

- [Test Scenarios: Data ingestion and agent approvals](fn-tests--cap-d2248c61) [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025)



## Screens

| Screen | Route |
|---|---|
| Conversation agent activity  | — |
| Sync history [sources/sync-history.tsx:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/sync-history.tsx#L183-L183) | — |
| Upload [ingestion/upload.tsx:22-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/ingestion/upload.tsx#L22-L32) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Data ingestion and agent approvals](fn-rules--cap-d2248c61) [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L237-L237).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-8 | Which business capability do the labels of cap-d2248c61 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-ING-04 | `read_approval` [agents/routes.py:292-293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L292-L293) |
| UC-ING-02 | `get_chat_attachment` [ingestion/routes.py:683-684](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L683-L684) |
| UC-ING-05 | `receive_batch` [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-ING-10 | `upload_chat_attachment` [ingestion/routes.py:645-650](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L645-L650) |
| UC-ING-12 | `upload_finance_import` [ingestion/routes.py:504-509](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L504-L509) |
| UC-ING-03 | `issue_collector_credential` [ingestion/routes.py:77-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L77-L78) |
| UC-ING-11 | `upload_document` [ingestion/routes.py:479-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L479-L485) |
| UC-ING-01 | `decideApproval` [agents/api.ts:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L125-L125) |
| UC-ING-06 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-07 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-08 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-09 | `retryRun` [sources/api.ts:1030-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1030-L1030) |
| UC-ING-14 | — [sources/api.ts:1017-1017](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1017-L1017) [sources/api.ts:478-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L478-L478) |
| UC-ING-13 | — [sources/api.ts:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1025-L1025) |
