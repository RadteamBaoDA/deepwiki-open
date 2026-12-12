# External data source collection and ingestion

## What It Is For

Each request must come from a valid caller and match the right workspace, source, and current collection fence. [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) Access credentials for one kind of source are accepted only for that kind, which prevents a credential from being used against the wrong source. [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) This stops outdated runs from adding content to the workspace. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) Only accepted batches are normalized into documents. [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) Each batch key must be between 1 and 255 characters long, and revision numbers must be at least 1. [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60) Attempts are capped at five, and each run must record at least one attempt, so that failures are tracked without endless retries. [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) [entities/models.py:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/models.py#L415-L415)

## Who Uses It

- browser.owner_principal
- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AIS-13 | Retrieve an agent profile | command | External client [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-AIS-08 | Preview RSS items of a connector source | command | External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) |
| UC-AIS-05 | GET /api/v1/exports/{output_format} | command | External client [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-AIS-11 | Return country intelligence index scope to external client | command | External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-AIS-12 | Retrieve correlated intelligence signals for a workspace | command | External client [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-AIS-09 | Deliver proxied remote media to an external client | command | External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-AIS-10 | Serve map tile media to an external client | command | External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-AIS-07 | POST /api/v1/auth/google/unlink identity | command | External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AIS-03 | [Admit a collection request for a data source](fn-uc--UC-AIS-03) | command | External client [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) |
| UC-AIS-02 | POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord | command | External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-AIS-06 | Request a provider fetch for a connector source | command | External client [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-AIS-15 | [Sync connector source collection](fn-uc--UC-AIS-15) | command | External client [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-AIS-18 | [Validate external data source connection](fn-uc--UC-AIS-18) | command | External client [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-AIS-14 | Receive ingestion batch from external client | command | External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-AIS-04 | Delete a credential | command | Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-AIS-17 | [use lifecycle settings controller RetentionSettingsRecord](fn-uc--UC-AIS-17) | command | owner [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) |
| UC-AIS-16 | Rotate HTTP header credential | command | Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-AIS-01 | Create HTTP header | command | Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-AIS-19 | View/Search ModuleLifecycleRecord | query | Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) |
| UC-AIS-20 | account deletion intro | query | Any authenticated user [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-AIS-13: Retrieve an agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-13 [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Goal: Give an external client the details of one agent profile in its workspace, identified by profile ID. [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Actors: External client [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Trigger: GET /api/v1/agents/profiles/{profile_id} [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Confidence: inferred [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

> Note: flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L154-L154) [agents/routes.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L155-L155)

#### Main Flow

1. The external client requests one agent profile by its profile ID. [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
2. The profile ID must match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The request content is checked against the required fields and value rules. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)
4. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system confirms that an agent profile with that profile ID exists in the workspace. [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
7. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

- If the profile ID does not match a known agent profile, the request ends with "Agent profile not found". [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
- If the condition is not met, the request is rejected (model role unconfigured). [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- If Config ha entity ids is invalid, the system shows "Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers". [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- Internal checks: BR-GEN-1393, BR-GEN-1560, BR-GEN-1921, BR-GEN-2255, BR-GEN-2256, BR-GEN-2829, BR-GEN-2841, BR-GEN-2907, BR-GEN-2910, BR-GEN-3121, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-828, BR-OTH-119, BR-OTH-74 [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207) [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)

#### Business Rules

- BR-AIS-37: Rejected (condition: mapping is None or not mapping.model) (code model_role_unconfigured) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- BR-AIS-51: Rejected with "Agent profile not found" when the profile identifier is not among the known profile titles [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-196: Config fhir patient id must match the required format [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-242: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-243: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Open Questions

- flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-08: Preview RSS items of a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-08 [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Goal: The system calls POST /rss. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Actors: External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Trigger: GET /api/v1/connectors/sources/{source_id}/rss [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Confidence: inferred [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

> Note: +4 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
> Note: flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Main Flow

1. The external client starts a preview of the RSS feed for a given connector source. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
2. The system checks that the source ID has the required format, the connector revision is at least 1, the source generation is at least 1, and the input limits are respected: the cursor after value is at most 4096 characters, the cursor is at most 60, 512, 1024, 2048 or 4096 characters depending on its field, and a records list holds at most 500 items. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request does not break this rule: A session digest is required; native_collection_required; Connector collection fence is stale; unsupported MCP collection interval; timezone must be a valid IANA timezone; Browser collector is not configured. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
4. The system reads the sign-in session, the module lifecycle record and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
5. The system sends the preview request to the external RSS source. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Alternative and Exception Flows

- The request is refused with the message A valid workspace ID is required when the workspace ID is not a valid UUID. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request is refused when the actor ID is not a positive number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request is refused when the membership revision is not a positive number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request is refused when the source ID and the source generation are not supplied together. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request is refused when the source ID is not a valid identifier or the source generation is not a positive number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request is refused with the message Source collector authentication required when the authorization is not a bearer token or the token is empty. [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- The request is refused with the message Source collector authentication required when no collector scope can be resolved for the token. [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- The request is refused when the actor session does not belong to the initial account set. [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- The request is refused with the message Source not found when no source matches the given source ID. [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1240-1241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1240-L1241)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
- If the condition is not met, the system shows "Source is not active". [connectors/registry.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L56-L57)
- The request is refused when a REST connector source has no items path configured. [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- The request is refused with the message Only credential-free HTTP(S) URLs are allowed when the address uses another scheme, has no host, or includes a username or password. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- Internal checks: BR-GEN-1038, BR-GEN-1074, BR-GEN-1077, BR-GEN-1078, BR-GEN-1079, BR-GEN-1098, BR-GEN-1190, BR-GEN-1199, BR-GEN-1292, BR-GEN-1393, BR-GEN-1394, BR-GEN-1451, BR-GEN-1654, BR-GEN-1756, BR-GEN-1801, BR-GEN-1907, BR-GEN-1908, BR-GEN-1909, BR-GEN-1910, BR-GEN-1915, BR-GEN-1921, BR-GEN-2005, BR-GEN-2254, BR-GEN-2255, BR-GEN-2457, BR-GEN-2510, BR-GEN-2598, BR-GEN-2599, BR-GEN-2620, BR-GEN-2693, BR-GEN-2829, BR-GEN-2841, BR-GEN-2887, BR-GEN-2928, BR-GEN-3006, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3137, BR-GEN-3138, BR-GEN-3149, BR-GEN-3225, BR-GEN-3230, BR-GEN-813, BR-GEN-878, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-GEN-961, BR-GEN-962, BR-OTH-119, BR-OTH-74 [connectors/provider_options_media.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L209-L210) [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)

#### Postconditions

- The system sends the preview request to the external RSS source. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Business Rules

- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-33: The condition of this rule could not be worded in business terms. (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-AIS-41: Rejected with "Connector collection fence is stale" when the connector collection fence does not match the source generation and connector revision [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1038: Rejected with "Choose exactly one podcast feed URL or iTunes podcast ID" when the feed URL and the iTunes podcast ID are either both present or both absent (only when `provider == "podcast_rss"`) [connectors/provider_options_media.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L209-L210)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the section catalog has no entry for the provider [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1077: Rejected with "OMDb search does not return country, genre, language or rating details" when the OMDb mode is search and any of media country, media countries, media genres, media languages or minimum rating is set [connectors/provider_options_media.py:481-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L481-L491)
- BR-GEN-1078: Rejected with "Global channels require web schedule without a country" when the TVMaze global channels option is enabled and either the mode is not schedule web or a media country is set [connectors/provider_options.py:780-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L780-L783)
- BR-GEN-1079: Rejected with "YouTube video category and region apply only to most popular mode" when a YouTube video category ID or a media country is set [connectors/provider_options_media.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L293-L294)
- BR-GEN-1098: Rejected with "Podcast Index term search cannot use recent feed options" when a Podcast Index search term is provided and it differs from its cleaned form, or any recent feed option is set (only when `query is not None`) [connectors/provider_options_media.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L311-L312)
- BR-GEN-118: Rss cursor must be at most 4096 characters long [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072)
- BR-GEN-119: Connector preview cursor after must be at most 4096 characters long [service/schemas.py:1036-1036](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1036-L1036)
- BR-GEN-1190: Rejected with "{currency} is not offered by this provider" when the currency is set and is not among the currencies listed for the provider (only when `listed is not None`) [connectors/provider_options.py:873-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L873-L875)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-124: Connector preview cursor before must be at most 4096 characters long [service/schemas.py:1035-1035](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1035-L1035)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1654: Rejected with "At most {MAX_COINS} coins per source" when the configured coin list for the source exceeds the per-source coin maximum [connectors/provider_options.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L864-L865)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1801: Rejected with "Steam app IDs must be distinct" when the configured Steam app IDs contain duplicate values [connectors/provider_options_media.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L341-L342)
- BR-GEN-189: Podcast feed URLs must use HTTPS [connectors/provider_options_media.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L212-L213)
- BR-GEN-1907: Rejected with "Show ids apply only to followed shows mode" when the TVMaze mode is not followed_shows and TVMaze show ids are configured [connectors/provider_options.py:786-787](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L786-L787)
- BR-GEN-1908: Rejected with "Steam app IDs require news mode" when the Steam mode is featured and Steam app IDs are provided [connectors/provider_options_media.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L346-L347)
- BR-GEN-1909: Rejected with "Followed shows require at least one TVMaze show id" when the TVMaze mode is followed_shows and no TVMaze show ids are provided [connectors/provider_options.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L784-L785)
- BR-GEN-1910: Rejected with "Steam news mode requires app IDs" when the Steam mode is news and no Steam app IDs are provided [connectors/provider_options_media.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L344-L345)
- BR-GEN-1915: Rejected with "Trakt search requires a query" when the Trakt mode is a search mode and the query is missing or blank (only when `provider == "trakt_media"`) [connectors/provider_options_media.py:427-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L427-L428)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-1999: Rejected with "URL resolves to a non-public address" when the URL host has no resolved addresses, or any resolved address is not public [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2005: Rejected with "At least one GitHub resource must be enabled" when none of the GitHub resource types (issues, pulls, commits, releases) is enabled [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-2045: Rejected with "Collection admission is no longer current" when the collection request cannot be locked as current for the source, source generation, connector revision and scope [connectors/routes.py:506-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L506-L514)
- BR-GEN-223: Github history days must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-225: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-229: Google Books query or subject is invalid [connectors/provider_options_media.py:394-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L394-L401)
- BR-GEN-2396: Rejected with "Browser collector is not configured" when the browser collector shared token is empty [connectors/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1275-L1276) [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-2505: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the URL scheme is not HTTP or HTTPS, or the URL has no hostname, or the URL has a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-2510: Rejected with "REST connector URLs must use the default HTTP(S) port" when the parsed URL's port is present and differs from the expected default port for its scheme (only when `source.type == "api"`) [connectors/registry.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L293-L294)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2598: Rejected with "ITviec allows at most {MAX_ITVIEC_SEARCHES} keyword x city searches per source" when the provider is ITviec jobs and the number of selected keywords multiplied by the number of cities, counting at least one city, exceeds the ITviec search limit [connectors/provider_options.py:856-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L856-L863)
- BR-GEN-2599: Rejected with "NVD returns at most 20 CVEs per sync" when the provider is NVD and the requested maximum items, treating none as zero, exceeds the NVD upstream cap [connectors/provider_options.py:802-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L802-L803)
- BR-GEN-2620: Rejected with "Google Books requires a query or subject" when neither a query nor a subject is provided [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- BR-GEN-2693: Rejected with "Source connector URL is not configured" when the source's required connector URL is not configured [connectors/registry.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L286-L287)
- BR-GEN-2828: Rejected with "Source collector authentication required" when the authorization scheme is not bearer, or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2887: Rejected with "GitHub repository must be a single repository name" when the repository name is '.' or '..', or it ends with '.git' ignoring case [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-289: Selections must be unique [connectors/provider_options.py:853-855](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L853-L855)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2928: Rejected with "Provider scope requires a registered source provider" (condition: set(source.configuration or {}) & (...) is non-empty) [connectors/registry.py:232-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L232-L283)
- BR-GEN-2988: Rejected with "Source not found" when the source does not exist [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3006: Rejected with "Source is not an MCP collection source" when the source type is not the MCP collection provider type [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3008: Rejected with "REST connector requires items_path" when the source type is api and the items path is not configured [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3149: Rejected with "Unknown section for this provider" when the requested sections include a slug that the provider's section catalog does not contain [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3230: Rejected with "MAL ranking target is invalid" when in ranking mode, a season year or season is set, or a ranking type is set that is not among the allowed ranking types (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- BR-GEN-3328: Rejected with "Source is not active" when the source is not active [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-425: OMDb IMDb ID is invalid [connectors/provider_options_media.py:442-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L442-L443) [service/schemas.py:476-478](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L476-L478)
- BR-GEN-433: MangaDex original language is unsupported [connectors/provider_options_media.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L185-L186)
- BR-GEN-46: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-47: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-474: Url protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-GEN-539: Unsupported MCP collection interval [connectors/mcp.py:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L116-L116)
- BR-GEN-540: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109)
- BR-GEN-543: ITunes movie search terms are required [connectors/provider_options_media.py:216-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L216-L217)
- BR-GEN-56: Selections must be unique [connectors/provider_options.py:839-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L839-L841)
- BR-GEN-566: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-567: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-580: Connector preview source generation must be at least 1 [service/schemas.py:1037-1037](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1037-L1037)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-676: Trakt calendar days must be between 1 and 31 [service/schemas.py:471-471](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L471-L471) [connectors/builtins.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L396-L396)
- BR-GEN-688: Url must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-GEN-81: Connector preview connector revision must be at least 1 [service/schemas.py:1038-1038](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1038-L1038)
- BR-GEN-813: Rejected with "A quote currency cannot equal the base" when the base currency, which defaults to EUR for the ecb provider and USD otherwise, appears among the quote currencies (only when `listed is not None`) [connectors/provider_options.py:876-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L876-L877)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-878: Rejected with "Use the selectors instead of source operators in the query" when the cleaned query text contains a source operator such as site, domain, sourcelang or sourcecountry [connectors/provider_options_media.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L145-L146)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-961: Rejected with "IGDB requires a game type, release region, or platform" when none of the IGDB game types, release region or platforms is set [connectors/provider_options_media.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L355-L356)
- BR-GEN-962: Rejected with "YouTube most popular mode does not take channel or playlist targets" when any YouTube channel or playlist target is set (only when `cfg.get("youtube_api_mode") == "most_popular"`) [connectors/provider_options_media.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L288-L289)
- BR-GOA-07: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-REP-31: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Open Questions

- +4 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-05: GET /api/v1/exports/{output_format}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-05 [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Goal: The system checks that the request does not break this rule: A positive membership revision is required. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Actors: External client [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Trigger: GET /api/v1/exports/{output_format} [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
- Confidence: inferred [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)

#### Preconditions

- Requires account, default workspace read. [export/routes.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L356-L356) [export/routes.py:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L357-L357)

#### Main Flow

1. The external client requests an export download in the requested output format. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
2. The system checks that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a positive actor ID is present. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that a valid workspace and membership role are present. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that a positive membership revision is present. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Export actor does not match the workspace owner". [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)
- If the condition is not met, the system shows "Owner export exceeded its declared page bound". [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- If the condition is not met, the system shows "Export exceeds the 32 MiB download bound". [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- If the condition is not met, the system shows "Export contains too many records for one bounded download". [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- If the condition is not met, the system shows "Rendered export exceeds the 32 MiB download bound". [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)
- If the condition is not met, the system shows "Owner data changed during export; retry the download". [export/routes.py:261-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L261-L264)
- If the condition is not met, the system shows "Conversation export privacy changed; retry the download". (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:229-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L229-L237)

#### Business Rules

- BR-AIS-27: Rejected with "Export exceeds the 32 MiB download bound" when the accumulated export byte count is greater than the 32 MiB export bound [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- BR-AIS-34: Rejected with "Rendered export exceeds the 32 MiB download bound" when the rendered export content exceeds the 32 MiB download bound [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)
- BR-AIS-36: Rejected with "Export contains too many records for one bounded download" when the collected records exceed 100,000 or the collected fences exceed 100,000 [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- BR-AIS-48: Rejected with "Owner data changed during export; retry the download" when the export fences are invalid because owner data changed during the export [export/routes.py:261-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L261-L264)
- BR-AIS-49: Rejected with "Owner export exceeded its declared page bound" when the page's payload bytes exceed its maximum payload bytes [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- BR-AIS-50: Rejected with "Conversation export privacy changed; retry the download" when conversation history is stored, or the export privacy persisted state or its update timestamp differs from the values recorded with the dataset (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:229-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L229-L237)
- BR-AIS-60: Rejected with "Export actor does not match the workspace owner" when the actor is not the workspace owner, or does not match the owner recorded for the workspace [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)



### UC-AIS-11: Return country intelligence index scope to external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-11 [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Goal: Give an external client the country intelligence index scope for the countries it requests, only when the request and its workspace context are valid. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Actors: External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Trigger: GET /api/v1/intelligence/cii [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Confidence: inferred [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

#### Preconditions

- Requires workspace observer read. [news/routes.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L229-L229)

#### Main Flow

1. The external client sends a request for the country intelligence index. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
2. The system checks that the requested countries contain at most 31 items. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
3. The system checks the structure of the request. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
4. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
6. The system checks that a valid workspace and positive revisions are provided. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The request is refused with the message "A valid workspace and positive revisions are required" when the workspace identity or a revision value is invalid. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The request is refused with the message "A positive actor ID is required" when the actor identity is invalid. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request is refused with the message "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54)

#### Business Rules

- BR-AIS-09: Countries may contain at most 31 items [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
- BR-AIS-21: Cii unavailable requested countries may contain at most 31 items [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)



### UC-AIS-12: Retrieve correlated intelligence signals for a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-12 [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Goal: An external client receives correlated intelligence signals for a bounded time range, sources, and regions, only when the request and the caller's access are valid. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Actors: External client [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Trigger: GET /api/v1/intelligence/correlations [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Confidence: inferred [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)

#### Preconditions

- Requires workspace observer read. [news/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L195-L195)

#### Main Flow

1. The external client sends a request to retrieve correlated intelligence signals. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
2. The system checks that the request identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the correlation time bounds include an explicit timezone offset. [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
4. The system checks that the correlation scope, including the start and end times, source selection, and region selection, is valid. [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
5. The system checks the request before building correlations. [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184)
6. The system checks that the correlation query is valid. [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
7. The system performs a final check on the request before returning the correlations. [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "correlation time bounds must be timezone-aware". [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
- If the condition is not met, the system shows "correlation scope is invalid". [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54)
- If the condition is not met, the system shows "Correlation query is invalid". [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
- Internal checks: BR-GEN-1087, BR-GEN-1564, BR-GEN-2256, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3135, BR-GEN-828, BR-GEN-924 [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-AIS-19: Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373)
- BR-AIS-20: Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184)
- BR-AIS-22: Signal count has a value limit [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220)
- BR-AIS-31: Rejected with "correlation scope is invalid" when the time window is empty or reversed, spans more than 30 days, repeats a source ID or region, or contains a region that is blank, has surrounding whitespace, or exceeds 80 characters [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
- BR-AIS-65: Rejected with "Correlation query is invalid" (condition: validation error raised constructing correlation query) [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
- BR-AIS-68: Rejected with "correlation time bounds must be timezone-aware" when a correlation time bound has no timezone or no UTC offset [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" when the scope role is neither owner nor admin_viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)



### UC-AIS-09: Deliver proxied remote media to an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-09 [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Goal: Give an external client access to remote media only when its request token, identity, and privacy settings allow it. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Actors: External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Trigger: GET /api/v1/media/proxy [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Confidence: inferred [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L73-L73)

#### Main Flow

1. The external client sends a request to fetch proxied media. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
2. The system checks the entered data (Id must match the required format; Token must be at most 256 characters long; Src must match the required format; Protocol must pass its custom check; Hostname must pass its custom check; Token must be at most 2048 characters long; Telegram token is invalid). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system checks that the bound subject in the token matches the requesting subject and rejects a mismatch as bad_token. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
4. The system checks that the request does not break this rule: expired. [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
5. The system checks that the user ID is a positive actor ID and rejects the request with "A positive actor ID is required" otherwise. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
6. The system calculates the minimum rating condition for the requested media. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the bound claim is not a text value or does not match the subject, the request fails with a media error. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- If the condition is not met, the system shows "expired". [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- If the user ID is not a positive whole number, the outcome is "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive whole number, the outcome is "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- When the invitation accept token fails validation, the outcome is "Telegram token is invalid". [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)
- Internal checks: BR-GEN-1257, BR-GEN-1639, BR-GEN-1913, BR-GEN-2353, BR-OTH-114, BR-OTH-157, BR-OTH-178 [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Business Rules

- BR-AIS-25: Rejected with "expired" when the current time, taken from the system clock when none is supplied, is later than the expiry time [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- BR-AIS-28: Rejected with "Remote widget media is disabled" when the widget remote media privacy flag is off [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-AIS-46: Rejected when the bound value is not a string, or it fails a secure byte-wise equality check against the subject (code bad_token) [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- BR-GEN-1257: Rejected when the declared content length consists only of digits and exceeds the size limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the accumulated media response body is greater than the allowed size limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2353: The condition of this rule could not be worded in business terms. (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3650: Media proxy and tile retrieval, crawling agent reads for an instance, creating messages, lookups and listing models are covered by this calculation. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-474: Url protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-GEN-599: Image src must match the required format [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)
- BR-GEN-688: Url must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OTH-114: Rejected when the URL is longer than 2048 characters, does not use the https scheme, has no host, has an IP address as its host, has a colon in its host, has no dot in its host, is localhost, ends with .localhost, .local or .internal, carries a username or password, uses a port other than 443, has a fragment, or contains control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- BR-OTH-157: Rejected when the secret is empty (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- BR-OTH-178: Rejected when the URL scheme is not https, it has no host, its host is neither an allowed proxy host nor a matching search thumbnail host, it includes a username or password, its port is present and not 443, it has a fragment, or it contains control characters (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-28: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)



### UC-AIS-10: Serve map tile media to an external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-10 [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Goal: Return a valid map tile to an external client only when its coordinates, identity, workspace membership, and privacy settings allow it. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Actors: External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Trigger: GET /api/v1/media/tile/{z}/{x}/{y} [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Confidence: inferred [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L91-L91)

#### Main Flow

1. The external client sends a request for a map tile identified by zoom level z, column x, and row y. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
2. The system checks that the identifier has the required format, and that the protocol and hostname each pass their custom checks. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
3. The system checks that the zoom level z and the tile position x and y are valid tile coordinates. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
4. The system checks that the user ID is a positive actor ID, as the rule requires. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that a valid workspace and membership role are present. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system recalculates where.rating gte. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the zoom level is outside 0 to 19, or the column or row is outside 0 up to 2 to the power of z, the request fails with a media error. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- Internal checks: BR-GEN-1257, BR-GEN-1639, BR-GEN-1913, BR-GEN-2353 [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Business Rules

- BR-AIS-28: Rejected with "Remote widget media is disabled" when the widget remote media privacy flag is off [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-AIS-38: Rejected when the tile zoom level is outside 0 to 19, or the tile column or row is outside 0 up to 2 to the power of the zoom level (code bad_tile) [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- BR-GEN-1257: Rejected when the declared content length consists only of digits and exceeds the size limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the accumulated media response body is greater than the allowed size limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2353: The condition of this rule could not be worded in business terms. (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3650: Media proxy and tile retrieval, crawling agent reads for an instance, creating messages, lookups and listing models are covered by this calculation. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-474: Url protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-GEN-688: Url must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)



### UC-AIS-07: POST /api/v1/auth/google/unlink identity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-07 [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Goal: The system deletes identity. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Actors: External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Trigger: POST /api/v1/auth/google/unlink [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
- Confidence: inferred [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

#### Preconditions

- Requires account write. [auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136)

#### Main Flow

1. External client calls POST /api/v1/auth/google/unlink. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
2. The system checks that the request identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system reads the sign-in session and the user account. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that the submitted CSRF token is valid for the sign-in session. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
5. The system checks that the request does not break this rule: Google account is not linked. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
6. The system checks that the request does not break this rule: Cannot remove the last sign-in method. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
7. The system deletes identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "CSRF token is invalid". [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- The request fails because "CSRF protection is not configured" on the system. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the condition is not met, the system shows "Reauthentication required". [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- If the condition is not met, the system shows "Google account is not linked". [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- If the condition is not met, the system shows "Cannot remove the last sign-in method". [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
- Internal checks: BR-GEN-1408, BR-GEN-1756, BR-GEN-2047, BR-GEN-2255, BR-GEN-2457, BR-GEN-3136, BR-GEN-3137, BR-GEN-905, BR-GEN-998 [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

#### Postconditions

- The system deletes identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Business Rules

- BR-AIS-32: Rejected with "Google account is not linked" when no Google account is linked to the owner [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- BR-AIS-47: Rejected with "Cannot remove the last sign-in method" when the owner has no password set [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1086: Rejected with "CSRF token is invalid" when the CSRF cookie is invalid for the request, or the CSRF token does not match the stored session hash [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-1408: Rejected when the expiry time is at or before the current time or after the current time plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2047: Rejected when the CSRF cookie or the submitted CSRF token is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when the signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-929: Rejected with "Reauthentication required" when the reauthentication timestamp is missing, lies in the future, or is more than five minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-GEN-998: Rejected with "Authentication required" [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)



### UC-AIS-02: POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-02 [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Goal: The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Actors: External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Trigger: POST /api/v1/connectors/sources/{source_id}/no-changes [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Confidence: inferred [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Main Flow

1. External client calls POST /api/v1/connectors/sources/{source_id}/no-changes. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
2. The request inputs are checked so the source identifier has the required format, and the source generation is at least 1 and within the value limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that a valid workspace identifier is present. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that a session digest is supplied with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system reads the sign-in session, the module lifecycle record, and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
6. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
7. The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the request is rejected (http exception). [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- If Providers id is invalid, the system shows "Duplicate provider id". [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- Internal checks: BR-GEN-1199, BR-GEN-1292, BR-GEN-1393, BR-GEN-1394, BR-GEN-1451, BR-GEN-1756, BR-GEN-1921, BR-GEN-2254, BR-GEN-2255, BR-GEN-2457, BR-GEN-2829, BR-GEN-2841, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3137, BR-GEN-3138, BR-GEN-3225, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-OTH-119, BR-OTH-74 [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)

#### Business Rules

- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-33: The condition of this rule could not be worded in business terms. (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-AIS-52: Rejected with "Connector collection fence is stale" when the collection fence is not confirmed for the source's generation, connector revision, and backend revision under lock [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461) [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-260: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-2828: Rejected with "Source collector authentication required" when the authorization scheme is not bearer, or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2988: Rejected with "Source not found" when the source does not exist [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-484: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-485: Providers must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-486: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-SET-03: Providers may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)



### UC-AIS-06: Request a provider fetch for a connector source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-06 [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Goal: The system reads Sign-in session, ModuleLifecycleRecord, User account. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Actors: External client [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Trigger: POST /api/v1/connectors/sources/{source_id}/provider-fetch [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Confidence: inferred [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

> Note: +4 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
> Note: flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Main Flow

1. An external client submits a provider fetch request for a connector source. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
2. The request checks that the source identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: next_eligible_at must be timezone-aware; A valid workspace ID is required; A valid workspace owner is required; A session digest is required; unsupported MCP collection interval; timezone must be a valid IANA timezone. [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97)
4. The request reads the sign-in session, the module lifecycle record, and the user account. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "next_eligible_at must be timezone-aware". [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- If the condition is not met, the system shows "Source collector authentication required". [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Exact actor session must belong to the initial account set". [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- If the condition is not met, the system shows "Source not found". [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340)
- If the condition is not met, the system shows "Native provider is not configured". [connectors/native_fetch.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L583-L584)
- If the condition is not met, the system shows "Provider is collected by the scheduler only". [connectors/native_fetch.py:585-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L585-L588)
- If the condition is not met, the system shows "REST connector requires items_path". [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/native_fetch.py:625-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L625-L638)
- Internal checks: BR-GEN-1074, BR-GEN-1078, BR-GEN-1098, BR-GEN-1190, BR-GEN-1199, BR-GEN-1292, BR-GEN-1393, BR-GEN-1394, BR-GEN-1451, BR-GEN-1654, BR-GEN-1756, BR-GEN-1907, BR-GEN-1909, BR-GEN-1921, BR-GEN-2005, BR-GEN-2254, BR-GEN-2255, BR-GEN-2457, BR-GEN-2510, BR-GEN-2598, BR-GEN-2599, BR-GEN-2693, BR-GEN-2829, BR-GEN-2841, BR-GEN-2887, BR-GEN-2928, BR-GEN-3006, BR-GEN-3095, BR-GEN-3120, BR-GEN-3134, BR-GEN-3137, BR-GEN-3138, BR-GEN-3149, BR-GEN-3225, BR-GEN-3328, BR-GEN-813, BR-GEN-905, BR-GEN-906, BR-GEN-912, BR-GEN-915, BR-OTH-119, BR-OTH-74 [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272) [connectors/provider_options.py:780-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L780-L783)

#### Business Rules

- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-14: Next_eligible_at must be timezone-aware [service/schemas.py:1012-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1012-L1013) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97)
- BR-AIS-15: Received update count must be between 0 and 500 [connectors/native_fetch.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L86-L86)
- BR-AIS-16: Received update count must be between 0 and 500 [connectors/native_fetch.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L86-L86)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-29: Rejected with "Provider retry deadline must be timezone-aware" when the deadline has no timezone information or its UTC offset is missing [connectors/native_fetch.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L111-L112)
- BR-AIS-39: Rejected with "Connector collection fence is stale" when the connector collection fence does not match the source generation and connector revision in the payload [connectors/native_fetch.py:625-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L625-L638)
- BR-AIS-45: Rejected with "Native provider is not configured" when the source provider is not natively collectable [connectors/native_fetch.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L583-L584)
- BR-AIS-53: Rejected with "invariant violated: receipt must not be None" when the provider fetch outcome has no receipt [connectors/native_fetch.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L784-L785)
- BR-AIS-61: Rejected with "Provider is collected by the scheduler only" (condition: source.provider in GATED_EXECUTOR_PROVIDERS) [connectors/native_fetch.py:585-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L585-L588)
- BR-AIS-63: Rejected with "Original collection reservation changed" when the source fence is missing, the source fence generation differs from the lease's source generation, the source fence workspace differs from the lease's workspace, or the access fence configuration revision differs from the lease's configuration revision [connectors/native_fetch.py:680-687](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L680-L687)
- BR-AIS-66: Rejected with "next_eligible_at must be timezone-aware" when a present next eligible retry time has no timezone information or no UTC offset [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the section catalog has no entry for the provider [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1078: Rejected with "Global channels require web schedule without a country" when the TVMaze global channels option is enabled and either the mode is not schedule web or a media country is set [connectors/provider_options.py:780-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L780-L783)
- BR-GEN-1098: Rejected with "Podcast Index term search cannot use recent feed options" when a Podcast Index search term is provided and it differs from its cleaned form, or any recent feed option is set (only when `query is not None`) [connectors/provider_options_media.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L311-L312)
- BR-GEN-1190: Rejected with "{currency} is not offered by this provider" when the currency is set and is not among the currencies listed for the provider (only when `listed is not None`) [connectors/provider_options.py:873-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L873-L875)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected access fence is supplied that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when the workspace in the request scope cannot be found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, or any session reference is not an account session reference or belongs to an account outside the initial account set, or auth sessions are supplied and none of them belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1654: Rejected with "At most {MAX_COINS} coins per source" when the configured coin list for the source exceeds the per-source coin maximum [connectors/provider_options.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L864-L865)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized email identifier is longer than 320 characters, does not contain exactly one "@", or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1907: Rejected with "Show ids apply only to followed shows mode" when the TVMaze mode is not followed_shows and TVMaze show ids are configured [connectors/provider_options.py:786-787](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L786-L787)
- BR-GEN-1909: Rejected with "Followed shows require at least one TVMaze show id" when the TVMaze mode is followed_shows and no TVMaze show ids are provided [connectors/provider_options.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L784-L785)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2005: Rejected with "At least one GitHub resource must be enabled" when none of the GitHub resource types (issues, pulls, commits, releases) is enabled [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-223: Github history days must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-225: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when there is no owner, or the owner's account is not active, has no password hash, or has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2510: Rejected with "REST connector URLs must use the default HTTP(S) port" when the parsed URL's port is present and differs from the expected default port for its scheme (only when `source.type == "api"`) [connectors/registry.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L293-L294)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2598: Rejected with "ITviec allows at most {MAX_ITVIEC_SEARCHES} keyword x city searches per source" when the provider is ITviec jobs and the number of selected keywords multiplied by the number of cities, counting at least one city, exceeds the ITviec search limit [connectors/provider_options.py:856-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L856-L863)
- BR-GEN-2599: Rejected with "NVD returns at most 20 CVEs per sync" when the provider is NVD and the requested maximum items, treating none as zero, exceeds the NVD upstream cap [connectors/provider_options.py:802-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L802-L803)
- BR-GEN-2671: Rejected when the time remaining before the deadline is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-GEN-2693: Rejected with "Source connector URL is not configured" when the source's required connector URL is not configured [connectors/registry.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L286-L287)
- BR-GEN-2828: Rejected with "Source collector authentication required" when the authorization scheme is not bearer, or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2887: Rejected with "GitHub repository must be a single repository name" when the repository name is '.' or '..', or it ends with '.git' ignoring case [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-289: Selections must be unique [connectors/provider_options.py:853-855](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L853-L855)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2928: Rejected with "Provider scope requires a registered source provider" (condition: set(source.configuration or {}) & (...) is non-empty) [connectors/registry.py:232-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L232-L283)
- BR-GEN-2988: Rejected with "Source not found" when the source does not exist [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3006: Rejected with "Source is not an MCP collection source" when the source type is not the MCP collection provider type [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3008: Rejected with "REST connector requires items_path" when the source type is api and the items path is not configured [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the actor user ID is not a positive integer, or the account ID list is empty, has more than two entries, does not contain the actor user ID, or contains a value that is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" when the multi-workspace enabled flag is not a boolean [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3149: Rejected with "Unknown section for this provider" when the requested sections include a slug that the provider's section catalog does not contain [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is missing [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3328: Rejected with "Source is not active" when the source is not active [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-433: MangaDex original language is unsupported [connectors/provider_options_media.py:185-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L185-L186)
- BR-GEN-46: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-47: Calls may contain between 1 and 10 items [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108)
- BR-GEN-539: Unsupported MCP collection interval [connectors/mcp.py:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L116-L116)
- BR-GEN-540: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109)
- BR-GEN-56: Selections must be unique [connectors/provider_options.py:839-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L839-L841)
- BR-GEN-566: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-567: Choose 1 to {MAX_SECTIONS} distinct sections [connectors/sections.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L273-L274)
- BR-GEN-635: Timezone must be a valid IANA timezone [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-813: Rejected with "A quote currency cannot equal the base" when the base currency, which defaults to EUR for the ecb provider and USD otherwise, appears among the quote currencies (only when `listed is not None`) [connectors/provider_options.py:876-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L876-L877)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: The condition of this rule could not be worded in business terms. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the account lookup for the acting user returns no account [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when no actor is resolved for the request [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when no account is resolved for the actor [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REP-31: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Open Questions

- +4 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-14: Receive ingestion batch from external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-14 [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Goal: Accept a collected batch of records from an external client only when the collector is authenticated, ingestion is enabled, and the batch passes all validation checks. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Actors: External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Trigger: POST /api/v1/ingestion/batches [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Confidence: inferred [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

> Note: flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Main Flow

1. An external client submits a collected batch of records to the ingestion intake. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
2. The system validates the batch against the required rules: the id must match the required format, connector revision and source generation must each be at least 1, records must contain between 1 and 500 items, the batch key must be between 1 and 255 characters, cursor after must be at most 4096 characters, and connector preview records must stay within the point limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks whether the cursor value exceeds 4096 UTF-8 bytes. [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
4. The system checks whether the serialized batch payload exceeds 10 MiB. [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
5. The system checks that the request does not break this rule: provider record metadata is reserved for trusted normalization. [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
6. The system checks that a session digest is provided with the request. [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Cursor exceeds 4096 UTF-8 bytes". [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- If the condition is not met, the system shows "Batch payload exceeds 10 MiB". [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- If the condition is not met, the system shows "provider record metadata is reserved for trusted normalization". [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- If the condition is not met, the system shows "Collector authentication required". [ingestion/routes.py:143-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L143-L151)
- If the condition is not met, the system shows "Ingestion unavailable". [ingestion/routes.py:152-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L152-L155)
- If Connector preview records is invalid, the system shows "alpha_vantage_result_exceeds_point_limit". [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- Internal checks: BR-GEN-1393, BR-GEN-1921, BR-GEN-2255, BR-GEN-2256, BR-GEN-2829, BR-GEN-2841, BR-GEN-2907, BR-GEN-2910, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-828, BR-OTH-119, BR-OTH-74 [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207) [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)

#### Business Rules

- BR-AIS-05: Receive batch batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-AIS-06: Receive batch batch key must be between 1 and 255 characters long [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61)
- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-08: Receive batch connector revision must be at least 1 [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)
- BR-AIS-10: Receive batch cursor after must be at most 4096 characters long [ingestion/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L63-L63)
- BR-AIS-11: Receive batch cursor before must be at most 4096 characters long [ingestion/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L62-L62)
- BR-AIS-17: Receive batch records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-AIS-18: Receive batch records may contain between 1 and 500 items [ingestion/schemas.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L64-L64)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-24: Receive batch source generation must be at least 1 [ingestion/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L59-L59)
- BR-AIS-35: Rejected with "Batch payload exceeds 10 MiB" when the UTF-8 encoded batch payload is larger than 10 MiB [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- BR-AIS-40: Rejected with "Ingestion unavailable" when the ingestion module is not enabled for the scope [ingestion/routes.py:152-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L152-L155)
- BR-AIS-59: Rejected with "Collector authentication required" when the ingestion scope cannot be resolved, or the collector is not allowed to ingest for the source with the "ingestion:write" credential scope [ingestion/routes.py:143-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L143-L151)
- BR-AIS-67: Rejected with "Cursor exceeds 4096 UTF-8 bytes" when a present cursor value exceeds 4096 UTF-8 bytes [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- BR-AIS-69: Rejected with "provider record metadata is reserved for trusted normalization" when for an owner request, any record's metadata includes a reserved provider-record, world-data, owner Telegram proof, or native Telegram key [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Open Questions

- flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-04: Delete a credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-04 [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Goal: An authenticated user removes a stored credential they no longer need. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Actors: Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Trigger: Any authenticated user starts "Delete a credential" on the screen [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Confidence: inferred [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Main Flow

1. An authenticated user starts the delete action. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
2. The system sends a request to remove the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Postconditions

- The system sends a request to remove the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)



### UC-AIS-16: Rotate HTTP header credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-16 [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Goal: Let any authenticated user rotate an HTTP header credential so the stored value is updated in the external automation service. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Actors: Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Trigger: Any authenticated user starts "Rotate HTTP header credential" on Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Confidence: inferred [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Main Flow

1. Any authenticated user starts a rotate HTTP header action from the credential operations screen. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
2. The system sends the new header name and value to the external automation service to update the stored credential. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
3. The system checks that the request does not break this rule: Credential update outcome is unknown. [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
4. The system checks that the request does not break this rule: n8n rejected credential update. [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Alternative and Exception Flows

- If the response is a request timeout (408) or a server error (500 or higher), the system stops with the message "Credential update outcome is unknown". [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
- If the condition is not met, the system shows "n8n rejected credential update". [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Postconditions

- The system sends the new header name and value to the external automation service to update the stored credential. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Business Rules

- BR-AIS-54: Rejected with "n8n rejected credential update" when the response is an error status [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)
- BR-AIS-55: Rejected with "Credential update outcome is unknown" when the response status is 408 or 500 or higher [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)

#### Screens

- Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)



### UC-AIS-01: Create HTTP header

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-01 [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Goal: An authenticated user creates an HTTP header credential for use with connected services. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Actors: Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Trigger: Any authenticated user starts "Create HTTP header" on Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Confidence: inferred [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Main Flow

1. Any authenticated user starts creating an HTTP header from the Drive credential operation. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
2. The system sends the new HTTP header to the credentials service. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Postconditions

- The system sends the new HTTP header to the credentials service. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Screens

- Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)



### UC-AIS-19: View/Search ModuleLifecycleRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-19 [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Goal: not stated [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Actors: Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Trigger: Any authenticated user starts "View/Search ModuleLifecycleRecord" on Agent settings workspace [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Confidence: inferred [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

> Note: flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L128-L128) [agents/routes.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L129-L129)

#### Main Flow

1. Any authenticated user starts "View/Search ModuleLifecycleRecord" on Agent settings workspace. [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- If the condition is not met, the request is rejected (model role unconfigured). [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- Internal checks: BR-GEN-1560, BR-GEN-2255, BR-GEN-2256, BR-GEN-2841, BR-GEN-2907, BR-GEN-2910, BR-GEN-3121, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-828, BR-OTH-119, BR-OTH-74 [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Business Rules

- BR-AIS-37: Rejected (condition: mapping is None or not mapping.model) (code model_role_unconfigured) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the multi-workspace setting is not a boolean [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace enabled flag is not a boolean [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Open Questions

- flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-20: account deletion intro

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-20 [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Goal: not stated [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Actors: Any authenticated user [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Trigger: Any authenticated user starts "account deletion intro" on the screen [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Confidence: inferred [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Main Flow

1. Any authenticated user starts "account deletion intro" on the screen. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
2. The system calls GET /api/v1/exports/json. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Test Scenarios

- [Test Scenarios: External data source collection and ingestion](fn-tests--cap-f165507e) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Lifecycle settings [settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Drive credential operation  | — |

## Data

- AISettingsRecord 
- Sign-in session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- ModuleLifecycleRecord 
- User account [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- RetentionSettingsRecord 
- identity 

## Rules

The business rules of this feature are listed in [Business Rules: External data source collection and ingestion](fn-rules--cap-f165507e) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-4 | Which business capability do the labels of cap-f165507e describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AIS-13 | `read_profile` [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-AIS-08 | `preview_rss` [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) |
| UC-AIS-05 | `download_export` [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-AIS-11 | `read_cii_availability` [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-AIS-12 | `read_correlations` [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-AIS-09 | `proxy_media` [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-AIS-10 | `proxy_tile` [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-AIS-07 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AIS-03 | `admit_collection` [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) |
| UC-AIS-02 | `acknowledge_no_changes` [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-AIS-06 | `fetch_native_provider` [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-AIS-15 | `receive_connector_batch` [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-AIS-18 | `validate_source` [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-AIS-14 | `receive_batch` [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-AIS-04 | `delete` [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-AIS-17 | `useLifecycleSettingsController` [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) [settings/lifecycle-settings.tsx:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L152-L152) [settings/lifecycle-settings.tsx:168-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L168-L168) [settings/lifecycle-settings.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L156-L156) |
| UC-AIS-16 | `rotate_http_header` [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-AIS-01 | `N8nCredentials.create_http_header` [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-AIS-19 | — [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) |
| UC-AIS-20 | — [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |
