# External Source Data Collection and Ingestion

## What It Is For

External Source Data Collection and Ingestion brings information from outside providers and feed sources into a personal workspace. It supports REST sources, feeds, software-as-a-service accounts, GitHub, and browser-based crawling, and each connector has scheduling and quota controls. [agents/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L34-L34) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

```mermaid
flowchart LR
  u1["Read an agent profile"]
  a1("User with default workspace read access")
  u2["Preview RSS source feed"]
  a2("Signed-in user")
  e1[("AuthSession , ModuleLifecycleRecord , O…")]
  u3["Download workspace data export"]
  u4["Read country instability index scores f…"]
  a3("User with workspace observer read access")
  u5["Retrieve evidence-backed correlations f…"]
  u6["Serve remote media through a verified p…"]
  a4("User with budget and workspace read acc…")
  u7["GET /api/v1/media/tile/ z / x / y"]
  u8["Unlink Google account"]
  a5("User with account write access")
  e2[("AuthSession , Owner")]
  e3[("identity")]
  u9["Admit source collection requests"]
  e4[("ModuleLifecycleRecord , Owner")]
  u10["POST /api/v1/connectors/sources/ source…"]
  u11["Request provider data fetch for a source"]
  u12["POST /api/v1/connectors/sources/ source…"]
  a1 --> u1
  a2 --> u2
  u2 -.->|"R"| e1
  a1 --> u3
  a3 --> u4
  a3 --> u5
  a4 --> u6
  a4 --> u7
  a5 --> u8
  u8 -.->|"R"| e2
  u8 -->|"D"| e3
  a2 --> u9
  u9 -.->|"R"| e4
  a2 --> u10
  u10 -.->|"R"| e1
  a2 --> u11
  u11 -.->|"R"| e1
  a2 --> u12
  u12 -.->|"R"| e1
```

[agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211)

> 8 more use cases are listed in the table below.

## Who Uses It

- External client
- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AIS-13 | Read an agent profile |  | GET /api/v1/agents/profiles/{profile_id} | below [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |
| UC-AIS-08 | Preview RSS source feed | The system calls POST /rss. | GET /api/v1/connectors/sources/{source_id}/rss | below [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) |
| UC-AIS-05 | Download workspace data export |  | GET /api/v1/exports/{output_format} | below [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |
| UC-AIS-11 | Read country instability index scores for a workspace |  | GET /api/v1/intelligence/cii | below [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-AIS-12 | Retrieve evidence-backed correlations for a workspace | The system validates the request. | GET /api/v1/intelligence/correlations | below [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-AIS-09 | Serve remote media through a verified proxy | The system recalculates where.rating gte. | GET /api/v1/media/proxy | below [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |
| UC-AIS-10 | GET /api/v1/media/tile/{z}/{x}/{y} | The system recalculates where.rating gte. | GET /api/v1/media/tile/{z}/{x}/{y} | below [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |
| UC-AIS-07 | Unlink Google account | The system deletes identity. | POST /api/v1/auth/google/unlink | below [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AIS-03 | Admit source collection requests |  | POST /api/v1/connectors/sources/{source_id}/collection-admission | [Open](fn-uc--UC-AIS-03) [connectors/routes.py:1382-1383](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1382-L1383) |
| UC-AIS-02 | POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord | The system checks that the request does not break this rule: Connector collection fence is stale. | POST /api/v1/connectors/sources/{source_id}/no-changes | below [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |
| UC-AIS-06 | Request provider data fetch for a source | The system reads Login session, ModuleLifecycleRecord, Account owner. | POST /api/v1/connectors/sources/{source_id}/provider-fetch | below [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |
| UC-AIS-15 | POST /api/v1/connectors/sources/{source_id}/sync AISettingsRecord | The system validates the request. | POST /api/v1/connectors/sources/{source_id}/sync | [Open](fn-uc--UC-AIS-15) [connectors/routes.py:1426-1427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1426-L1427) |
| UC-AIS-18 | Validate connector source configuration |  | POST /api/v1/connectors/sources/{source_id}/validate | [Open](fn-uc--UC-AIS-18) [connectors/routes.py:1127-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1127-L1128) |
| UC-AIS-14 | POST /api/v1/ingestion/batches ModuleLifecycleRecord | The system validates the request. | POST /api/v1/ingestion/batches | below [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |
| UC-AIS-04 | Delete credential | Remove a stored credential so that the external connection it supports no longer uses it. | User (not determined) starts "Delete credential" on the screen | below [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |
| UC-AIS-17 | Save retention settings | The system creates/updates RetentionSettingsRecord. | owner starts "Save retention settings" on Lifecycle settings | [Open](fn-uc--UC-AIS-17) [settings/lifecycle-settings.tsx:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L151-L151) [settings/lifecycle-settings.tsx:150-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L150-L150) |
| UC-AIS-16 | Rotate HTTP header credential | The system checks that the request does not break this rule: n8n rejected credential update. | User (not determined) starts "Rotate HTTP header credential" on Drive credential operation | below [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |
| UC-AIS-01 | Create HTTP header credential | Create an HTTP header credential in the external service and confirm that it was stored with an ID. | User (not determined) starts "Create HTTP header credential" on Drive credential operation | below [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |
| UC-AIS-19 | View/Search ModuleLifecycleRecord |  | User with default workspace read access starts "View/Search ModuleLifecycleRecord" on Agent settings workspace | below [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) |
| UC-AIS-20 | account deletion intro |  | User (not determined) starts "account deletion intro" on the screen | below [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-AIS-13: Read an agent profile

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-13 | The system checks that the request does not break this rule: invariant violated: unexpected type for flag. | User with default workspace read access | GET /api/v1/agents/profiles/{profile_id} | inferred [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150) |

> Note: flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  a1->>s1: Read an agent profile
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 16 more exceptions: see table
```

[agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L154-L154) [agents/routes.py:155-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L155-L155)

#### Main Flow

1. The user with default workspace read access requests one agent profile by its profile ID. [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)
2. The system checks that the profile ID matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)
4. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that a session digest is provided with the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
6. The system checks that the request does not break this rule: Agent profile not found. [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271)
7. The system checks that the request does not break this rule: invariant violated: unexpected type for flag. [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "An explicit Agents workspace scope is required" when the agents workspace scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E11 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the configured multi-workspace feature flag is not a boolean value [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E12 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Authentication required" when the caller's scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) | Authentication required |  | [BR-GEN-3444](fn-rules--cap-gen) |
| E15 | Rejected with "Explicit configured multi-workspace flag is required" when the type of the multi-workspace enabled setting is not bool [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) | Explicit configured multi-workspace flag is required |  | [BR-GEN-2217](fn-rules--cap-gen) |
| E16 | Rejected with "Agent profile not found" when the requested profile ID is not among the known agent profile titles [agents/specialists.py:270-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L270-L271) | Agent profile not found |  | [BR-GEN-3151](fn-rules--cap-gen) |
| E17 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E18 | Rejected (condition: mapping is None or not mapping.model) (code model_role_unconfigured) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202) | model role unconfigured |  | [BR-AIS-39](fn-rules--cap-f165507e) |
| E19 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |
| E20 | If Config ha entity ids is invalid, the system shows "Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers". [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers |  | [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-39](fn-rules--cap-f165507e), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-196](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3151](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202) [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)

#### Open Questions

- flow may be incomplete [agents/routes.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L149-L150)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-08: Preview RSS source feed

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-08 | The system calls POST /rss. | Signed-in user | GET /api/v1/connectors/sources/{source_id}/rss | inferred [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327) |

> Note: +44 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
> Note: flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , ModuleLifecycleRecor…
  participant x1 as POST /rss
  a1->>s1: Preview RSS source feed
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>x1: POST /rss
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 21 more exceptions: see table
```

[connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Main Flow

1. A signed-in user starts a preview of an RSS source for a connector. [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
2. The system validates the request inputs against the defined rules, including ID format, a connector revision of at least 1, a source generation of at least 1, cursor length limits, and at most 500 records. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request does not break this rule: A session digest is required; native_collection_required; Connector collection fence is stale; unsupported MCP collection interval; timezone must be a valid IANA timezone; RSS/Atom source required. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
4. The system reads Login session, ModuleLifecycleRecord, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
5. The system requests the feed content from the external RSS provider. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | Rejected with "Source collector authentication required" when the authorization scheme is not Bearer (ignoring case) or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534) | Source collector authentication required |  | [BR-GEN-3443](fn-rules--cap-gen) |
| E8 | Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543) | Source collector authentication required |  | [BR-GEN-3452](fn-rules--cap-gen) |
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E14 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E15 | Rejected with "A detached access fence is required" when an expected access fence is provided that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) | A detached access fence is required |  | [BR-GEN-1555](fn-rules--cap-gen) |
| E16 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E17 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E24 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |

- Internal checks: BR-GEN-3413 [connectors/registry.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L210-L211)

#### Postconditions

- The system requests the feed content from the external RSS provider. [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Business Rules

[BR-AIS-07](fn-rules--cap-f165507e), [BR-AIS-23](fn-rules--cap-f165507e), [BR-AIS-29](fn-rules--cap-f165507e), [BR-AIS-34](fn-rules--cap-f165507e), [BR-AIS-45](fn-rules--cap-f165507e), [BR-AIS-46](fn-rules--cap-f165507e), [BR-AIS-72](fn-rules--cap-f165507e), [BR-GEN-03](fn-rules--cap-gen), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1020](fn-rules--cap-gen), [BR-GEN-1021](fn-rules--cap-gen), [BR-GEN-1121](fn-rules--cap-gen), [BR-GEN-1173](fn-rules--cap-gen), [BR-GEN-1178](fn-rules--cap-gen), [BR-GEN-1179](fn-rules--cap-gen), [BR-GEN-118](fn-rules--cap-gen), [BR-GEN-1180](fn-rules--cap-gen), [BR-GEN-1181](fn-rules--cap-gen), [BR-GEN-1182](fn-rules--cap-gen), [BR-GEN-1183](fn-rules--cap-gen), [BR-GEN-1184](fn-rules--cap-gen), [BR-GEN-1185](fn-rules--cap-gen), [BR-GEN-1186](fn-rules--cap-gen), [BR-GEN-119](fn-rules--cap-gen), [BR-GEN-1207](fn-rules--cap-gen), [BR-GEN-124](fn-rules--cap-gen), [BR-GEN-1242](fn-rules--cap-gen), [BR-GEN-1243](fn-rules--cap-gen), [BR-GEN-1293](fn-rules--cap-gen), [BR-GEN-1316](fn-rules--cap-gen), [BR-GEN-1321](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1395](fn-rules--cap-gen), [BR-GEN-1396](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1554](fn-rules--cap-gen), [BR-GEN-1555](fn-rules--cap-gen), [BR-GEN-1577](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1737](fn-rules--cap-gen), [BR-GEN-1768](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1869](fn-rules--cap-gen), [BR-GEN-189](fn-rules--cap-gen), [BR-GEN-2053](fn-rules--cap-gen), [BR-GEN-2054](fn-rules--cap-gen), [BR-GEN-2062](fn-rules--cap-gen), [BR-GEN-2063](fn-rules--cap-gen), [BR-GEN-2198](fn-rules--cap-gen), [BR-GEN-2199](fn-rules--cap-gen), [BR-GEN-2200](fn-rules--cap-gen), [BR-GEN-2201](fn-rules--cap-gen), [BR-GEN-2202](fn-rules--cap-gen), [BR-GEN-2203](fn-rules--cap-gen), [BR-GEN-2204](fn-rules--cap-gen), [BR-GEN-2205](fn-rules--cap-gen), [BR-GEN-2207](fn-rules--cap-gen), [BR-GEN-2211](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-223](fn-rules--cap-gen), [BR-GEN-225](fn-rules--cap-gen), [BR-GEN-2265](fn-rules--cap-gen), [BR-GEN-229](fn-rules--cap-gen), [BR-GEN-2321](fn-rules--cap-gen), [BR-GEN-2331](fn-rules--cap-gen), [BR-GEN-2356](fn-rules--cap-gen), [BR-GEN-2358](fn-rules--cap-gen), [BR-GEN-2395](fn-rules--cap-gen), [BR-GEN-247](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2730](fn-rules--cap-gen), [BR-GEN-2758](fn-rules--cap-gen), [BR-GEN-2781](fn-rules--cap-gen), [BR-GEN-2804](fn-rules--cap-gen), [BR-GEN-289](fn-rules--cap-gen), [BR-GEN-2919](fn-rules--cap-gen), [BR-GEN-2924](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3055](fn-rules--cap-gen), [BR-GEN-3064](fn-rules--cap-gen), [BR-GEN-3174](fn-rules--cap-gen), [BR-GEN-3175](fn-rules--cap-gen), [BR-GEN-3184](fn-rules--cap-gen), [BR-GEN-3198](fn-rules--cap-gen), [BR-GEN-3201](fn-rules--cap-gen), [BR-GEN-3256](fn-rules--cap-gen), [BR-GEN-3285](fn-rules--cap-gen), [BR-GEN-3413](fn-rules--cap-gen), [BR-GEN-3443](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3452](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3514](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3577](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3664](fn-rules--cap-gen), [BR-GEN-3665](fn-rules--cap-gen), [BR-GEN-3667](fn-rules--cap-gen), [BR-GEN-3669](fn-rules--cap-gen), [BR-GEN-3676](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3833](fn-rules--cap-gen), [BR-GEN-3842](fn-rules--cap-gen), [BR-GEN-3875](fn-rules--cap-gen), [BR-GEN-3922](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3953](fn-rules--cap-gen), [BR-GEN-4052](fn-rules--cap-gen), [BR-GEN-425](fn-rules--cap-gen), [BR-GEN-433](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-474](fn-rules--cap-gen), [BR-GEN-539](fn-rules--cap-gen), [BR-GEN-540](fn-rules--cap-gen), [BR-GEN-543](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-566](fn-rules--cap-gen), [BR-GEN-567](fn-rules--cap-gen), [BR-GEN-580](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-676](fn-rules--cap-gen), [BR-GEN-688](fn-rules--cap-gen), [BR-GEN-689](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-835](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-859](fn-rules--cap-gen), [BR-GEN-913](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-33](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-REP-31](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)

#### Open Questions

- +44 more in the rule catalogue [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)
- flow may be incomplete [connectors/routes.py:1210-1211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1210-L1211) [connectors/routes.py:1323-1327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1323-L1327)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-05: Download workspace data export

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-05 | The system checks that the request does not break this rule: A positive membership revision is required. | User with default workspace read access | GET /api/v1/exports/{output_format} | inferred [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353) |

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant s1 as System
  a1->>s1: Download workspace data export
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1-->>a1: result
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Export actor does not match the workspa…
  end
  Note over s1: 9 more exceptions: see table
```

[export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)

#### Preconditions

- Requires account, default workspace read. [export/routes.py:356-356](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L356-L356) [export/routes.py:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L357-L357)

#### Main Flow

1. A signed-in user with default workspace read access requests a data export in the requested output format. [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)
2. The requested identifier is checked to match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Export actor does not match the workspace owner" when the caller's role is not owner or the caller is not the workspace owner's user [export/routes.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L281-L284) | Export actor does not match the workspace owner |  | [BR-AIS-69](fn-rules--cap-f165507e) |
| E5 | Rejected with "Export snapshot changed while reading owner pages" when the owner export metadata is missing, or the snapshot time or snapshot record count of a page no longer matches the export snapshot [export/routes.py:170-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L170-L176) | Export snapshot changed while reading owner pages |  | [BR-AIS-40](fn-rules--cap-f165507e) |
| E6 | Rejected with "Owner export exceeded its declared page bound" when the owner's export page payload size exceeds its declared maximum payload size [export/routes.py:183-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L183-L186) | Owner export exceeded its declared page bound |  | [BR-AIS-56](fn-rules--cap-f165507e) |
| E7 | Rejected with "Export exceeds the 32 MiB download bound" when the accumulated export size exceeds the 32 MiB download bound [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193) | Export exceeds the 32 MiB download bound |  | [BR-AIS-27](fn-rules--cap-f165507e) |
| E8 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E9 | Rejected with "Export contains too many records for one bounded download" when the export contains more than 100,000 records or more than 100,000 fences [export/routes.py:196-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L196-L199) | Export contains too many records for one bounded download |  | [BR-AIS-38](fn-rules--cap-f165507e) |
| E10 | Rejected with "Owner export page did not establish a snapshot" when the snapshot is None or the metadata is None [export/routes.py:203-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L203-L205) | Owner export page did not establish a snapshot |  | [BR-AIS-70](fn-rules--cap-f165507e) |
| E11 | Rejected with "Rendered export exceeds the 32 MiB download bound" when the rendered export is larger than the 32 MiB download bound [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333) | Rendered export exceeds the 32 MiB download bound |  | [BR-AIS-36](fn-rules--cap-f165507e) |
| E12 | Rejected with "Owner data changed during export; retry the download" when the export validation check fails because the owner data changed during the export [export/routes.py:261-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L261-L264) | Owner data changed during export; retry the download |  | [BR-AIS-55](fn-rules--cap-f165507e) |
| E13 | Rejected with "Conversation export privacy changed; retry the download" when the conversation history is being stored, or the current export privacy persisted flag or update timestamp differs from the values recorded with the dataset (only when `dataset in {"conversations", "messages"} and not dataset_meta["available"]`) [export/routes.py:229-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L229-L237) | Conversation export privacy changed; retry the download |  | [BR-AIS-57](fn-rules--cap-f165507e) |


#### Business Rules

[BR-AIS-27](fn-rules--cap-f165507e), [BR-AIS-36](fn-rules--cap-f165507e), [BR-AIS-38](fn-rules--cap-f165507e), [BR-AIS-40](fn-rules--cap-f165507e), [BR-AIS-55](fn-rules--cap-f165507e), [BR-AIS-56](fn-rules--cap-f165507e), [BR-AIS-57](fn-rules--cap-f165507e), [BR-AIS-69](fn-rules--cap-f165507e), [BR-AIS-70](fn-rules--cap-f165507e), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [export/routes.py:190-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L190-L193) [export/routes.py:330-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L330-L333)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [export/routes.py:352-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/export/routes.py#L352-L353)



### UC-AIS-11: Read country instability index scores for a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-11 | The system checks that the request does not break this rule: A valid workspace and positive revisions are required. | User with workspace observer read access | GET /api/v1/intelligence/cii | inferred [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Read country instability index scores f…
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1->>s1: checks actor user id
  s1-->>a1: result
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 3 more exceptions: see table
```

[news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)

#### Preconditions

- Requires workspace observer read. [news/routes.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L229-L229)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/intelligence/cii. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)
2. The system checks that the requested countries contain at most 31 items. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231)
3. The system checks the incoming request. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)
4. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
6. The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-09](fn-rules--cap-f165507e), [BR-AIS-21](fn-rules--cap-f165507e), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228)



### UC-AIS-12: Retrieve evidence-backed correlations for a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-12 | The system validates the request. | User with workspace observer read access | GET /api/v1/intelligence/correlations | inferred [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Retrieve evidence-backed correlations f…
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks self from at, self to at, self s…
  s1-->>a1: result
  break rejected
  s1-->>a1: Correlation query is invalid
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 9 more exceptions: see table
```

[news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)

#### Preconditions

- Requires workspace observer read. [news/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L195-L195)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/intelligence/correlations. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)
2. The system checks that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: correlation time bounds must be timezone-aware. [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194)
4. The system checks that the request does not break this rule: correlation scope is invalid. [news/schemas.py:200-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L200-L210)
5. The system checks the incoming request. [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184)
6. The system checks that the request does not break this rule: Correlation query is invalid. [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215)
7. The system checks the incoming request. [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | The request is refused with "Correlation query is invalid" when the time bounds lack a time zone offset. [news/schemas.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L193-L194) [news/routes.py:214-214](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L214) | 422: Correlation query is invalid |  | [BR-AIS-79](fn-rules--cap-f165507e), [BR-AIS-32](fn-rules--cap-f165507e) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [news/routes.py:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L53-L54) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E9 | Rejected with "Correlation query is invalid" (condition: validation error raised constructing correlation query) [news/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L214-L215) | Correlation query is invalid |  | [BR-AIS-76](fn-rules--cap-f165507e) |
| E10 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E12 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E13 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-19](fn-rules--cap-f165507e), [BR-AIS-20](fn-rules--cap-f165507e), [BR-AIS-22](fn-rules--cap-f165507e), [BR-AIS-32](fn-rules--cap-f165507e), [BR-AIS-76](fn-rules--cap-f165507e), [BR-AIS-79](fn-rules--cap-f165507e), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192)



### UC-AIS-09: Serve remote media through a verified proxy

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-09 | The system recalculates where.rating gte. | User with budget and workspace read access | GET /api/v1/media/proxy | inferred [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70) |

```mermaid
sequenceDiagram
  participant a1 as User with budget and workspace read acc…
  participant s1 as System
  a1->>s1: Serve remote media through a verified p…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks bound, subject
  s1-->>a1: result
  break media error
  s1-->>a1: media error
  end
  break rejected
  s1-->>a1: expired
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 10 more exceptions: see table
```

[chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L73-L73)

#### Main Flow

1. A user with budget and workspace read access requests remote media through the media proxy. [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)
2. The system checks that the id, token, source, protocol and hostname meet their required formats and custom checks, that the token is at most 256 characters and at most 2048 characters long, and rejects an invalid Telegram token. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209)
3. The system recomputes the signature of the token payload with the proxy key and rejects the request as a bad token if it does not match the supplied signature. [core/media_proxy.py:161-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L161-L164)
4. The system confirms that the subject bound in the token is a string that matches the requesting subject, and rejects the request as a bad token otherwise. [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172)
5. The system confirms that the token's kind is either empty or the feed kind, and rejects the request as a bad token otherwise. [core/media_proxy.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L173-L174)
6. The system calculates the rating filter target from the rating greater-than-or-equal condition in the where clause. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the signature recomputed over the token payload does not match the token's signature (code bad_token) [core/media_proxy.py:161-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L161-L164) | media error |  | [BR-AIS-50](fn-rules--cap-f165507e) |
| E2 | Rejected when the media proxy signing secret is empty (code not_configured) [core/media_proxy.py:59-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L59-L60) | media error |  | [BR-OTH-210](fn-rules--cap-d0941e68) |
| E3 | Rejected when the bound value is not text or does not exactly match the subject (code bad_token) [core/media_proxy.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L171-L172) | media error |  | [BR-AIS-52](fn-rules--cap-f165507e) |
| E4 | Rejected when the token type is neither blank nor the feed type (code bad_token) [core/media_proxy.py:173-174](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L173-L174) | media error |  | [BR-AIS-35](fn-rules--cap-f165507e) |
| E5 | Rejected with "expired" when the current time is later than the expiry time [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176) | expired |  | [BR-AIS-25](fn-rules--cap-f165507e) |
| E6 | Rejected when the URL is longer than 2048 characters, uses a scheme other than https, has no host, has a host that is an IP address, contains a colon or lacks a dot in the host, is localhost or ends with .localhost, .local or .internal, carries a username or password, uses a port other than 443 or no port, has a fragment, or contains control characters (code host_denied) [core/media_proxy.py:105-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L105-L120) | media error |  | [BR-OTH-132](fn-rules--cap-d0941e68) |
| E7 | Rejected when the media URL does not use the https scheme, has no host, its host is neither an allowed proxy host nor a search thumbnail host, it embeds credentials, its port is set and not 443, it has a fragment, or it contains control characters (code host_denied) [core/media_proxy.py:72-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L72-L82) | media error |  | [BR-OTH-240](fn-rules--cap-d0941e68) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | Rejected with "Remote widget media is disabled" when the widget remote media privacy flag is off [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61) | Remote widget media is disabled |  | [BR-AIS-28](fn-rules--cap-f165507e) |
| E12 | Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "Media unavailable". [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100) [chat/media_routes.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L64-L64) | 502: Media unavailable |  | [BR-GEN-2865](fn-rules--cap-gen), [BR-GEN-1400](fn-rules--cap-gen), [BR-GEN-1853](fn-rules--cap-gen) |
| E14 | If Invitation accept token is invalid, the system shows "Telegram token is invalid". [workspaces/schemas.py:209-209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L209-L209) [chat/media_routes.py:74-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L74-L74) | Telegram token is invalid |  | [BR-OWN-28](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-AIS-25](fn-rules--cap-f165507e), [BR-AIS-28](fn-rules--cap-f165507e), [BR-AIS-35](fn-rules--cap-f165507e), [BR-AIS-50](fn-rules--cap-f165507e), [BR-AIS-52](fn-rules--cap-f165507e), [BR-GEN-1400](fn-rules--cap-gen), [BR-GEN-1853](fn-rules--cap-gen), [BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-247](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2865](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-474](fn-rules--cap-gen), [BR-GEN-599](fn-rules--cap-gen), [BR-GEN-688](fn-rules--cap-gen), [BR-GEN-689](fn-rules--cap-gen), [BR-OTH-132](fn-rules--cap-d0941e68), [BR-OTH-210](fn-rules--cap-d0941e68), [BR-OTH-240](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-28](fn-rules--cap-9056fbe1) [core/media_proxy.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/media_proxy.py#L175-L176) [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L69-L70)



### UC-AIS-10: GET /api/v1/media/tile/{z}/{x}/{y}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-10 | The system recalculates where.rating gte. | User with budget and workspace read access | GET /api/v1/media/tile/{z}/{x}/{y} | inferred [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90) |

```mermaid
sequenceDiagram
  participant a1 as User with budget and workspace read acc…
  participant s1 as System
  a1->>s1: GET /api/v1/media/tile/ z / x / y
  s1->>s1: validates the request
  s1->>s1: checks z, x, y
  s1->>s1: checks user id
  s1-->>a1: result
  break rejected
  s1-->>a1: Tile out of range
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 3 more exceptions: see table
```

[chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)

#### Preconditions

- Requires budget, workspace read. [chat/media_routes.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L23-L23) [chat/media_routes.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L91-L91)

#### Main Flow

1. A user with budget and workspace read access requests a map tile by zoom level, column, and row. [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)
2. The request inputs are checked for the required identifier format, protocol, and hostname. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [gadgets/feed-model.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-model.ts#L59-L59)
3. The system checks that the request does not break this rule: bad_tile. [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)
4. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
5. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
6. The minimum rating filter is calculated for the query. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the tile zoom level is outside 0 to 19, or the tile column or row is outside 0 up to 2 to the power of the zoom level (code bad_tile) [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71) [chat/media_routes.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L96-L96) | 404: Tile out of range |  | [BR-AIS-41](fn-rules--cap-f165507e) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Remote widget media is disabled" when the widget remote media privacy flag is off [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61) | Remote widget media is disabled |  | [BR-AIS-28](fn-rules--cap-f165507e) |
| E6 | Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Media unavailable". [chat/media.py:99-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L99-L100) [chat/media_routes.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L64-L64) | 502: Media unavailable |  | [BR-GEN-2865](fn-rules--cap-gen), [BR-GEN-1400](fn-rules--cap-gen), [BR-GEN-1853](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-28](fn-rules--cap-f165507e), [BR-AIS-41](fn-rules--cap-f165507e), [BR-GEN-1400](fn-rules--cap-gen), [BR-GEN-1853](fn-rules--cap-gen), [BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-247](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2865](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-474](fn-rules--cap-gen), [BR-GEN-688](fn-rules--cap-gen), [BR-GEN-689](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [chat/media_routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L60-L61) [chat/media.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media.py#L70-L71)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [chat/media_routes.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/media_routes.py#L89-L90)



### UC-AIS-07: Unlink Google account

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-07 | The system deletes identity. | User with account write access | POST /api/v1/auth/google/unlink | inferred [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data identity
  a1->>s1: Unlink Google account
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>s1: checks identity
  s1->>d2: deletes
  s1-->>a1: result
  break rejected
  s1-->>a1: Authentication state changed retry the…
  end
  break rejected
  s1-->>a1: Authentication required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 8 more exceptions: see table
```

[auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

#### Preconditions

- Requires account write. [auth/routes.py:1136-1136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1136-L1136)

#### Main Flow

1. A User with account write access submits a request to unlink the Google account from their profile. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)
2. The system checks that the submitted identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Authentication required. [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520)
4. The system reads Login session, Account owner. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system checks that a linked Google identity exists for the account and rejects the request if none is found. [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145)
6. The system checks that the account has a password, so that the user is not left without a sign-in method, and rejects the request if it does not. [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)
7. The system deletes the linked Google identity from the account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Authentication state changed; retry the request" when the database reports the nowait lock-contention state 55P03 on the owner row [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-1632](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication required" when the owner is missing [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-3001](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from owner_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-1070](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the owner has no active account [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-1080](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie is invalid or the supplied CSRF token does not match the session's stored token [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-1193](fn-rules--cap-gen) |
| E9 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-2875](fn-rules--cap-gen) |
| E10 | Rejected with "Reauthentication required" when the owner's last password reauthentication is missing, lies in the future, or is more than 5 minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-972](fn-rules--cap-gen) |
| E11 | Rejected with "Google account is not linked" when the owner has no linked Google account [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) | Google account is not linked |  | [BR-AIS-33](fn-rules--cap-f165507e) |
| E12 | Rejected with "Cannot remove the last sign-in method" when the owner has no password on file and roles=owner [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147) | Cannot remove the last sign-in method |  | [BR-AIS-54](fn-rules--cap-f165507e) |


#### Postconditions

- The system deletes the linked Google identity from the account. [auth/routes.py:1148-1148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1148-L1148)

#### Business Rules

[BR-AIS-33](fn-rules--cap-f165507e), [BR-AIS-54](fn-rules--cap-f165507e), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1070](fn-rules--cap-gen), [BR-GEN-1080](fn-rules--cap-gen), [BR-GEN-1193](fn-rules--cap-gen), [BR-GEN-1569](fn-rules--cap-gen), [BR-GEN-1632](fn-rules--cap-gen), [BR-GEN-2397](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2875](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3001](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-972](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [auth/routes.py:1144-1145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1144-L1145) [auth/routes.py:1146-1147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1146-L1147)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)



### UC-AIS-02: POST /api/v1/connectors/sources/{source_id}/no-changes AISettingsRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-02 | The system checks that the request does not break this rule: Connector collection fence is stale. | Signed-in user | POST /api/v1/connectors/sources/{source_id}/no-changes | inferred [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502) |

> Note: +20 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , ModuleLifecycleRecor…
  a1->>s1: POST /api/v1/connectors/sources/ source…
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1->>s1: validates the request
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 21 more exceptions: see table
```

[connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Main Flow

1. Signed-in user calls POST /api/v1/connectors/sources/{source_id}/no-changes. [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)
2. The system checks the entered data (Id must match the required format; Source generation must be at least 1; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
5. The system reads Login session, ModuleLifecycleRecord, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
6. The system checks that the request does not break this rule: native_collection_required. [connectors/routes.py:1524-1525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1524-L1525)
7. The system checks that the request does not break this rule: Connector collection fence is stale. [connectors/routes.py:1526-1536](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1526-L1536)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | Rejected with "Source collector authentication required" when the authorization scheme is not Bearer (ignoring case) or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534) | Source collector authentication required |  | [BR-GEN-3443](fn-rules--cap-gen) |
| E8 | Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543) | Source collector authentication required |  | [BR-GEN-3452](fn-rules--cap-gen) |
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E14 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E15 | Rejected with "A detached access fence is required" when an expected access fence is provided that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) | A detached access fence is required |  | [BR-GEN-1555](fn-rules--cap-gen) |
| E16 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E17 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E24 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-AIS-34](fn-rules--cap-f165507e), [BR-AIS-58](fn-rules--cap-f165507e), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1321](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1554](fn-rules--cap-gen), [BR-GEN-1555](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-2356](fn-rules--cap-gen), [BR-GEN-2358](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-260](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3443](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3452](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3676](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-484](fn-rules--cap-gen), [BR-GEN-485](fn-rules--cap-gen), [BR-GEN-486](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-SET-03](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)

#### Open Questions

- +20 more in the rule catalogue [connectors/routes.py:1501-1502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L1501-L1502)



### UC-AIS-06: Request provider data fetch for a source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-06 | The system reads Login session, ModuleLifecycleRecord, Account owner. | Signed-in user | POST /api/v1/connectors/sources/{source_id}/provider-fetch | inferred [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635) |

> Note: +63 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
> Note: flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , ModuleLifecycleRecor…
  a1->>s1: Request provider data fetch for a source
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: next_eligible_at must be timezone-aware
  end
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Main Flow

1. A signed-in user submits a provider fetch request for a data source. [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
2. The system checks that the source identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the timestamp is timezone-aware, that a valid workspace ID is provided, that a session digest is provided, that provider collection is available, that the collection interval is supported, and that the timezone is a valid IANA timezone. [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96) [connectors/native_fetch.py:91-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L91-L97)
4. The system reads Login session, ModuleLifecycleRecord, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "next_eligible_at must be timezone-aware" when a next eligible time value is present and has no timezone offset [connectors/native_fetch.py:95-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L95-L96) | next_eligible_at must be timezone-aware |  | [BR-AIS-77](fn-rules--cap-f165507e) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "Source collector authentication required" when the authorization scheme is not Bearer (ignoring case) or no token is supplied [connectors/routes.py:533-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L533-L534) | Source collector authentication required |  | [BR-GEN-3443](fn-rules--cap-gen) |
| E9 | Rejected with "Source collector authentication required" when the source collector scope cannot be resolved [connectors/routes.py:542-543](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L542-L543) | Source collector authentication required |  | [BR-GEN-3452](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E14 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E15 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E16 | Rejected with "A detached access fence is required" when an expected access fence is provided that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) | A detached access fence is required |  | [BR-GEN-1555](fn-rules--cap-gen) |
| E17 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E18 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E25 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |

- Internal checks: BR-GEN-3413 [connectors/registry.py:210-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/registry.py#L210-L211)

#### Business Rules

[BR-AIS-07](fn-rules--cap-f165507e), [BR-AIS-14](fn-rules--cap-f165507e), [BR-AIS-15](fn-rules--cap-f165507e), [BR-AIS-16](fn-rules--cap-f165507e), [BR-AIS-23](fn-rules--cap-f165507e), [BR-AIS-30](fn-rules--cap-f165507e), [BR-AIS-42](fn-rules--cap-f165507e), [BR-AIS-43](fn-rules--cap-f165507e), [BR-AIS-51](fn-rules--cap-f165507e), [BR-AIS-59](fn-rules--cap-f165507e), [BR-AIS-71](fn-rules--cap-f165507e), [BR-AIS-74](fn-rules--cap-f165507e), [BR-AIS-77](fn-rules--cap-f165507e), [BR-GEN-03](fn-rules--cap-gen), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1173](fn-rules--cap-gen), [BR-GEN-1182](fn-rules--cap-gen), [BR-GEN-1183](fn-rules--cap-gen), [BR-GEN-1207](fn-rules--cap-gen), [BR-GEN-1242](fn-rules--cap-gen), [BR-GEN-1243](fn-rules--cap-gen), [BR-GEN-1316](fn-rules--cap-gen), [BR-GEN-1321](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1554](fn-rules--cap-gen), [BR-GEN-1555](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1737](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1869](fn-rules--cap-gen), [BR-GEN-2062](fn-rules--cap-gen), [BR-GEN-2063](fn-rules--cap-gen), [BR-GEN-2198](fn-rules--cap-gen), [BR-GEN-2199](fn-rules--cap-gen), [BR-GEN-2202](fn-rules--cap-gen), [BR-GEN-2204](fn-rules--cap-gen), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-223](fn-rules--cap-gen), [BR-GEN-225](fn-rules--cap-gen), [BR-GEN-2265](fn-rules--cap-gen), [BR-GEN-2331](fn-rules--cap-gen), [BR-GEN-2356](fn-rules--cap-gen), [BR-GEN-2358](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2781](fn-rules--cap-gen), [BR-GEN-289](fn-rules--cap-gen), [BR-GEN-2924](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3064](fn-rules--cap-gen), [BR-GEN-3174](fn-rules--cap-gen), [BR-GEN-3175](fn-rules--cap-gen), [BR-GEN-3184](fn-rules--cap-gen), [BR-GEN-3201](fn-rules--cap-gen), [BR-GEN-3256](fn-rules--cap-gen), [BR-GEN-3261](fn-rules--cap-gen), [BR-GEN-3285](fn-rules--cap-gen), [BR-GEN-3413](fn-rules--cap-gen), [BR-GEN-3443](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3452](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3514](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3577](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3664](fn-rules--cap-gen), [BR-GEN-3665](fn-rules--cap-gen), [BR-GEN-3667](fn-rules--cap-gen), [BR-GEN-3669](fn-rules--cap-gen), [BR-GEN-3676](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3842](fn-rules--cap-gen), [BR-GEN-3922](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-4052](fn-rules--cap-gen), [BR-GEN-433](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-539](fn-rules--cap-gen), [BR-GEN-540](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-566](fn-rules--cap-gen), [BR-GEN-567](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-835](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-859](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REP-31](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32) [connectors/native_fetch.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L71-L71)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)

#### Open Questions

- +63 more in the rule catalogue [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)
- flow may be incomplete [connectors/routes.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L634-L635)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-14: POST /api/v1/ingestion/batches ModuleLifecycleRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-14 | The system validates the request. | Signed-in user | POST /api/v1/ingestion/batches | inferred [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120) |

> Note: flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: POST /api/v1/ingestion/batches ModuleLi…
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: checks payload
  s1-->>a1: result
  break rejected
  s1-->>a1: Cursor exceeds 4096 UTF-8 bytes
  end
  break rejected
  s1-->>a1: Batch payload exceeds 10 MiB
  end
  break rejected
  s1-->>a1: provider_record metadata is reserved fo…
  end
  break rejected
  s1-->>a1: Collector authentication required
  end
  Note over s1: 15 more exceptions: see table
```

[ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Main Flow

1. Signed-in user calls POST /api/v1/ingestion/batches. [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)
2. The system checks the entered data (Id must match the required format; Connector revision must be at least 1; Source generation must be at least 1; Records may contain at most 500 items; Batch key must be at most 255 characters long; Batch key must be at least 1 characters long; Cursor after must be at most 4096 characters long; Records may contain at least 1 items; alpha_vantage_result_exceeds_point_limit; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks that the request does not break this rule: Cursor exceeds 4096 UTF-8 bytes. [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71)
4. The system checks that the request does not break this rule: Batch payload exceeds 10 MiB. [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87)
5. The system checks that the request does not break this rule: provider record metadata is reserved for trusted normalization. [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82)
6. The system validates the request. [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [ingestion/schemas.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L60-L60)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Cursor exceeds 4096 UTF-8 bytes" when a batch cursor value is present and its UTF-8 encoding is longer than 4096 bytes [ingestion/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L70-L71) | Cursor exceeds 4096 UTF-8 bytes |  | [BR-AIS-78](fn-rules--cap-f165507e) |
| E2 | Rejected with "Batch payload exceeds 10 MiB" when the serialized batch payload exceeds 10 MiB in UTF-8 bytes [ingestion/schemas.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L86-L87) | Batch payload exceeds 10 MiB |  | [BR-AIS-37](fn-rules--cap-f165507e) |
| E3 | Rejected with "provider record metadata is reserved for trusted normalization" when any record's metadata contains a reserved provider-proof or native Telegram key [ingestion/schemas.py:77-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L77-L82) | provider record metadata is reserved for trusted normalization |  | [BR-AIS-80](fn-rules--cap-f165507e) |
| E4 | Rejected with "Collector authentication required" when the collector scope is missing or the collector is not permitted to ingest for the source under the "ingestion:write" credential scope [ingestion/routes.py:143-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L143-L151) | Collector authentication required |  | [BR-AIS-68](fn-rules--cap-f165507e) |
| E5 | Rejected with "Ingestion unavailable" when the ingestion module is not enabled for the workspace [ingestion/routes.py:152-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L152-L155) | Ingestion unavailable |  | [BR-AIS-44](fn-rules--cap-f165507e) |
| E6 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | Rejected with "Authentication required" when the caller's scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) | Authentication required |  | [BR-GEN-3444](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E16 | Rejected with "Explicit configured multi-workspace flag is required" when the type of the multi-workspace enabled setting is not bool [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) | Explicit configured multi-workspace flag is required |  | [BR-GEN-2217](fn-rules--cap-gen) |
| E17 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E18 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E19 | If Connector preview records is invalid, the system shows "alpha_vantage_result_exceeds_point_limit". [service/schemas.py:1039-1039](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1039-L1039) [providers/world_data.py:343-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/world_data.py#L343-L344) | alpha_vantage_result_exceeds_point_limit |  | [BR-OTH-33](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-AIS-05](fn-rules--cap-f165507e), [BR-AIS-06](fn-rules--cap-f165507e), [BR-AIS-07](fn-rules--cap-f165507e), [BR-AIS-08](fn-rules--cap-f165507e), [BR-AIS-10](fn-rules--cap-f165507e), [BR-AIS-11](fn-rules--cap-f165507e), [BR-AIS-17](fn-rules--cap-f165507e), [BR-AIS-18](fn-rules--cap-f165507e), [BR-AIS-23](fn-rules--cap-f165507e), [BR-AIS-24](fn-rules--cap-f165507e), [BR-AIS-37](fn-rules--cap-f165507e), [BR-AIS-44](fn-rules--cap-f165507e), [BR-AIS-68](fn-rules--cap-f165507e), [BR-AIS-78](fn-rules--cap-f165507e), [BR-AIS-80](fn-rules--cap-f165507e), [BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-33](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [ingestion/schemas.py:61-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/schemas.py#L61-L61) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)

#### Open Questions

- flow may be incomplete [ingestion/routes.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L119-L120)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-04: Delete credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-04 | Remove a stored credential so that the external connection it supports no longer uses it. | User (not determined) | User (not determined) starts "Delete credential" on the screen | inferred [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as DELETE /api/v1/credentials/ credential_…
  a1->>s1: Delete credential
  s1->>x1: DELETE /api/v1/credentials/ credential_…
  s1-->>a1: result
```

[connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Main Flow

1. The User (not determined) starts the delete action for the credential. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)
2. The system sends a delete request for the credential to the external credential service. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Postconditions

- The system sends a delete request for the credential to the external credential service. [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:297-298](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L297-L298)



### UC-AIS-16: Rotate HTTP header credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-16 | The system checks that the request does not break this rule: n8n rejected credential update. | User (not determined) | User (not determined) starts "Rotate HTTP header credential" on Drive credential operation | inferred [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive credential operation
  participant s1 as System
  participant x1 as PATCH /api/v1/credentials/ credential_id
  a1->>u1: Rotate HTTP header credential
  u1->>s1: Rotate HTTP header credential
  s1->>x1: PATCH /api/v1/credentials/ credential_id
  s1->>s1: checks response status code
  s1->>s1: checks response
  s1-->>u1: result
  break rejected
  s1-->>u1: Credential update outcome is unknown
  end
  break rejected
  s1-->>u1: n8n rejected credential update
  end
```

[connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Main Flow

1. A User (not determined) starts the rotate HTTP header operation from the Drive credential operation screen. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
2. The system sends a credential update request for the selected credential to the external workflow service. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)
3. The system checks that the request does not break this rule: Credential update outcome is unknown. [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)
4. The system checks that the request does not break this rule: n8n rejected credential update. [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Credential update outcome is unknown" when the response status code is 408 or 500 or higher [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286) | Credential update outcome is unknown |  | [BR-AIS-63](fn-rules--cap-f165507e) |
| E2 | Rejected with "n8n rejected credential update" when the n8n credential update response reports an error [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288) | n8n rejected credential update |  | [BR-AIS-61](fn-rules--cap-f165507e) |


#### Postconditions

- The system sends a credential update request for the selected credential to the external workflow service. [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)

#### Business Rules

[BR-AIS-61](fn-rules--cap-f165507e), [BR-AIS-63](fn-rules--cap-f165507e) [connectors/credentials.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L287-L288) [connectors/credentials.py:285-286](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L285-L286)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:276-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L276-L277)



### UC-AIS-01: Create HTTP header credential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-01 | Create an HTTP header credential in the external service and confirm that it was stored with an ID. | User (not determined) | User (not determined) starts "Create HTTP header credential" on Drive credential operation | inferred [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Drive credential operation
  participant s1 as System
  participant x1 as POST /api/v1/credentials
  a1->>u1: Create HTTP header credential
  u1->>s1: Create HTTP header credential
  s1->>x1: POST /api/v1/credentials
  s1->>s1: checks
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break rejected
  s1-->>u1: Credential create outcome is unknown
  end
  break rejected
  s1-->>u1: n8n rejected credential creation
  end
  break rejected
  s1-->>u1: Credential create response omitted its…
  end
```

[connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Main Flow

1. An actor, not yet determined, starts the create HTTP header action on the Drive credential operation screen. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
2. The system sends a credential creation request to the external service. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)
3. The system checks that the request does not break this rule: Credential create outcome is unknown. [connectors/credentials.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L257-L258)
4. The system checks that the request does not break this rule: n8n rejected credential creation. [connectors/credentials.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L259-L260)
5. The system checks that the request does not break this rule: Credential create response omitted its ID. [connectors/credentials.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L262-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Credential create outcome is unknown" when the response status code is 408 or 500 or higher [connectors/credentials.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L257-L258) | Credential create outcome is unknown |  | [BR-AIS-62](fn-rules--cap-f165507e) |
| E2 | Rejected with "n8n rejected credential creation" when the n8n credential creation response reports an error [connectors/credentials.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L259-L260) | n8n rejected credential creation |  | [BR-AIS-60](fn-rules--cap-f165507e) |
| E3 | Rejected with "Credential create response omitted its ID" when the returned credential identifier is not a string or is empty [connectors/credentials.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L262-L263) | Credential create response omitted its ID |  | [BR-AIS-53](fn-rules--cap-f165507e) |


#### Postconditions

- The system sends a credential creation request to the external service. [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)

#### Business Rules

[BR-AIS-53](fn-rules--cap-f165507e), [BR-AIS-60](fn-rules--cap-f165507e), [BR-AIS-62](fn-rules--cap-f165507e) [connectors/credentials.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L262-L263) [connectors/credentials.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L259-L260)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [connectors/credentials.py:248-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/credentials.py#L248-L249)



### UC-AIS-19: View/Search ModuleLifecycleRecord

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-19 | not stated | User with default workspace read access | User with default workspace read access starts "View/Search ModuleLifecycleRecord" on Agent settings workspace | inferred [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67) |

> Note: flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

```mermaid
sequenceDiagram
  participant a1 as User with default workspace read access
  participant u1 as UI Agent settings workspace
  participant s1 as System
  a1->>u1: View/Search ModuleLifecycleRecord
  u1->>s1: View/Search ModuleLifecycleRecord
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: invariant violated unexpected type for…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 13 more exceptions: see table
```

[agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Preconditions

- Requires account, default workspace read. [agents/routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L128-L128) [agents/routes.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L129-L129)

#### Main Flow

1. User with default workspace read access starts "View/Search ModuleLifecycleRecord" on Agent settings workspace. [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "invariant violated: unexpected type for flag". [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "An explicit Agents workspace scope is required". [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Workspace owner required". [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [agents/access.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L50-L51) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Duplicate module id". [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the system shows "Module {descriptor.id} has missing dependencies". [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E17 | If the condition is not met, the request is rejected (model role unconfigured). [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202) | model role unconfigured |  | [BR-AIS-39](fn-rules--cap-f165507e) |


#### Business Rules

[BR-AIS-39](fn-rules--cap-f165507e), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [agents/specialists.py:200-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/specialists.py#L200-L202) [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)

#### Open Questions

- flow may be incomplete [agents/api.ts:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L84-L84) [agents/api.ts:67-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L67-L67)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AIS-20: account deletion intro

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AIS-20 | not stated | User (not determined) | User (not determined) starts "account deletion intro" on the screen | inferred [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /api/v1/exports/json
  a1->>s1: account deletion intro
  s1->>x1: GET /api/v1/exports/json
  s1-->>a1: result
```

[account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Main Flow

1. User (not determined) starts "account deletion intro" on the screen. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
2. The system calls GET /api/v1/exports/json. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Test Scenarios

- [Test Scenarios: External Source Data Collection and Ingestion](fn-tests--cap-f165507e) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Lifecycle settings [settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Drive credential operation  | — |

### Agent settings workspace

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Agent settings workspace</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Specialist agents</div><div style="font-weight:700;margin:4px 0">Recent runs</div><div style="font-size:12px;opacity:.7">Configure bounded profiles and review recent durable runs.</div><div style="font-size:12px;opacity:.7">Showing the latest 25 matching runs.</div><div style="font-size:12px;opacity:.7">{total} recent runs · {succeeded} succeeded · {failed} failed</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Allowed sources</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Enabled</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">System prompt</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save profile</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Discard changes</span></div></div></div>

[agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) [agents/agent-settings.tsx:121-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L121-L134)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Allowed sources | checkbox | — | — |
| Enabled | checkbox | — | — |
| System prompt | textarea | — | — |
| Save profile | button (primary) | — | [UC-MCP-09](fn-uc--UC-MCP-09) |
| Discard changes | button | — | UC-MCP-01 |

### Lifecycle settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Lifecycle settings</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Retention and modules</div><div style="font-weight:700;margin:4px 0">Trace retention</div><div style="font-weight:700;margin:4px 0">Optional modules</div><div style="font-weight:700;margin:4px 0">Latest maintenance pass</div><div style="font-size:12px;opacity:.7">Old terminal agent traces are redacted. Raw sources and document history remain retained.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Retain agent traces (days)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div><div style="font-size:11px;opacity:.7">Retain agent traces (days) must be at most 3650</div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Enabled</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save retention settings</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save retention</span></div></div></div>

[settings/lifecycle-settings.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L28-L38) [settings/lifecycle-settings.tsx:56-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L56-L64)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retain agent traces (days) | number | BR-AIS-01 | — |
| Enabled | checkbox | — | — |
| Save retention settings | button (primary) | — | [UC-AIS-17](fn-uc--UC-AIS-17) |
| Save retention | button | `saveRetention.isPending \|\| days === null \|\| days < 1 \|\| days > 3650` | — |

## Data

```mermaid
erDiagram
  e1["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e2["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e2 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## Rules

The business rules of this feature are listed in [Business Rules: External Source Data Collection and Ingestion](fn-rules--cap-f165507e): 80 validation [settings/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L71-L71) [settings/lifecycle-settings.tsx:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/lifecycle-settings.tsx#L68-L68).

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
