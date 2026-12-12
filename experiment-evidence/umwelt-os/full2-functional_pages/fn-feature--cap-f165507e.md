# Connector data collection and ingestion

## What It Is For

Connector data collection and ingestion is the part of Umwelt-OS that brings information from external sources into an owner's retained knowledge. [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) An authorised external client can start a collection sync for a connector-managed source, and the data is ingested only under the current collection fence. [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) Requests that rely on a stale collection fence are refused, which keeps collected data consistent with the current state of each source. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) Fetching provider data for a connected source is also gated by identity, authentication, and access checks. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) Before a connected source is shared as a feed preview, the system confirms its access, identity, and collection readiness. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) Each collection attempt is limited to five tries, which bounds repeated work on a single source. [connectors/collection_schemas.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L46-L46) Once data is collected, owners can run durable agent runs, hold chat conversations, and read news trends over it. Owners can also export their data as JSON, Markdown, or CSV, which keeps the collected information portable. [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) Agent trace records can be retained for up to 3,650 days, so the length of retention has a defined upper limit. [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68) Taken together, the feature gives owners one governed store of external information that they can search, analyse, and export, with access checks and limits applied at each step. [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

## Who Uses It

- External client
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AIS-13 | Retrieve an agent profile | command | External client [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-AIS-08 | Preview RSS feed of a connected source | command | External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) |
| UC-AIS-05 | GET /api/v1/exports/{output_format} | command | External client [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-AIS-11 | Read country instability index scope | command | External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-AIS-12 | Query cross-domain intelligence correlations | command | External client [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-AIS-09 | Proxy allowlisted remote media to external clients | command | External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-AIS-10 | Deliver map tile to external client | command | External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-AIS-07 | POST /api/v1/auth/google/unlink identity | command | External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AIS-03 | [Admit a source collection request](fn-uc--UC-AIS-03) | command | External client [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) |
| UC-AIS-02 | POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord | command | External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-AIS-06 | Fetch provider data for a connected source | command | External client [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-AIS-15 | [Trigger a collection sync for a connector source](fn-uc--UC-AIS-15) | command | External client [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-AIS-18 | [Validate connector source](fn-uc--UC-AIS-18) | command | External client [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-AIS-14 | Receive external ingestion batches | command | External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-AIS-04 | Delete credential | command | Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-AIS-17 | [Save retention settings](fn-uc--UC-AIS-17) | command | owner [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) |
| UC-AIS-16 | Rotate HTTP header credential | command | Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-AIS-01 | Create HTTP header | command | Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-AIS-19 | View/Search ModuleLifecycleRecord | query | Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) |
| UC-AIS-20 | account deletion intro | query | Any authenticated user [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-AIS-13: Retrieve an agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-13 [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Goal: The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Actors: External client [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Trigger: GET /api/v1/agents/profiles/{profile_id} [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- Confidence: inferred [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

> Note: +5 more in the rule catalogue [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
> Note: flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L154-L154) [agents/routes.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L155-L155)

#### Main Flow

1. The external client sends a request to read one agent profile identified by its profile ID. [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
2. The system checks that the profile ID matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the incoming request is well formed. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)
4. The system checks that a valid workspace ID is provided. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that the request includes a session digest. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system checks that the agent profile exists in the workspace, and if it does not, the request fails with "Agent profile not found". [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
7. The system checks that the configured multi-workspace flag has the expected type, and if it does not, the request fails with "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

- If the workspace ID is not a valid UUID, the request fails with "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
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
- If the condition is not met, the system shows "Authentication required". [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- If the condition is not met, the system shows "Explicit configured multi-workspace flag is required". [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)

#### Business Rules

- BR-AIS-37: Rejected when the mapping is missing or it has no model value, with the state None (code model_role_unconfigured) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- BR-AIS-51: Rejected with "Agent profile not found" when the profile ID is not among the known profile titles [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-196: Config fhir patient id must match the required format [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-242: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-243: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Open Questions

- +5 more in the rule catalogue [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
- flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-08: Preview RSS feed of a connected source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-08 [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Goal: Give an external client an RSS preview of a connected data source once its access, identity, and collection readiness have been verified. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Actors: External client [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Trigger: GET /api/v1/connectors/sources/{source_id}/rss [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- Confidence: inferred [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

> Note: +55 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
> Note: flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Main Flow

1. An external client requests a preview of the RSS feed for a connected source. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
2. The system checks that the source ID is well formed, the connector revision is at least 1, the source generation is at least 1, the cursor and record limits are respected (cursor at most 4096 characters, at most 500 records), and the protocol and hostname pass their checks. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request does not break this rule: A session digest is required; native_collection_required; Connector collection fence is stale; unsupported MCP collection interval; timezone must be a valid IANA timezone; Browser collector is not configured. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
4. The system reads the login session, the module lifecycle record, and the share document that govern the request. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
5. The system calls POST /rss. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Alternative and Exception Flows

- The request is refused with "A valid workspace ID is required" when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The request is refused with "A positive actor ID is required" when the acting user ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The request is refused with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- The request is refused with "Source identity and generation must be supplied together" when only one of the source identity or source generation is provided. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The request is refused with "A valid source ID and positive generation are required" when the source ID is not a valid identifier or the generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request is refused with "Source collector authentication required" when the authorization is not a bearer token or the token is missing. [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- The request is refused with "Source collector authentication required" when no valid collector scope can be resolved for the token. [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- The request is refused with "A valid workspace and positive revisions are required" when the workspace ID is invalid or the membership or configuration revision is not a positive whole number. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- The request is refused with "A positive actor ID is required" when the requesting user ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The request is refused with "A detached access fence is required" when the supplied access fence is not a valid detached access fence. [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)

#### Postconditions

- The system calls POST /rss. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Business Rules

- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-33: Rejected when the source's provider is of native type (state native) (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-AIS-41: Rejected with "Connector collection fence is stale" [connectors/routes.py:1242-1251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1242-L1251)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1038: Rejected with "Choose exactly one podcast feed URL or iTunes podcast ID" when the feed URL and the iTunes podcast identifier are either both provided or both absent (only when `provider == "podcast_rss"`) [connectors/provider_options_media.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L209-L210)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the catalog is absent and the state is None [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1077: Rejected with "OMDb search does not return country, genre, language or rating details" [connectors/provider_options_media.py:481-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L481-L491)
- BR-GEN-1078: Rejected with "Global channels require web schedule without a country" [connectors/provider_options.py:780-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L780-L783)
- BR-GEN-1079: Rejected with "YouTube video category and region apply only to most popular mode" when the YouTube video category ID setting has a value or the media country setting has a value [connectors/provider_options_media.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L293-L294)
- BR-GEN-1098: Rejected with "Podcast Index term search cannot use recent feed options" when the cleaned query differs from the submitted query, or any recent configuration key has a value (state: None) (only when `query is not None`) [connectors/provider_options_media.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L311-L312)
- BR-GEN-118: Rss cursor must be at most 4096 characters long [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072)
- BR-GEN-119: Connector preview cursor after must be at most 4096 characters long [service/schemas.py:1036-1036](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1036-L1036)
- BR-GEN-1190: Rejected with "{currency} is not offered by this provider" when the requested currency is set and is not among the listed currencies (only when `listed is not None`) [connectors/provider_options.py:873-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L873-L875)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-124: Connector preview cursor before must be at most 4096 characters long [service/schemas.py:1035-1035](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1035-L1035)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1654: Rejected with "At most {MAX_COINS} coins per source" when the number of coin IDs in the configuration exceeds the maximum allowed number of coins [connectors/provider_options.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L864-L865)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1801: Rejected with "Steam app IDs must be distinct" when the app identifiers contain duplicate entries [connectors/provider_options_media.py:341-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L341-L342)
- BR-GEN-189: Podcast feed URLs must use HTTPS [connectors/provider_options_media.py:212-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L212-L213)
- BR-GEN-1907: Rejected with "Show ids apply only to followed shows mode" when the mode is not 'followed_shows' and TVmaze show IDs are present in the configuration [connectors/provider_options.py:786-787](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L786-L787)
- BR-GEN-1908: Rejected with "Steam app IDs require news mode" when the mode is 'featured' and app IDs are present [connectors/provider_options_media.py:346-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L346-L347)
- BR-GEN-1909: Rejected with "Followed shows require at least one TVMaze show id" when the mode is 'followed_shows' and no TVmaze show IDs are present in the configuration [connectors/provider_options.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L784-L785)
- BR-GEN-1910: Rejected with "Steam news mode requires app IDs" when the mode is 'news' and no app IDs are present [connectors/provider_options_media.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L344-L345)
- BR-GEN-1915: Rejected with "Trakt search requires a query" when the mode ends with '_search' and the Trakt query is empty or contains only whitespace (only when `provider == "trakt_media"`) [connectors/provider_options_media.py:427-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L427-L428)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-1999: Rejected with "URL resolves to a non-public address" when no addresses are supplied, or any address is not a public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63)
- BR-GEN-2005: Rejected with "At least one GitHub resource must be enabled" when none of the issues, pull requests, commits or releases inclusion options is selected [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-2045: Rejected with "Collection admission is no longer current" when the collection request fails to lock in its unit of work [connectors/routes.py:506-514](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L506-L514)
- BR-GEN-223: Github history days must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-225: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-229: Google Books query or subject is invalid [connectors/provider_options_media.py:394-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L394-L401)
- BR-GEN-2396: Rejected with "Browser collector is not configured" when no token is provided [connectors/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1275-L1276) [_worker/collect.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L241-L242)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-2505: Rejected with "Only credential-free HTTP(S) URLs are allowed" when the URL's scheme is not http or https, or it has no hostname, or it includes a username or a password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
- BR-GEN-2510: Rejected with "REST connector URLs must use the default HTTP(S) port" when the URL specifies a port that is neither absent nor the expected port (only when `source.type == "api"`) [connectors/registry.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L293-L294)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2598: Rejected with "ITviec allows at most {MAX_ITVIEC_SEARCHES} keyword x city searches per source" when the provider is ITVIEC Jobs and the number of selected job keywords multiplied by the number of job cities (counting at least one) is greater than the ITVIEC search limit [connectors/provider_options.py:856-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L856-L863)
- BR-GEN-2599: Rejected with "NVD returns at most 20 CVEs per sync" when the provider is NVD and the requested maximum item count is greater than the upstream cap for NVD [connectors/provider_options.py:802-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L802-L803)
- BR-GEN-2620: Rejected with "Google Books requires a query or subject" when both the query and the subject are None, in the None state [connectors/provider_options_media.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L392-L393)
- BR-GEN-2693: Rejected with "Source connector URL is not configured" when the required URL is missing [connectors/registry.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L286-L287)
- BR-GEN-2828: Rejected with "Source collector authentication required" [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the access scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2887: Rejected with "GitHub repository must be a single repository name" when the GitHub repository value is '.' or '..', or it ends with '.git' when case is ignored [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-289: Selections must be unique [connectors/provider_options.py:853-855](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L853-L855)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2928: Rejected with "Provider scope requires a registered source provider" [connectors/registry.py:232-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L232-L283)
- BR-GEN-2988: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3006: Rejected with "Source is not an MCP collection source" when the source type is not the provider type required by this endpoint [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3008: Rejected with "REST connector requires items_path" [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3149: Rejected with "Unknown section for this provider" [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3230: Rejected with "MAL ranking target is invalid" when the year is not None, the season is not None, or the ranking is not among the allowed rankings (None) (only when `mode in (None, "ranking")`) [connectors/provider_options_media.py:371-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L371-L376)
- BR-GEN-3328: Rejected with "Source is not active" [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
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
- BR-GEN-813: Rejected with "A quote currency cannot equal the base" when the effective FX base currency, which is the configured value or otherwise a provider default, appears in the quotes (only when `listed is not None`) [connectors/provider_options.py:876-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L876-L877)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-878: Rejected with "Use the selectors instead of source operators in the query" when the operator search finds a match in the cleaned input [connectors/provider_options_media.py:145-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L145-L146)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when the actor account cannot be found [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GEN-961: Rejected with "IGDB requires a game type, release region, or platform" when none of the IGDB game types, region or platforms settings is set [connectors/provider_options_media.py:355-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L355-L356)
- BR-GEN-962: Rejected with "YouTube most popular mode does not take channel or playlist targets" when any of the configured target settings is set (only when `cfg.get("youtube_api_mode") == "most_popular"`) [connectors/provider_options_media.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L288-L289)
- BR-GOA-07: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-REP-31: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Open Questions

- +55 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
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

1. External client calls GET /api/v1/exports/{output_format}. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
2. The system checks that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that a positive actor ID is provided, since a positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that a valid workspace and membership role are provided, since a valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that a positive membership revision is provided, since a positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Export actor does not match the workspace owner". [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)
- If the condition is not met, the system shows "Owner export exceeded its declared page bound". [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- The export fails with "Export exceeds the 32 MiB download bound" when the accumulated export data exceeds 32 MiB. [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- The export fails with "Export contains too many records for one bounded download" when it exceeds 100,000 records or 100,000 fences. [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- If the condition is not met, the system shows "Rendered export exceeds the 32 MiB download bound". [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)
- If the condition is not met, the system shows "Owner data changed during export; retry the download". [export/routes.py:261-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L261-L264)
- If the condition is not met, the system shows "Conversation export privacy changed; retry the download". (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:229-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L229-L237)

#### Business Rules

- BR-AIS-27: Rejected with "Export exceeds the 32 MiB download bound" when the first byte budget entry exceeds the maximum export bytes limit [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193)
- BR-AIS-34: Rejected with "Rendered export exceeds the 32 MiB download bound" when the exported content is larger than the maximum allowed export size in bytes [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)
- BR-AIS-36: Rejected with "Export contains too many records for one bounded download" when the number of records exceeds 100,000 or the number of fences exceeds 100,000 [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199)
- BR-AIS-48: Rejected with "Owner data changed during export; retry the download" [export/routes.py:261-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L261-L264)
- BR-AIS-49: Rejected with "Owner export exceeded its declared page bound" when the page's payload size in bytes exceeds its maximum payload size in bytes (state: owner; role: owner) [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186)
- BR-AIS-50: Rejected with "Conversation export privacy changed; retry the download" when conversation history storage is enabled, or the privacy persisted flag differs from the dataset metadata persisted flag, or the privacy updated time differs from the dataset metadata updated time, with the state history (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:229-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L229-L237)
- BR-AIS-60: Rejected with "Export actor does not match the workspace owner" when the access role is not owner, or the user does not match the workspace owner, in state owner [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)



### UC-AIS-11: Read country instability index scope

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-11 [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Goal: The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Actors: External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Trigger: GET /api/v1/intelligence/cii [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
- Confidence: inferred [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

#### Preconditions

- Requires workspace observer read. [news/routes.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L229-L229)

#### Main Flow

1. The external client asks for the country instability index scope for a workspace. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
2. The system checks that the requested countries contain at most 31 items. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
3. The system checks that the request is well formed. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
4. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
6. The system checks that the workspace is valid and that the membership and configuration revisions are positive. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Workspace owner required". [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54)

#### Business Rules

- BR-AIS-09: Countries may contain at most 31 items [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
- BR-AIS-21: Cii unavailable requested countries may contain at most 31 items [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)



### UC-AIS-12: Query cross-domain intelligence correlations

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-12 [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Goal: An external client retrieves evidence-backed intelligence correlations for a bounded time window, source selection and region selection, only when every request and workspace check passes. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Actors: External client [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Trigger: GET /api/v1/intelligence/correlations [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
- Confidence: inferred [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)

> Note: +4 more in the rule catalogue [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)

#### Preconditions

- Requires workspace observer read. [news/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L195-L195)

#### Main Flow

1. The external client submits a read request for intelligence correlations. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
2. The system checks that the supplied identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the correlation time bounds are timezone-aware. [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
4. The system checks that the correlation scope is valid, covering the start time, end time, source selections and region selections. [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
5. The system processes the correlation request. [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184)
6. The system checks that the correlation query is valid. [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
7. The system validates the request. [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220)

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
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Business Rules

- BR-AIS-19: Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373)
- BR-AIS-20: Regions may contain between 1 and 32 items [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184)
- BR-AIS-22: Signal count has a value limit [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220)
- BR-AIS-31: Rejected with "correlation scope is invalid" when the start time is at or after the end time, the time span exceeds 30 days, source identifiers are duplicated, regions are duplicated, or a region is invalid [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
- BR-AIS-65: Rejected with "Correlation query is invalid" when the correlation query parameters fail validation [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
- BR-AIS-68: Rejected with "correlation time bounds must be timezone-aware" when the supplied datetime lacks timezone information or a UTC offset [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2843: Rejected with "Workspace owner required" [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) [connectors/routes.py:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L107-L108)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)

#### Open Questions

- +4 more in the rule catalogue [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)



### UC-AIS-09: Proxy allowlisted remote media to external clients

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-09 [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Goal: Deliver allowlisted remote media to an external client only when the signed request is valid, unexpired, and within size limits. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Actors: External client [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Trigger: GET /api/v1/media/proxy [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
- Confidence: inferred [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L73-L73)

#### Main Flow

1. An external client sends a request to the media proxy. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
2. The system checks the entered data (Id must match the required format; Token must be at most 256 characters long; Src must match the required format; Protocol must pass its custom check; Hostname must pass its custom check; Token must be at most 2048 characters long; Telegram token is invalid). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system verifies that the token's bound subject matches the requester and rejects the token as bad_token if it does not. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
4. The system checks that the request does not break this rule: expired. [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
5. The system requires a positive actor ID for the requester. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
6. The system calculates the minimum rating condition for the requested query. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If no signing secret is configured, the request fails with a media error and no unsigned tokens are issued. [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- If the bound subject is not a string or does not match the requester's subject, the request fails with a media error. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- If the condition is not met, the system shows "expired". [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- If the URL is longer than 2048 characters, is not https, has an empty, IP literal, localhost, local, internal or single-label host, or contains userinfo, a port, a fragment or control characters, the request fails with a media error. [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- If the URL scheme is not https, its host is not on the allowed list or a search thumbnail CDN, or it contains userinfo, a port, a fragment or control characters, the request fails with a media error. [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- If the mode is not catalog or upcoming, the request fails with a value error. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the upstream response is not successful or its content type is not allowed, the request fails with a media error. [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- If the declared content length exceeds the size limit, the request fails with a media error. [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- If the condition is not met, the request is rejected (media error). [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- If the invitation accept token is invalid, the system rejects it with the message "Telegram token is invalid". [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)

#### Business Rules

- BR-AIS-25: Rejected with "expired" when the current time is after the expiry time of the link, which is in the expired state [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176)
- BR-AIS-28: Rejected with "Remote widget media is disabled" when remote media in widgets is not allowed under the privacy settings, in the disabled state [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-AIS-46: Rejected when the bound value is not a string or the subject does not match the bound claim (code bad_token) [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
- BR-GEN-1257: Rejected when the declared value consists only of digits and exceeds the limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the body is greater than the limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2353: Rejected when the upstream response is unsuccessful or the response type is not acceptable (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-474: Url protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-GEN-599: Image src must match the required format [components/rich-answer.tsx:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/components/rich-answer.tsx#L116-L116)
- BR-GEN-688: Url must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OTH-114: Rejected when the url is longer than 2048 characters, or is not https, or has an empty host, an IP literal host, a localhost, .local, .internal or single-label host, or contains userinfo, a port, a fragment or control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120)
- BR-OTH-157: Rejected when no secret is provided (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60)
- BR-OTH-178: The condition of this rule could not be worded in business terms. (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-28: Telegram token is invalid [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)



### UC-AIS-10: Deliver map tile to external client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-10 [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Goal: External clients receive a validated map tile image from the upstream tile provider only when the request passes identity, membership and size checks. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Actors: External client [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Trigger: GET /api/v1/media/tile/{z}/{x}/{y} [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
- Confidence: inferred [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L91-L91)

#### Main Flow

1. An external client requests a map tile by its zoom level, column and row. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
2. The system checks that the request identifiers match the required format and that the protocol and hostname pass their custom checks. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
3. The system checks that the zoom level z, column x and row y are valid tile coordinates. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
4. The system checks that the requesting user ID is a positive actor ID. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that a valid workspace and membership role are present for the request. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The system applies the minimum rating filter to the request. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

- If the zoom level is outside 0 to 19, or the column or row is outside the valid range for that zoom level, the request fails with a media error. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Remote widget media is disabled". [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- If the requested mode is neither catalog nor upcoming, the request fails with a value error. [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- If the upstream response is not successful or its content type is not acceptable, the request fails with a media error. [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- If the declared content length of the upstream response exceeds the allowed limit, the request fails with a media error for a too-large response. [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- If the decoded response body exceeds the allowed limit, the request fails with a media error for a too-large response. [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)

#### Business Rules

- BR-AIS-28: Rejected with "Remote widget media is disabled" when remote media in widgets is not allowed under the privacy settings, in the disabled state [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)
- BR-AIS-38: The condition of this rule could not be worded in business terms. (code bad_tile) [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
- BR-GEN-1257: Rejected when the declared value consists only of digits and exceeds the limit (code too_large) [chat/media.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L102-L103)
- BR-GEN-1639: Rejected when the body is greater than the limit (code too_large) [chat/media.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L106-L107)
- BR-GEN-1913: Rejected when the mode is neither 'catalog' nor 'upcoming' (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2353: Rejected when the upstream response is unsuccessful or the response type is not acceptable (code upstream_rejected) [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100)
- BR-GEN-247: Url hostname must pass its custom check [gadgets/feed-model.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L60-L60)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3650: The media proxy, media tile, instance crawl, message creation, lookup and model listing have no calculation details supplied. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-474: Url protocol must pass its custom check [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
- BR-GEN-688: Url must pass its custom check [bridge/sandbox-functions.ts:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/generative-ui/bridge/sandbox-functions.ts#L80-L80)
- BR-GEN-689: Web citation url must be at most 2048 characters long [chat/schemas.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L97-L97) [connectors/live_map.py:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/live_map.py#L87-L87)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)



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
2. The system checks that the request identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system reads Login session, Share document. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that the submitted CSRF token is valid for the login session. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
5. The system checks that the request does not break this rule: Google account is not linked. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
6. The system checks that the request does not break this rule: Cannot remove the last sign-in method. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
7. The system deletes identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Authentication required". [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- Invalid email identifier is returned when the identifier is longer than 320 characters, does not contain exactly one @ character, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- A positive actor ID is required is returned when the actor ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- A positive membership revision is required is returned when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- CSRF token is invalid is returned when the submitted CSRF token does not match the login session. [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- CSRF protection is not configured is returned when no CSRF signing secret is configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the condition is not met, the system shows "Reauthentication required". [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- If the condition is not met, the system shows "Google account is not linked". [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- If the condition is not met, the system shows "Cannot remove the last sign-in method". [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)

#### Postconditions

- The system deletes identity. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Business Rules

- BR-AIS-32: Rejected with "Google account is not linked" when no identity is found on the Google unlink request [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
- BR-AIS-47: Rejected with "Cannot remove the last sign-in method" when the owner has no password hash set, with state owner and role owner [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1086: Rejected with "CSRF token is invalid" when the CSRF check applies and the submitted CSRF token is invalid or does not match the stored CSRF hash of the session [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541)
- BR-GEN-1408: Rejected when the expiry time is at or before now, or is later than now plus the CSRF maximum age in seconds [auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2047: Rejected when the cookie is missing or the submitted value is missing [auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when no secret is provided [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-929: Rejected with "Reauthentication required" when the age is missing, is negative, or is greater than 5 minutes [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-GEN-998: Rejected with "Authentication required" [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)



### UC-AIS-02: POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-02 [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Goal: The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Actors: External client [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Trigger: POST /api/v1/connectors/sources/{source_id}/no-changes [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
- Confidence: inferred [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

> Note: +20 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Main Flow

1. External client calls POST /api/v1/connectors/sources/{source_id}/no-changes. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
2. The system checks that the source identifier has the required format and that the source generation is at least 1 and within the allowed value limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that a valid workspace identifier is supplied. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that a session digest is supplied. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system reads the login session, the module lifecycle record, and the shared document records. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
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
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A detached access fence is required". [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- If the condition is not met, the system shows "Explicit boolean multi-workspace gate is required". [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)

#### Business Rules

- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-33: Rejected when the source's provider is of native type (state native) (code native_collection_required) [connectors/routes.py:1449-1450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1449-L1450) [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
- BR-AIS-52: Rejected with "Connector collection fence is stale" when the collection fence is not satisfied for the source, the payload's source generation, and the payload's connector revision, in the provisioning or stale state [connectors/routes.py:1451-1461](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1451-L1461) [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-260: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-2828: Rejected with "Source collector authentication required" [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the access scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2988: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-484: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-485: Providers must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-486: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when the actor account cannot be found [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-25: Fence source generation must be at least 1 [tools/public.py:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L144-L144)
- BR-SET-03: Providers may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Open Questions

- +20 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)



### UC-AIS-06: Fetch provider data for a connected source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-06 [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Goal: Allow an external client to start a provider data fetch for a connected source only after its identity, authentication, and access checks pass. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Actors: External client [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Trigger: POST /api/v1/connectors/sources/{source_id}/provider-fetch [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- Confidence: inferred [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

> Note: +44 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
> Note: flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Main Flow

1. An external client submits a request to fetch provider data for a connected source. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
2. The system checks that the source identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: next_eligible_at must be timezone-aware; A valid workspace ID is required; A valid workspace owner is required; A session digest is required; unsupported MCP collection interval; timezone must be a valid IANA timezone. [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97)
4. The system reads the login session, the module lifecycle record, and the shared document records. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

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
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A detached access fence is required". [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)

#### Business Rules

- BR-AIS-07: Connector revision must be at least 1 [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)
- BR-AIS-14: Next_eligible_at must be timezone-aware [service/schemas.py:1012-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1012-L1013) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97)
- BR-AIS-15: Received update count must be between 0 and 500 [connectors/native_fetch.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L86-L86)
- BR-AIS-16: Received update count must be between 0 and 500 [connectors/native_fetch.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L86-L86)
- BR-AIS-23: Source generation must be at least 1 [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)
- BR-AIS-29: Rejected with "Provider retry deadline must be timezone-aware" when the deadline has no timezone information or its UTC offset cannot be determined, with state None [connectors/native_fetch.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L111-L112)
- BR-AIS-39: Rejected with "Connector collection fence is stale" [connectors/native_fetch.py:625-638](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L625-L638)
- BR-AIS-45: Rejected with "Native provider is not configured" when the source provider is not a native provider while the state is native [connectors/native_fetch.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L583-L584)
- BR-AIS-53: Rejected with "invariant violated: receipt must not be None" when there is no receipt (state None) [connectors/native_fetch.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L784-L785)
- BR-AIS-61: Rejected with "Provider is collected by the scheduler only" when the source provider is one of the gated executor providers [connectors/native_fetch.py:585-588](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L585-L588)
- BR-AIS-63: Rejected with "Original collection reservation changed" when the source fence is missing, the source fence generation differs from the lease's source generation, the source fence workspace differs from the lease's workspace, or the access fence configuration revision differs from the lease's configuration revision (states: None) [connectors/native_fetch.py:680-687](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L680-L687)
- BR-AIS-66: Rejected with "next_eligible_at must be timezone-aware" when the value is present and has no timezone information or no UTC offset [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96)
- BR-GEN-03: must pass its validation check [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1074: Rejected with "Provider has no selectable sections" when the catalog is absent and the state is None [connectors/sections.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L271-L272)
- BR-GEN-1078: Rejected with "Global channels require web schedule without a country" [connectors/provider_options.py:780-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L780-L783)
- BR-GEN-1098: Rejected with "Podcast Index term search cannot use recent feed options" when the cleaned query differs from the submitted query, or any recent configuration key has a value (state: None) (only when `query is not None`) [connectors/provider_options_media.py:311-312](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options_media.py#L311-L312)
- BR-GEN-1190: Rejected with "{currency} is not offered by this provider" when the requested currency is set and is not among the listed currencies (only when `listed is not None`) [connectors/provider_options.py:873-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L873-L875)
- BR-GEN-1199: Rejected with "Authentication required" [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269)
- BR-GEN-1292: Rejected with "Workspace not found" when the discovered owner is missing, and the state is None or owner with the role owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1394: Rejected with "A detached access fence is required" when an expected value is supplied and it is not an access fence; the state is None [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261)
- BR-GEN-1451: Rejected with "Workspace not found" when no workspace is found [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333)
- BR-GEN-1633: Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is greater than 2, any reference is not an account session reference, any reference's account ID is not in the given IDs, or the actor session is missing [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249)
- BR-GEN-1654: Rejected with "At most {MAX_COINS} coins per source" when the number of coin IDs in the configuration exceeds the maximum allowed number of coins [connectors/provider_options.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L864-L865)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1907: Rejected with "Show ids apply only to followed shows mode" when the mode is not 'followed_shows' and TVmaze show IDs are present in the configuration [connectors/provider_options.py:786-787](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L786-L787)
- BR-GEN-1909: Rejected with "Followed shows require at least one TVMaze show id" when the mode is 'followed_shows' and no TVmaze show IDs are present in the configuration [connectors/provider_options.py:784-785](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L784-L785)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2005: Rejected with "At least one GitHub resource must be enabled" when none of the issues, pull requests, commits or releases inclusion options is selected [github/schemas.py:58-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L58-L61)
- BR-GEN-223: Github history days must be at most 365 [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [service/schemas.py:288-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L288-L288)
- BR-GEN-225: GitHub owner must match the required format [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [sources/provider-scope.tsx:898-898](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/provider-scope.tsx#L898-L898)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2510: Rejected with "REST connector URLs must use the default HTTP(S) port" when the URL specifies a port that is neither absent nor the expected port (only when `source.type == "api"`) [connectors/registry.py:293-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L293-L294)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2598: Rejected with "ITviec allows at most {MAX_ITVIEC_SEARCHES} keyword x city searches per source" when the provider is ITVIEC Jobs and the number of selected job keywords multiplied by the number of job cities (counting at least one) is greater than the ITVIEC search limit [connectors/provider_options.py:856-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L856-L863)
- BR-GEN-2599: Rejected with "NVD returns at most 20 CVEs per sync" when the provider is NVD and the requested maximum item count is greater than the upstream cap for NVD [connectors/provider_options.py:802-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L802-L803)
- BR-GEN-2671: Rejected when the remaining time is zero or less [connectors/native_fetch.py:183-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L183-L184) [pick/public.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L71-L72)
- BR-GEN-2693: Rejected with "Source connector URL is not configured" when the required URL is missing [connectors/registry.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L286-L287)
- BR-GEN-2828: Rejected with "Source collector authentication required" [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2837: Rejected with "Source collector authentication required" when the access scope is missing [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2887: Rejected with "GitHub repository must be a single repository name" when the GitHub repository value is '.' or '..', or it ends with '.git' when case is ignored [github/schemas.py:62-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L62-L65)
- BR-GEN-289: Selections must be unique [connectors/provider_options.py:853-855](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L853-L855)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-2928: Rejected with "Provider scope requires a registered source provider" [connectors/registry.py:232-283](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L232-L283)
- BR-GEN-2988: Rejected with "Source not found" when the source is missing [_routes/common.py:339-340](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L339-L340) [provisioning/_status.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_status.py#L96-L97)
- BR-GEN-3006: Rejected with "Source is not an MCP collection source" when the source type is not the provider type required by this endpoint [connectors/mcp.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L149-L150)
- BR-GEN-3008: Rejected with "REST connector requires items_path" [connectors/registry.py:288-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L288-L289)
- BR-GEN-3095: Rejected with "Discover actor and workspace owner before account admission" when the acting user ID is not an integer or is not greater than 0, the ID list is empty or has more than 2 entries, the acting user ID is not in the ID list, or any account ID is invalid (states: owner; roles: owner, workspace owner) [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240)
- BR-GEN-3120: Rejected with "Explicit boolean multi-workspace gate is required" [auth/public.py:230-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L230-L231)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3149: Rejected with "Unknown section for this provider" [connectors/sections.py:275-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/sections.py#L275-L277)
- BR-GEN-3225: Rejected with "Workspace not found" when the workspace is None [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52)
- BR-GEN-3328: Rejected with "Source is not active" [ingestion/_batches.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L85-L86) [ingestion/_batches.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_batches.py#L599-L600)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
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
- BR-GEN-813: Rejected with "A quote currency cannot equal the base" when the effective FX base currency, which is the configured value or otherwise a provider default, appears in the quotes (only when `listed is not None`) [connectors/provider_options.py:876-877](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_options.py#L876-L877)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-906: Rejected with "Authentication required" when the acting user account cannot be found [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279)
- BR-GEN-912: Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) [auth/public.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L347-L348)
- BR-GEN-915: Rejected with "Authentication required" when the actor account cannot be found [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161)
- BR-GOA-42: Source time zone must be at most 64 characters long [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [settings/schemas.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L34-L34)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REP-31: Schedule interval minutes must be between min interval minutes(provider) and 1440 [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/builtins.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L812-L814)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Open Questions

- +44 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-14: Receive external ingestion batches

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-14 [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Goal: Accept a batch of external records into workspace ingestion only when the caller, workspace, and batch data pass all checks. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Actors: External client [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Trigger: POST /api/v1/ingestion/batches [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- Confidence: inferred [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

> Note: +5 more in the rule catalogue [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
> Note: flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Main Flow

1. The external client submits a batch of records for ingestion. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
2. The system checks the entered data (Id must match the required format; Connector revision must be at least 1; Source generation must be at least 1; Records may contain at most 500 items; Batch key must be at most 255 characters long; Batch key must be at least 1 characters long; Cursor after must be at most 4096 characters long; Records may contain at least 1 items; alpha_vantage_result_exceeds_point_limit; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks whether the cursor value exceeds 4096 UTF-8 bytes. [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
4. The system checks whether the serialized batch payload exceeds 10 MiB. [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
5. The system checks that the request does not break this rule: provider record metadata is reserved for trusted normalization. [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
6. The system requires a session digest on the request. [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)

#### Alternative and Exception Flows

- The system rejects the batch with "Cursor exceeds 4096 UTF-8 bytes" when the cursor value is longer than 4096 UTF-8 bytes. [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- The system rejects the batch with "Batch payload exceeds 10 MiB" when the serialized payload is larger than 10 MiB. [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- If the condition is not met, the system shows "provider record metadata is reserved for trusted normalization". [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- The system rejects the request with "Collector authentication required" when the caller has no scope or is not permitted to ingest as a collector. [ingestion/routes.py:143-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L143-L151)
- If the condition is not met, the system shows "Ingestion unavailable". [ingestion/routes.py:152-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L152-L155)
- The system rejects the request with "A valid workspace ID is required" when the workspace ID is not a valid identifier. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- The system rejects the request with "A positive actor ID is required" when the actor ID is not a positive whole number. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system rejects the request with "A positive membership revision is required" when the membership revision is not a positive whole number. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- The system rejects the request with "A positive actor ID is required" when the acting user ID is not a positive whole number. [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- The system rejects the request with "Source identity and generation must be supplied together" when only one of the source identity or source generation is given. [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- The system rejects the request with "A valid source ID and positive generation are required" when the source ID is not a valid identifier or the source generation is not a positive whole number. [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The system rejects the request with "Authentication required" when the scope is neither an internal job scope nor a workspace context. [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- If the condition is not met, the system shows "Workspace owner required". [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192)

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
- BR-AIS-35: Rejected with "Batch payload exceeds 10 MiB" when the UTF-8 encoded payload is larger than 10 * 1024 * 1024 bytes [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
- BR-AIS-40: Rejected with "Ingestion unavailable" [ingestion/routes.py:152-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L152-L155)
- BR-AIS-59: Rejected with "Collector authentication required" when the access scope is missing, or the collector is not permitted to ingest [ingestion/routes.py:143-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L143-L151)
- BR-AIS-67: Rejected with "Cursor exceeds 4096 UTF-8 bytes" when the value is present and its UTF-8 encoding is longer than 4096 bytes [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
- BR-AIS-69: Rejected with "provider record metadata is reserved for trusted normalization" [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected value is supplied and the fence differs from it; the state is None [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2829: Rejected with "Authentication required" [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-586: Source generation must be at least 1 [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-33: Alpha_vantage_result_exceeds_point_limit [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Open Questions

- +5 more in the rule catalogue [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
- flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-04: Delete credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-04 [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Goal: Let any authenticated user remove a stored credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Actors: Any authenticated user [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Trigger: Any authenticated user starts "Delete credential" on the screen [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
- Confidence: inferred [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Main Flow

1. An authenticated user starts the delete action. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
2. The system sends a request to remove the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Postconditions

- The system sends a request to remove the selected credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)



### UC-AIS-16: Rotate HTTP header credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-16 [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Goal: An authenticated user replaces an HTTP header credential on the external workflow service and gets a clear result for the update. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Actors: Any authenticated user [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Trigger: Any authenticated user starts "Rotate HTTP header credential" on Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
- Confidence: inferred [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Main Flow

1. Any authenticated user starts the rotate HTTP header action from the Drive credential operation screen. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
2. The system sends the new header credential to the external workflow service to replace the existing one. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
3. The system checks that the request does not break this rule: Credential update outcome is unknown. [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
4. The system checks that the request does not break this rule: n8n rejected credential update. [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Alternative and Exception Flows

- Credential update outcome is unknown: the service timed out (408) or returned a server error (500), so the update result cannot be confirmed. [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
- The workflow service rejects the credential update with an error response, so the new header credential is not applied. [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Postconditions

- The system sends the new header credential to the external workflow service to replace the existing one. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Business Rules

- BR-AIS-54: Rejected with "n8n rejected credential update" when the response is an error, leaving the state rejected [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)
- BR-AIS-55: Rejected with "Credential update outcome is unknown" when the response status code is 408, or the response status code is 500 or higher [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)

#### Screens

- Drive credential operation [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)



### UC-AIS-01: Create HTTP header

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-01 [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Goal: An authenticated user creates a new HTTP header credential from the Drive credential operation screen. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Actors: Any authenticated user [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Trigger: Any authenticated user starts "Create HTTP header" on Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
- Confidence: inferred [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Main Flow

1. Any authenticated user starts the create HTTP header action from the Drive credential operation screen. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
2. The system submits the new HTTP header credential to the external service so it can be saved. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Postconditions

- The system submits the new HTTP header credential to the external service so it can be saved. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Screens

- Drive credential operation [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)



### UC-AIS-19: View/Search ModuleLifecycleRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-AIS-19 [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Goal: not stated [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Actors: Any authenticated user [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Trigger: Any authenticated user starts "View/Search ModuleLifecycleRecord" on Agent settings workspace [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
- Confidence: inferred [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

> Note: +1 more in the rule catalogue [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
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

- BR-AIS-37: Rejected when the mapping is missing or it has no model value, with the state None (code model_role_unconfigured) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202)
- BR-GEN-1560: Rejected with "An explicit Agents workspace scope is required" when the caller's scope is neither a workspace scope nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)
- BR-GEN-2134: Rejected with "invariant violated: unexpected type for flag" when the flag is a boolean value [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2841: Rejected with "Workspace owner required" when the access role is not owner, in state owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3121: Rejected with "The configured multi-workspace feature flag must be a boolean" [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) [timeline/seed.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/seed.py#L24-L25)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when a required input is missing [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-74: Rejected with "Duplicate module id" when the descriptor ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101)

#### Test Scenarios

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Open Questions

- +1 more in the rule catalogue [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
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

- [Test Scenarios: Connector data collection and ingestion](fn-tests--cap-f165507e) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Lifecycle settings [settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Drive credential operation  | — |

## Data

- AISettingsRecord 
- Login session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- ModuleLifecycleRecord 
- Share document [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- RetentionSettingsRecord 
- identity 

## Rules

The business rules of this feature are listed in [Business Rules: Connector data collection and ingestion](fn-rules--cap-f165507e) [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-3 | Which business capability do the labels of cap-f165507e describe?  | open |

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
