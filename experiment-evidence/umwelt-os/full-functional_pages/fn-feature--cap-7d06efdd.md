# External data source collection and ingestion

## What It Is For

Before a sync starts, the source is confirmed as eligible and current, so collection runs against the current version of the source rather than an outdated one. [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) Records are retrieved from a source only after the request has been validated, authorized, and confirmed as current. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) When a provider reports that a source has no new data, the platform accepts that report only after checking that the workspace, source, provider, and collection fence all match. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) Item lists must contain between 1 and 25 entries, and the number of updates received in one batch must fall between 0 and 500. [translations/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/schemas.py#L51-L51) [connectors/native_fetch.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L86-L86) Scheduled collection times must include a time zone, which keeps the timing of the next collection clear for every user. [service/schemas.py:1012-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1012-L1013) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97) Module and source identifiers must be between 1 and 128 characters, which keeps records consistent across the platform. [settings/schemas.py:104-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L104-L104)

## Who Uses It

- External client

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MODU-06 | [Retrieve an agent profile](fn-uc--UC-MODU-06) | command | External client [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-MODU-05 | Collect RSS records for a connector source | command | External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) |
| UC-MODU-02 | Record a no-change collection result for a connector source | command | External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-MODU-04 | [Submit provider fetch request for a connector source](fn-uc--UC-MODU-04) | command | External client [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-MODU-07 | Sync a connector source | command | External client [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-MODU-11 | Validate a connector source | command | External client [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-MODU-03 | nightly Content Translation Job | command | Timer [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-MODU-01 | [Translate brief text into a chosen language](fn-uc--UC-MODU-01) | command | Any authenticated user [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-MODU-09 | [Save retention settings for module lifecycle](fn-uc--UC-MODU-09) | command | owner [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) |
| UC-MODU-08 | [Save translation settings](fn-uc--UC-MODU-08) | command | Any authenticated user [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-MODU-10 | [Translate workspace content](fn-uc--UC-MODU-10) | command | Any authenticated user [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-MODU-12 | View/Search ModuleLifecycleRecord | query | Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) |

### UC-MODU-05: Collect RSS records for a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODU-05 [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
- Goal: An external client retrieves RSS records from a connector source only after the request is validated, authorized, and confirmed as current. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
- Actors: External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
- Trigger: GET /api/v1/connectors/sources/{source_id}/rss [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
- Confidence: inferred [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)

> Note: +8 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
> Note: flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)

#### Main Flow

1. An external client requests the RSS records of a connector source. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
2. The request is checked for a well-formed ID, a connector revision of at least 1, a source generation of at least 1 within its value limit, a cursor of at most 4096 characters, at most 500 records, and the alpha_vantage_result_exceeds_point_limit rule. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that a valid workspace ID is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1240-1241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1240-L1241)
5. The system checks that the source, source generation, and connector revision still match the current collection fence. [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
6. The system checks that the account ID is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1240-1241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1240-L1241)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-121: Cursor after must be at most 4096 characters long [service/schemas.py:1036-1036](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1036-L1036)
- BR-GEN-124: Cursor before must be at most 4096 characters long [service/schemas.py:1035-1035](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1035-L1035)
- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1376: Rejected with "Workspace access fence changed" when an expected value is provided and the fence differs from the expected value (state None) [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-1907: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2849: Rejected with "Source collector authentication required" when the authorization scheme is not bearer or no token is provided [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2850: Rejected with "Authentication required" when the scope is neither internal job scope nor workspace context [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2858: Rejected with "Source collector authentication required" when the scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3014: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-517: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-593: Source generation must be at least 1 [service/schemas.py:1037-1037](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1037-L1037)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-81: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-83: Connector revision must be at least 1 [service/schemas.py:1038-1038](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1038-L1038)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MODU-31: Rejected when the source provider is a native provider (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-MODU-41: Rejected with "Connector collection fence is stale" [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)

#### Open Questions

- +8 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)
- flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODU-02: Record a no-change collection result for a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODU-02 [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Goal: An external client reports that a connector source has no new data, and the system accepts the report only after verifying the workspace, source, provider, and collection fence. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Actors: External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Trigger: POST /api/v1/connectors/sources/{source_id}/no-changes [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Confidence: inferred [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

> Note: +8 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Main Flow

1. External client calls POST /api/v1/connectors/sources/{source_id}/no-changes. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
2. The system checks that the source identifier has the required format, the source generation is at least 1, and the source generation is within its value limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that a valid workspace ID is provided for the workspace. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
5. The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
6. The system checks that the account ID is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)

#### Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1376: Rejected with "Workspace access fence changed" when an expected value is provided and the fence differs from the expected value (state None) [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-1907: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-268: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-2849: Rejected with "Source collector authentication required" when the authorization scheme is not bearer or no token is provided [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2850: Rejected with "Authentication required" when the scope is neither internal job scope nor workspace context [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2858: Rejected with "Source collector authentication required" when the scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3014: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-494: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-495: Providers (comma separated) must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-496: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MOD-04: Providers (comma separated) may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-MODU-31: Rejected when the source provider is a native provider (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-MODU-54: Rejected with "Connector collection fence is stale" when the collection fence is not satisfied for the source's generation and connector revision, in the provisioning or stale state [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461) [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Open Questions

- +8 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)



### UC-MODU-07: Sync a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODU-07 [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)
- Goal: Accept a sync request for a connector source only after identity, authorization, provider and collection-fence checks pass, so that collection runs against the current source generation. [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)
- Actors: External client [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)
- Trigger: POST /api/v1/connectors/sources/{source_id}/sync [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)
- Confidence: inferred [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)

> Note: +14 more in the rule catalogue [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)

#### Main Flow

1. The external client sends a request to sync a connector source. [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)
2. The system checks the entered data (Id must match the required format; Connector revision must be at least 1; Source generation must be at least 1; Records may contain at most 500 items; Batch key must be at most 255 characters long; Batch key must be at least 1 characters long; Cursor after must be at most 4096 characters long; Records may contain at least 1 items; alpha_vantage_result_exceeds_point_limit; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the workspace ID is valid, and a valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450)
5. The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461)
6. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)

#### Business Rules

- BR-CON2-05: Collection schedule must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the catalog is missing while the request is in the None state [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1376: Rejected with "Workspace access fence changed" when an expected value is provided and the fence differs from the expected value (state None) [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-1907: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-1996: Rejected with "At least one GitHub resource must be enabled" when none of the include issues, include pulls, include commits, or include releases options is selected [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-232: History horizon (days) must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-234: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2849: Rejected with "Source collector authentication required" when the authorization scheme is not bearer or no token is provided [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2850: Rejected with "Authentication required" when the scope is neither internal job scope nor workspace context [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2858: Rejected with "Source collector authentication required" when the scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2910: Rejected with "GitHub repository must be a single repository name" when the GitHub repository name is '.' or '..', or ends with '.git' regardless of letter case [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3014: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3031: Rejected with "Source is not an MCP collection source" when the source type is not the provider type required for this operation [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3178: Rejected with "Unknown section for this provider" [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3360: Rejected with "Source is not active" [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-48: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-49: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-517: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-GEN-553: Unsupported MCP collection interval [connectors/mcp.py:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L116-L116)
- BR-GEN-554: Collection schedule must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109)
- BR-GEN-579: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-580: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-643: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-81: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GOA-24: Time zone must be between 1 and 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-ING-01: Batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-ING-02: Batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-ING-06: Connector revision must be at least 1 [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)
- BR-ING-09: Cursor after must be at most 4096 characters long [ingestion/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L63-L63)
- BR-ING-12: Cursor before must be at most 4096 characters long [ingestion/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L62-L62)
- BR-ING-24: Records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-ING-25: Records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-ING-29: Source generation must be at least 1 [ingestion/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L59-L59)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MODU-31: Rejected when the source provider is a native provider (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-MODU-54: Rejected with "Connector collection fence is stale" when the collection fence is not satisfied for the source's generation and connector revision, in the provisioning or stale state [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461) [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)

#### Open Questions

- +14 more in the rule catalogue [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427)



### UC-MODU-11: Validate a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODU-11 [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
- Goal: Confirm that a connector source is eligible and current before its validation proceeds for an external client. [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
- Actors: External client [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
- Trigger: POST /api/v1/connectors/sources/{source_id}/validate [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
- Confidence: inferred [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)

> Note: +19 more in the rule catalogue [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
> Note: flow may be incomplete [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)

#### Main Flow

1. The external client submits a validation request for a connector source identified by its source ID. [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
2. The system checks the entered data (Id must match the required format; Backend revision must be at least 1; Connector revision must be at least 1; Source generation must be at least 1; Name must be at most 160 characters long; Name must be at least 1 characters long; Name must be at most 120 characters long; Name must be at most 200 characters long; Name is required; Entity ids must be at most 100; Name must be at most 300 characters long; nameRequired; Protocol must pass its custom check; Hostname must pass its custom check; Name must be at most 128 characters long; Source generation has a value limit; Invalid workspace name). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33)
3. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1150-1151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1150-L1151)
4. The system checks that the request does not break this rule: Connector validation fence is stale. [connectors/routes.py:1152-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1152-L1160)
5. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system checks that the request does not break this rule: Connector validation fence changed during validation. [connectors/routes.py:1185-1195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1185-L1195)

#### Alternative and Exception Flows

- The request is refused because a valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request is refused because a positive actor ID is required. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request is refused because a positive membership revision is required. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request is refused because source identity and generation must be supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request is refused because a valid source ID and positive generation are required. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request is refused with "Source collector authentication required" because the bearer credential is missing or malformed. [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- The request is refused with "Source collector authentication required" because no authorized scope was found for the credential. [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- The request is refused with "Source not found" because no matching source exists. [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1150-1151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1150-L1151)
- If the condition is not met, the system shows "Connector validation fence is stale". [connectors/routes.py:1152-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1152-L1160)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The request is refused because a valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The request is refused because a positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)

#### Business Rules

- BR-CON-03: Backend revision must be at least 1 [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33)
- BR-CON2-05: Collection schedule must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-DAS-02: Hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-DAS-10: Protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the catalog is missing while the request is in the None state [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1376: Rejected with "Workspace access fence changed" when an expected value is provided and the fence differs from the expected value (state None) [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-162: Entity reference IDs must be at most 100 [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55) [goals/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L60-L60)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-1907: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-1989: Rejected with "URL resolves to a non-public address" when the addresses are missing, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-1996: Rejected with "At least one GitHub resource must be enabled" when none of the include issues, include pulls, include commits, or include releases options is selected [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-232: History horizon (days) must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-234: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-2524: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the scheme is neither http nor https, the hostname is missing, or the URL contains a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-268: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-2849: Rejected with "Source collector authentication required" when the authorization scheme is not bearer or no token is provided [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2850: Rejected with "Authentication required" when the scope is neither internal job scope nor workspace context [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2858: Rejected with "Source collector authentication required" when the scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2910: Rejected with "GitHub repository must be a single repository name" when the GitHub repository name is '.' or '..', or ends with '.git' regardless of letter case [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3014: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3031: Rejected with "Source is not an MCP collection source" when the source type is not the provider type required for this operation [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3178: Rejected with "Unknown section for this provider" [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3360: Rejected with "Source is not active" [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-37: Backend revision must be at least 1 [service/schemas.py:1050-1050](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1050-L1050)
- BR-GEN-409: Invalid workspace name [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [tools/mcp_schemas.py:292-292](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L292-L292)
- BR-GEN-415: NameRequired [chat/models.py:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L424-L424) [dashboard/gadget-editor.tsx:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor.tsx#L167-L167)
- BR-GEN-48: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-49: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-494: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-495: Providers (comma separated) must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-496: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-553: Unsupported MCP collection interval [connectors/mcp.py:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L116-L116)
- BR-GEN-554: Collection schedule must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109)
- BR-GEN-579: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-580: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-591: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-GEN-592: Source generation must be at least 1 [service/schemas.py:1047-1047](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1047-L1047)
- BR-GEN-643: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-703: Page URL must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-704: Page URL must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-GEN-730: Weight has a value limit [news/topic-settings.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/topic-settings.tsx#L55-L55)
- BR-GEN-81: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-GEN-82: Connector revision must be at least 1 [service/schemas.py:1048-1048](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1048-L1048)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GOA-24: Time zone must be between 1 and 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-ING-30: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-MOD-04: Providers (comma separated) may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-MODU-31: Rejected when the source provider is a native provider (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-MODU-42: Rejected with "Connector validation fence changed during validation" [connectors/routes.py:1185-1195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1185-L1195)
- BR-MODU-43: Rejected with "Connector validation fence is stale" [connectors/routes.py:1152-1160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1152-L1160)
- BR-OTH-27: Rule name must be between 1 and 160 characters long [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284) [dashboard/schemas.py:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L42-L42)
- BR-REP-26: Source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)

#### Open Questions

- +19 more in the rule catalogue [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)
- flow may be incomplete [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODU-03: nightly Content Translation Job

#### Summary

- Id: UC-MODU-03 [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Goal: The system deletes Content Translation Job, Translation Batch. [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Actors: Timer [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Trigger: nightly [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Side effects: Translation Batch [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
- Confidence: confirmed [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)

#### Main Flow

1. The system runs the scheduled job (['DAY hour=3 minute=17', 'nightly']). [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)
2. The system deletes the content translation jobs and translation batches that are no longer needed. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Postconditions

- The system deletes the content translation jobs and translation batches that are no longer needed. [translations/lifecycle.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L59-L63) [translations/lifecycle.py:65-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/lifecycle.py#L65-L69)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554)



### UC-MODU-12: View/Search ModuleLifecycleRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODU-12 [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Goal: not stated [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Actors: Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Trigger: Any authenticated user starts "View/Search ModuleLifecycleRecord" on Agent settings workspace [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Confidence: inferred [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

> Note: flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Preconditions

- Requires account, default workspace read. [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Main Flow

1. Any authenticated user starts "View/Search ModuleLifecycleRecord" on Agent settings workspace. [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "An explicit Agents workspace scope is required". [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- If the condition is not met, the system shows "Workspace owner required". [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49)
- If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51)
- If the condition is not met, the system shows "Duplicate module id". [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- If the condition is not met, the system shows "Module {descriptor.id} has missing dependencies". [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)

#### Business Rules

- BR-GEN-1255: Rejected with "Duplicate module id" when the descriptor's identifier is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-GEN-1537: Rejected with "An explicit Agents workspace scope is required" when the request scope is not a workspace context or an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1892: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-GEN-2125: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2861: Rejected with "Workspace owner required" [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3151: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace setting is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-7d06efdd) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Open Questions

- flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)


> Coverage: the analysed code path for this use case is incomplete.


## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Brief text translate  | — |
| Lifecycle settings [settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Translate  | — |
| Translation settings screen [settings/translation-settings.tsx:18-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/translation-settings.tsx#L18-L107) | — |

## Data

- Content Translation Job [translations/models.py:43-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L43-L113)
- ModuleLifecycleRecord 
- RetentionSettingsRecord 
- Translation Batch [translations/models.py:116-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/models.py#L116-L145)
- TranslationSettingsRecord 

## Rules

The business rules of this feature are listed in [Business Rules: External data source collection and ingestion](fn-rules--cap-7d06efdd) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68).

## Traceability

| Use case | Code |
|---|---|
| UC-MODU-06 | `read_profile` [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-MODU-05 | `preview_rss` [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) |
| UC-MODU-02 | `acknowledge_no_changes` [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-MODU-04 | `fetch_native_provider` [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-MODU-07 | `receive_connector_batch` [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-MODU-11 | `validate_source` [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-MODU-03 | `expire_translations` [translations/worker.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/worker.py#L677-L677) [worker/main.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L554-L554) |
| UC-MODU-01 | `BriefText` [dashboard/brief-text.tsx:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-text.tsx#L61-L68) |
| UC-MODU-09 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |
| UC-MODU-08 | `saveTranslationSettings` [translations/api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/translations/api.ts#L17-L21) |
| UC-MODU-10 | `useStoryListPresentation.translateStory` [news/story-list.tsx:144-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/story-list.tsx#L144-L152) |
| UC-MODU-12 | — [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) |
