# Scheduled Automation and Task Management

## What It Is For

Each automation rule is kept as a series of versions, so every change is recorded. [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) When a user edits a rule, the change is saved as a new version, and its schedule and replay state stay consistent with each other.

```mermaid
flowchart LR
  u1["Read the workspace brief schedule"]
  a1("User with workspace observer read access")
  u2["Retrieve an MCP connection"]
  a2("External client")
  u3["Cancel agent browser job"]
  a3("User with account write and workspace w…")
  e1[("BrowserPageEvidence")]
  e2[("BrowserReadJob")]
  e3[("ReplayHead , ReplayRecord")]
  u4["Run MCP connection draft check"]
  u5["PUT /api/v1/briefs/schedule BriefSchedu…"]
  a4("User with workspace write access")
  e4[("BriefScheduleRow")]
  u6["Cancel automation rule deletion"]
  e5[("Automation")]
  e6[("AutomationRevision")]
  u7["Delete automation rule"]
  u8["Delete automation rule"]
  u9["Save Brief task"]
  e7[("AutomationSchedule")]
  u10["Save topic watch rule"]
  u11["Edit automation rule"]
  u12["Move automation rule down"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  u3 -->|"D"| e1
  u3 -->|"U"| e2
  u3 -->|"U"| e3
  a2 --> u4
  a4 --> u5
  u5 -->|"U"| e4
  u5 -->|"U"| e3
  a3 --> u6
  u6 -->|"U"| e5
  u6 -->|"C"| e6
  u6 -->|"U"| e3
  a3 --> u7
  u7 -->|"U"| e5
  u7 -->|"C"| e6
  u7 -->|"U"| e3
  a3 --> u8
  u8 -->|"U"| e5
  u8 -->|"C"| e6
  u8 -->|"U"| e3
  a3 --> u9
  u9 -.->|"R"| e5
  u9 -->|"C"| e6
  u9 -.->|"R"| e7
  u9 -->|"U"| e3
  a3 --> u10
  u10 -.->|"R"| e5
  u10 -->|"C"| e6
  u10 -.->|"R"| e7
  u10 -->|"U"| e3
  a3 --> u11
  u11 -.->|"R"| e5
  u11 -->|"C"| e6
  u11 -.->|"R"| e7
  u11 -->|"U"| e3
  a3 --> u12
  u12 -.->|"R"| e5
  u12 -->|"C"| e6
  u12 -.->|"R"| e7
  u12 -->|"U"| e3
```

[dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)

> 10 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUTO-15 | Read the workspace brief schedule | The system checks that the request does not break this rule: Instance operator identity is required. | GET /api/v1/briefs/schedule | below [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-AUTO-08 | Retrieve an MCP connection | The system checks that the request does not break this rule: MCP connection not found. | GET /api/v1/mcp/connections/{connection_id} | below [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |
| UC-AUTO-01 | Cancel agent browser job |  | POST /api/v1/agent-browser-jobs/{job_id}/cancel | [Open](fn-uc--UC-AUTO-01) [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
| UC-AUTO-07 | Run MCP connection draft check |  | POST /api/v1/mcp/connections/{connection_id}/draft-check | below [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| UC-AUTO-18 | PUT /api/v1/briefs/schedule BriefScheduleRow | The system creates/updates BriefScheduleRow. | PUT /api/v1/briefs/schedule | below [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-AUTO-04 | Cancel automation rule deletion | The system updates Automation rule. | User with account write and workspace write access chooses "Cancel" on Delete {name}? | [Open](fn-uc--UC-AUTO-04) [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-05 | Delete automation rule | The system updates Automation rule. | User with account write and workspace write access chooses "Delete" on Automation settings | [Open](fn-uc--UC-AUTO-05) [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-06 | Delete automation rule |  | User with account write and workspace write access chooses "Delete" on Scheduled tasks workspace | [Open](fn-uc--UC-AUTO-06) [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-09 | Save Brief task | The system creates Automation Rule Version. | User with account write and workspace write access chooses "Save" on Brief task editor | [Open](fn-uc--UC-AUTO-09) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-10 | Save topic watch rule |  | User with account write and workspace write access chooses "Save" on Topic watch editor | [Open](fn-uc--UC-AUTO-10) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-11 | Edit automation rule |  | User with account write and workspace write access chooses "Edit" on Automation settings | [Open](fn-uc--UC-AUTO-11) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-12 | Move automation rule down | The system creates Automation Rule Version. | User with account write and workspace write access chooses "Move down" on Rule editor | [Open](fn-uc--UC-AUTO-12) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-02 | Create a blank scheduled task | The system creates Automation rule, Automation Rule Version. | User with account write and workspace write access chooses "Blank task" on Scheduled tasks workspace | [Open](fn-uc--UC-AUTO-02) [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-03 | Add condition to automation rule |  | User with account write and workspace write access chooses "Add condition" on Rule editor | [Open](fn-uc--UC-AUTO-03) [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-13 | Preview automation rule from rule editor | The system reads Automation schedule. | User with account write and workspace read access chooses "Preview" on Rule editor | below [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-14 | Create blank task | The system reads Automation schedule. | User with account write and workspace read access chooses "Blank task" on Scheduled tasks workspace | below [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-16 | Run history | The system verifies response. | User with account write and workspace write access chooses "Run history" on Automation settings | below [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-17 | Run history | The system verifies response. | User with account write and workspace write access chooses "Run history" on Scheduled tasks workspace | below [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-19 | View/Search Automation |  | User with workspace read access starts "View/Search Automation" on Automation settings | below [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUTO-20 | get capabilities |  | User with workspace read access starts "get capabilities" on Rule editor | below [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUTO-22 | View/Search Automation |  | User with workspace read access chooses "Export as Markdown" on Task schedule line | below [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUTO-21 | View/Search Automation |  | User with workspace read access chooses "Open thread" on Scheduled tasks workspace | below [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |

### UC-AUTO-15: Read the workspace brief schedule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-15 | The system checks that the request does not break this rule: Instance operator identity is required. | User with workspace observer read access | GET /api/v1/briefs/schedule | inferred [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Read the workspace brief schedule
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
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 7 more exceptions: see table
```

[dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:901-901](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L901-L901)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/briefs/schedule. [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)
2. The system validates the hour against its value limit and checks the timezone against its length limits and custom check, requiring a valid IANA timezone. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks that the request is well formed. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
5. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
6. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E10 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E11 | If Time zone is invalid, the system shows "Timezone must be a valid IANA timezone". [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51) | Timezone must be a valid IANA timezone |  | [BR-GEN-635](fn-rules--cap-gen) |


#### Business Rules

[BR-AUTO-07](fn-rules--cap-10e20e47), [BR-AUTO-17](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-637](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680) [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900)



### UC-AUTO-08: Retrieve an MCP connection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-08 | The system checks that the request does not break this rule: MCP connection not found. | External client | GET /api/v1/mcp/connections/{connection_id} | inferred [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Retrieve an MCP connection
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1->>s1: checks workspace owner user id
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
  Note over s1: 13 more exceptions: see table
```

[tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)

#### Main Flow

1. An external client requests the details of one MCP connection by its connection identifier. [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)
2. The system checks that the connection identifier and the terms version match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system processes the retrieval request. [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
6. The system checks that the request does not break this rule: MCP connection not found. [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165)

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
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E16 | Rejected with "MCP connection not found" when the MCP connection is not found [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) [tools/mcp_management_routes.py:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L164) | 404: MCP connection not found |  | [BR-GEN-3371](fn-rules--cap-gen) |
| E17 | Rejected with "MCP connection not found" (condition: test get connection select carries workspace and owner raises McpNotFound) [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165) | MCP connection not found |  | [BR-AUTO-45](fn-rules--cap-10e20e47) |


#### Business Rules

[BR-AUT-209](fn-rules--cap-5fb87755), [BR-AUTO-45](fn-rules--cap-10e20e47), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3371](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-4435](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) [tools/mcp_management_routes.py:164-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L164-L165)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657)



### UC-AUTO-07: Run MCP connection draft check

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-07 | Verify that an MCP connection's draft configuration can be checked for an authorized workspace without being changed during the check. | External client | POST /api/v1/mcp/connections/{connection_id}/draft-check | inferred [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |

> Note: +27 more in the rule catalogue [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
> Note: flow may be incomplete [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Run MCP connection draft check
  s1->>s1: validates the request
  s1->>s1: checks workspace id
  s1->>s1: checks workspace owner user id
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

[tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

#### Main Flow

1. An external client submits a draft-check request for an MCP connection. [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
2. The system validates the request inputs against the required formats and limits, including ID format, name length, due time, and entity count. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [tools/mcp_schemas.py:284-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L284-L284)
3. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
5. The system calculates the draft check result. [tools/mcp_stdio.py:518-522](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L518-L522)
6. The system checks that the request does not break this rule: MCP connection changed during draft check. [tools/mcp_management_routes.py:273-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L273-L276)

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
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "MCP draft check did not complete". [tools/mcp_client.py:222-223](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L222-L223)  | 503: MCP draft check did not complete |  | [BR-AUTO-38](fn-rules--cap-10e20e47), [BR-AUTO-34](fn-rules--cap-10e20e47) |
| E16 | If the condition is not met, the system shows "MCP transport is unavailable". [tools/mcp_client.py:224-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L224-L227)  | 503: MCP transport is unavailable |  | [BR-AUTO-40](fn-rules--cap-10e20e47), [BR-AUTO-39](fn-rules--cap-10e20e47), [BR-AUTO-35](fn-rules--cap-10e20e47), [BR-AUTO-71](fn-rules--cap-10e20e47) |
| E17 | Rejected with "Unauthenticated MCP connection unexpectedly supplied a credential" when the connection's authentication method is 'none' and a bearer token is supplied [tools/mcp_client.py:109-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_client.py#L109-L112) | Unauthenticated MCP connection unexpectedly supplied a credential |  | [BR-AUTO-36](fn-rules--cap-10e20e47) |
| E18 | Rejected with "MCP operation deadline expired" when the remaining time before the shared operation deadline is zero or less [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93) | MCP operation deadline expired |  | [BR-GEN-3264](fn-rules--cap-gen) |
| E19 | Rejected with "MCP stdio requires POSIX" when the platform is not POSIX [tools/mcp_stdio.py:821-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L821-L822) | MCP stdio requires POSIX |  | [BR-AUTO-64](fn-rules--cap-10e20e47) |
| E20 | Rejected with "MCP stdio requires default selector loop and non-root service identity" (condition: type(loop) is not asyncio.SelectorEventLoop or os.geteuid() == 0) [tools/mcp_stdio.py:827-830](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L827-L830) | MCP stdio requires default selector loop and non-root service identity |  | [BR-AUTO-80](fn-rules--cap-10e20e47) |
| E21 | Rejected with "MCP stdio profile or reviewed hash is invalid" when the profile ID is not a string or fails the allowed ID pattern, the profile is not enabled, the platform is not posix, the operation kind is not ordinary or discovery, the runtime kind is not native, python or node, the profile hash is not a 64-character lowercase hex string, or the reviewed hash differs from the profile hash [tools/mcp_stdio.py:376-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L376-L387) | MCP stdio profile or reviewed hash is invalid |  | [BR-AUTO-62](fn-rules--cap-10e20e47) |
| E22 | Rejected with "MCP stdio arguments exceed reviewed bounds" when the argument list has fewer than 1 or more than 32 entries, any entry is empty, not text, longer than 2048 characters or contains a null character, or the combined length of all entries exceeds 16 * 1024 characters [tools/mcp_stdio.py:388-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L388-L393) | MCP stdio arguments exceed reviewed bounds |  | [BR-AUTO-29](fn-rules--cap-10e20e47) |
| E23 | Rejected with "MCP stdio environment exceeds exact allowlist" when the MCP stdio environment has more than 32 variables, or any variable name is outside LANG, LC_ALL or TZ, or any value is not text, or any name is longer than 128 characters, or any value is longer than 2048 characters, or any name or value contains a null character, or the combined length of all names and values exceeds 16 * 1024 [tools/mcp_stdio.py:394-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L394-L407) | MCP stdio environment exceeds exact allowlist |  | [BR-AUTO-52](fn-rules--cap-10e20e47) |
| E24 | Rejected with "MCP stdio artifact manifest is invalid" when the artifact count is outside 1 to 32 [tools/mcp_stdio.py:408-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L408-L409) | MCP stdio artifact manifest is invalid |  | [BR-AUTO-24](fn-rules--cap-10e20e47) |
| E25 | Rejected with "MCP stdio launch paths must be strings" when not all of the immutable root, working directory and executable paths are text values [tools/mcp_stdio.py:423-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L423-L426) | MCP stdio launch paths must be strings |  | [BR-AUTO-25](fn-rules--cap-10e20e47) |


#### Business Rules

[BR-AUTO-24](fn-rules--cap-10e20e47), [BR-AUTO-25](fn-rules--cap-10e20e47), [BR-AUTO-26](fn-rules--cap-10e20e47), [BR-AUTO-27](fn-rules--cap-10e20e47), [BR-AUTO-28](fn-rules--cap-10e20e47), [BR-AUTO-29](fn-rules--cap-10e20e47), [BR-AUTO-31](fn-rules--cap-10e20e47), [BR-AUTO-32](fn-rules--cap-10e20e47), [BR-AUTO-33](fn-rules--cap-10e20e47), [BR-AUTO-34](fn-rules--cap-10e20e47), [BR-AUTO-35](fn-rules--cap-10e20e47), [BR-AUTO-36](fn-rules--cap-10e20e47), [BR-AUTO-37](fn-rules--cap-10e20e47), [BR-AUTO-38](fn-rules--cap-10e20e47), [BR-AUTO-39](fn-rules--cap-10e20e47), [BR-AUTO-40](fn-rules--cap-10e20e47), [BR-AUTO-41](fn-rules--cap-10e20e47), [BR-AUTO-42](fn-rules--cap-10e20e47), [BR-AUTO-44](fn-rules--cap-10e20e47), [BR-AUTO-52](fn-rules--cap-10e20e47), [BR-AUTO-53](fn-rules--cap-10e20e47), [BR-AUTO-55](fn-rules--cap-10e20e47), [BR-AUTO-59](fn-rules--cap-10e20e47), [BR-AUTO-60](fn-rules--cap-10e20e47), [BR-AUTO-61](fn-rules--cap-10e20e47), [BR-AUTO-62](fn-rules--cap-10e20e47), [BR-AUTO-64](fn-rules--cap-10e20e47), [BR-AUTO-67](fn-rules--cap-10e20e47), [BR-AUTO-68](fn-rules--cap-10e20e47), [BR-AUTO-69](fn-rules--cap-10e20e47), [BR-AUTO-70](fn-rules--cap-10e20e47), [BR-AUTO-71](fn-rules--cap-10e20e47), [BR-AUTO-73](fn-rules--cap-10e20e47), [BR-AUTO-77](fn-rules--cap-10e20e47), [BR-AUTO-78](fn-rules--cap-10e20e47), [BR-AUTO-79](fn-rules--cap-10e20e47), [BR-AUTO-80](fn-rules--cap-10e20e47), [BR-AUTO-81](fn-rules--cap-10e20e47), [BR-AUTO-87](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-159](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3264](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-406](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-719](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-MCP-07](fn-rules--cap-a5615052), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1) [tools/mcp_stdio.py:408-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L408-L409) [tools/mcp_stdio.py:423-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L423-L426)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)

#### Open Questions

- +27 more in the rule catalogue [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)
- flow may be incomplete [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-18: PUT /api/v1/briefs/schedule BriefScheduleRow

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-18 | The system creates/updates BriefScheduleRow. | User with workspace write access | PUT /api/v1/briefs/schedule | inferred [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |

- Side effects (conditional): replay head, ReplayRecord [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  participant d1 as Data BriefScheduleRow
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>s1: PUT /api/v1/briefs/schedule BriefSchedu…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 20 more exceptions: see table
```

[dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:929-929](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L929-L929)

#### Main Flow

1. User with workspace write access calls PUT /api/v1/briefs/schedule. [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)
2. The system checks the entered data (Hour has a value limit; timezone must be a valid IANA timezone; Timezone must be at most 64 characters long; Timezone must be a valid IANA timezone; Timezone must be at most 100 characters long; Timezone must be at least 1 characters long; Timezone must pass its custom check; timezone must be a valid IANA zone). [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125)
3. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required; Replay batch exceeds its event limit. [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/daily_schemas.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L131-L131)
4. The system creates/updates BriefScheduleRow. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
5. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E10 | Rejected with "Admin workspace access is read-only" when the workspace is locked and the caller holds admin read-only access to it [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E11 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E12 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E14 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E17 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E18 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E19 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E20 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |
| E21 | Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the replay event byte limit in UTF-8 bytes [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) | Replay event exceeds its byte limit |  | [BR-GEN-2050](fn-rules--cap-gen) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E23 | If the condition is not met, the system shows "Realtime replay storage unavailable". [realtime/service.py:566-567](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L566-L567)  | 503: Realtime replay storage unavailable |  | [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen) |
| E24 | If Time zone is invalid, the system shows "Timezone must be a valid IANA timezone". [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [settings/schemas.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L51-L51) | Timezone must be a valid IANA timezone |  | [BR-GEN-635](fn-rules--cap-gen) |


#### Postconditions

- The system creates/updates BriefScheduleRow. [dashboard/briefs.py:1345-1345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1345-L1345) [dashboard/briefs.py:1346-1351](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1346-L1351)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-AUTO-07](fn-rules--cap-10e20e47), [BR-AUTO-17](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-637](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680) [dashboard/daily_schemas.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L127-L127) [dashboard/models.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L408-L408)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926)



### UC-AUTO-13: Preview automation rule from rule editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-13 | The system reads Automation schedule. | User with account write and workspace read access | User with account write and workspace read access chooses "Preview" on Rule editor | inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |

> Note: flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace r…
  participant u1 as UI Rule editor
  participant s1 as System
  participant d1 as Data AutomationSchedule
  a1->>u1: Preview
  u1->>s1: Preview automation rule from rule editor
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks automation id, definition
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: provide exactly one of automation_id or…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 18 more exceptions: see table
```

[automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/routes.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L469-L469) [automations/routes.py:470-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L470-L470)

#### Main Flow

1. A user with account write and workspace read access chooses Preview in the Rule editor. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that exactly one of an automation or a rule definition is provided and rejects the request otherwise. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system checks the request. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
6. The system reads the Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "provide exactly one of automation_id or definition" when neither or both of a stored rule identifier and an inline definition are supplied [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402) | provide exactly one of automation_id or definition |  | [BR-AUTO-23](fn-rules--cap-10e20e47) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E14 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | Rejected with "invariant violated: request.automation_id must not be None" when the automation ID is missing [automations/public.py:829-830](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L829-L830) | invariant violated: request.automation_id must not be None |  | [BR-AUTO-72](fn-rules--cap-10e20e47) |
| E18 | Rejected when no non-deleted automation owned by the requesting owner matches the requested automation [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) | automation missing |  | [BR-AUTO-46](fn-rules--cap-10e20e47) |
| E19 | Rejected with "invariant violated: snapshot must not be None" when the replacement snapshot is None [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311) | invariant violated: snapshot must not be None |  | [BR-AUTO-74](fn-rules--cap-10e20e47) |
| E20 | Rejected with "cron must have five fields" when the cron expression does not have exactly five fields [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86) | cron must have five fields |  | [BR-AUTO-56](fn-rules--cap-10e20e47) |
| E21 | Rejected with "sample field '{key}' is not a valid {trigger_type} field" when a sample field is not declared for the trigger type or its value does not match the declared field type [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76) | sample field '{key}' is not a valid {trigger_type} field |  | [BR-REP-122](fn-rules--cap-323e93ee) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |


#### Business Rules

[BR-AUTO-01](fn-rules--cap-10e20e47), [BR-AUTO-02](fn-rules--cap-10e20e47), [BR-AUTO-15](fn-rules--cap-10e20e47), [BR-AUTO-23](fn-rules--cap-10e20e47), [BR-AUTO-46](fn-rules--cap-10e20e47), [BR-AUTO-56](fn-rules--cap-10e20e47), [BR-AUTO-72](fn-rules--cap-10e20e47), [BR-AUTO-74](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-122](fn-rules--cap-323e93ee), [BR-REP-33](fn-rules--cap-323e93ee) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-14: Create blank task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-14 | The system reads Automation schedule. | User with account write and workspace read access | User with account write and workspace read access chooses "Blank task" on Scheduled tasks workspace | inferred [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |

> Note: flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace r…
  participant u1 as UI Scheduled tasks workspace
  participant s1 as System
  participant d1 as Data AutomationSchedule
  a1->>u1: Blank task
  u1->>s1: Create blank task
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks automation id, definition
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: provide exactly one of automation_id or…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 18 more exceptions: see table
```

[automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Preconditions

- Requires account write, workspace read. [automations/routes.py:469-469](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L469-L469) [automations/routes.py:470-470](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L470-L470)

#### Main Flow

1. The user with account write and workspace read access chooses Blank task in the Scheduled tasks workspace. [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system confirms that exactly one of an automation reference or an automation definition is provided and rejects the request otherwise. [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402)
5. The system validates the incoming request before processing it. [automations/schemas.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L396-L396) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
6. The system reads the Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "provide exactly one of automation_id or definition" when neither or both of a stored rule identifier and an inline definition are supplied [automations/schemas.py:401-402](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L401-L402) | provide exactly one of automation_id or definition |  | [BR-AUTO-23](fn-rules--cap-10e20e47) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E8 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E9 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E11 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E13 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E14 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | Rejected with "invariant violated: request.automation_id must not be None" when the automation ID is missing [automations/public.py:829-830](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L829-L830) | invariant violated: request.automation_id must not be None |  | [BR-AUTO-72](fn-rules--cap-10e20e47) |
| E18 | Rejected when no non-deleted automation owned by the requesting owner matches the requested automation [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) | automation missing |  | [BR-AUTO-46](fn-rules--cap-10e20e47) |
| E19 | Rejected with "invariant violated: snapshot must not be None" when the replacement snapshot is None [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311) | invariant violated: snapshot must not be None |  | [BR-AUTO-74](fn-rules--cap-10e20e47) |
| E20 | Rejected with "cron must have five fields" when the cron expression does not have exactly five fields [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86) | cron must have five fields |  | [BR-AUTO-56](fn-rules--cap-10e20e47) |
| E21 | Rejected with "sample field '{key}' is not a valid {trigger_type} field" when a sample field is not declared for the trigger type or its value does not match the declared field type [automations/conditions.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/conditions.py#L75-L76) | sample field '{key}' is not a valid {trigger_type} field |  | [BR-REP-122](fn-rules--cap-323e93ee) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |


#### Business Rules

[BR-AUTO-01](fn-rules--cap-10e20e47), [BR-AUTO-02](fn-rules--cap-10e20e47), [BR-AUTO-15](fn-rules--cap-10e20e47), [BR-AUTO-23](fn-rules--cap-10e20e47), [BR-AUTO-46](fn-rules--cap-10e20e47), [BR-AUTO-56](fn-rules--cap-10e20e47), [BR-AUTO-72](fn-rules--cap-10e20e47), [BR-AUTO-74](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-122](fn-rules--cap-323e93ee), [BR-REP-33](fn-rules--cap-323e93ee) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)

#### Open Questions

- flow may be incomplete [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199)


> Coverage: the analysed code path for this use case is incomplete.


### UC-AUTO-16: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-16 | The system verifies response. | User with account write and workspace write access | User with account write and workspace write access chooses "Run history" on Automation settings | inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Automation settings
  participant s1 as System
  a1->>u1: Run history
  u1->>s1: Run history
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:578-578](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L578-L578) [automations/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L579-L579)

#### Main Flow

1. User with account write and workspace write access opens Automation settings and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and rejects the request if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUTO-17: Run history

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-17 | The system verifies response. | User with account write and workspace write access | User with account write and workspace write access chooses "Run history" on Scheduled tasks workspace | inferred [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Scheduled tasks workspace
  participant s1 as System
  a1->>u1: Run history
  u1->>s1: Run history
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:578-578](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L578-L578) [automations/routes.py:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L579-L579)

#### Main Flow

1. User with account write and workspace write access opens Scheduled tasks workspace and chooses "Run history". [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was unsuccessful and, if so, rejects the request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204)



### UC-AUTO-19: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-19 | not stated | User with workspace read access | User with workspace read access starts "View/Search Automation" on Automation settings | inferred [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Automation settings
  participant s1 as System
  participant d1 as Data AutomationSchedule
  a1->>u1: View/Search Automation
  u1->>s1: View/Search Automation
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 17 more exceptions: see table
```

[automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:135-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L135-L135) [automations/routes.py:136-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L136-L136)

#### Main Flow

1. User with workspace read access starts "View/Search Automation" on Automation settings. [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "invariant violated: snapshot must not be None". [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311) | invariant violated: snapshot must not be None |  | [BR-AUTO-74](fn-rules--cap-10e20e47) |
| E17 | If the condition is not met, the system shows "cron must have five fields". [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86) | cron must have five fields |  | [BR-AUTO-56](fn-rules--cap-10e20e47) |
| E18 | If the condition is not met, the system shows "invalid cron step". [automations/scheduler.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L55-L56) | invalid cron step |  | [BR-AUTO-22](fn-rules--cap-10e20e47) |
| E19 | If the condition is not met, the system shows "cron step must be at least 1". [automations/scheduler.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L58-L59) | cron step must be at least 1 |  | [BR-AUTO-76](fn-rules--cap-10e20e47) |
| E20 | If the condition is not met, the system shows "cron value out of range". [automations/scheduler.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L72-L73) | cron value out of range |  | [BR-AUTO-58](fn-rules--cap-10e20e47) |
| E21 | If the condition is not met, the system shows "invalid cron range". (only when `"-" in rng`) [automations/scheduler.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L64-L65) | invalid cron range |  | [BR-AUTO-57](fn-rules--cap-10e20e47) |


#### Business Rules

[BR-AUTO-20](fn-rules--cap-10e20e47), [BR-AUTO-22](fn-rules--cap-10e20e47), [BR-AUTO-56](fn-rules--cap-10e20e47), [BR-AUTO-57](fn-rules--cap-10e20e47), [BR-AUTO-58](fn-rules--cap-10e20e47), [BR-AUTO-74](fn-rules--cap-10e20e47), [BR-AUTO-76](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [automations/routes.py:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L139-L139) [automations/scheduler.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L55-L56)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139)



### UC-AUTO-20: get capabilities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-20 | not stated | User with workspace read access | User with workspace read access starts "get capabilities" on Rule editor | inferred [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Rule editor
  participant s1 as System
  a1->>u1: get capabilities
  u1->>s1: get capabilities
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 17 more exceptions: see table
```

[automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L179-L179) [automations/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L180-L180)

#### Main Flow

1. User with workspace read access starts "get capabilities" on Rule editor. [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "WEBHOOK_PROFILES must contain at most 32 aliases". [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45) | WEBHOOK_PROFILES must contain at most 32 aliases |  | [BR-GEN-2748](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "WEBHOOK_PROFILES contains an invalid alias". [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70) | WEBHOOK_PROFILES contains an invalid alias |  | [BR-GEN-978](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "MCP endpoint URL is invalid". [core/mcp_endpoint.py:17-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L17-L18) | MCP endpoint URL is invalid |  | [BR-OTH-192](fn-rules--cap-d0941e68) |
| E14 | If the condition is not met, the system shows "MCP endpoint URL must use HTTP or HTTPS". [core/mcp_endpoint.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L22-L23) | MCP endpoint URL must use HTTP or HTTPS |  | [BR-OTH-277](fn-rules--cap-d0941e68) |
| E15 | If the condition is not met, the system shows "MCP endpoint URL has an empty port". [core/mcp_endpoint.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L24-L25) | MCP endpoint URL has an empty port |  | [BR-OTH-231](fn-rules--cap-d0941e68) |
| E16 | If the condition is not met, the system shows "MCP endpoint URL must not contain credentials, query, or fragment". [core/mcp_endpoint.py:26-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L26-L34) | MCP endpoint URL must not contain credentials, query, or fragment |  | [BR-OTH-236](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the system shows "Scoped IP destinations are not supported". [core/mcp_endpoint.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L35-L36) | Scoped IP destinations are not supported |  | [BR-OTH-45](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the system shows "MCP endpoint port must be between 1 and 65535". [core/mcp_endpoint.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L40-L41) | MCP endpoint port must be between 1 and 65535 |  | [BR-OTH-249](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the system shows "MCP endpoint hostname is invalid". [core/mcp_endpoint.py:51-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L51-L55) | MCP endpoint hostname is invalid |  | [BR-OTH-119](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the system shows "MCP endpoint hostname is invalid". [core/mcp_endpoint.py:56-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/mcp_endpoint.py#L56-L57) | MCP endpoint hostname is invalid |  | [BR-OTH-161](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the system shows "Webhook CIDRs must be bounded private or loopback networks". [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86) | Webhook CIDRs must be bounded private or loopback networks |  | [BR-GEN-2224](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-20](fn-rules--cap-gen), [BR-GEN-2224](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2748](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-978](fn-rules--cap-gen), [BR-OTH-119](fn-rules--cap-d0941e68), [BR-OTH-161](fn-rules--cap-d0941e68), [BR-OTH-192](fn-rules--cap-d0941e68), [BR-OTH-231](fn-rules--cap-d0941e68), [BR-OTH-236](fn-rules--cap-d0941e68), [BR-OTH-249](fn-rules--cap-d0941e68), [BR-OTH-277](fn-rules--cap-d0941e68), [BR-OTH-45](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) [relationships/_common.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/_common.py#L50-L51)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149)



### UC-AUTO-22: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-22 | not stated | User with workspace read access | User with workspace read access chooses "Export as Markdown" on Task schedule line | inferred [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Task schedule line
  participant s1 as System
  participant d1 as Data AutomationSchedule
  a1->>u1: Export as Markdown
  u1->>s1: View/Search Automation
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 18 more exceptions: see table
```

[automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:485-485](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L485-L485) [automations/routes.py:486-486](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L486-L486)

#### Main Flow

1. User with workspace read access opens Task schedule line and chooses "Export as Markdown". [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the request is rejected (automation missing). [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) | automation missing |  | [BR-AUTO-46](fn-rules--cap-10e20e47) |
| E17 | If the condition is not met, the system shows "invariant violated: snapshot must not be None". [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311) | invariant violated: snapshot must not be None |  | [BR-AUTO-74](fn-rules--cap-10e20e47) |
| E18 | If the condition is not met, the system shows "cron must have five fields". [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86) | cron must have five fields |  | [BR-AUTO-56](fn-rules--cap-10e20e47) |
| E19 | If the condition is not met, the system shows "invalid cron step". [automations/scheduler.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L55-L56) | invalid cron step |  | [BR-AUTO-22](fn-rules--cap-10e20e47) |
| E20 | If the condition is not met, the system shows "cron step must be at least 1". [automations/scheduler.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L58-L59) | cron step must be at least 1 |  | [BR-AUTO-76](fn-rules--cap-10e20e47) |
| E21 | If the condition is not met, the system shows "cron value out of range". [automations/scheduler.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L72-L73) | cron value out of range |  | [BR-AUTO-58](fn-rules--cap-10e20e47) |
| E22 | If the condition is not met, the system shows "invalid cron range". (only when `"-" in rng`) [automations/scheduler.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L64-L65) | invalid cron range |  | [BR-AUTO-57](fn-rules--cap-10e20e47) |


#### Business Rules

[BR-AUTO-22](fn-rules--cap-10e20e47), [BR-AUTO-46](fn-rules--cap-10e20e47), [BR-AUTO-56](fn-rules--cap-10e20e47), [BR-AUTO-57](fn-rules--cap-10e20e47), [BR-AUTO-58](fn-rules--cap-10e20e47), [BR-AUTO-74](fn-rules--cap-10e20e47), [BR-AUTO-76](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [automations/scheduler.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L55-L56) [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144)



### UC-AUTO-21: View/Search Automation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTO-21 | not stated | User with workspace read access | User with workspace read access chooses "Open thread" on Scheduled tasks workspace | inferred [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Scheduled tasks workspace
  participant s1 as System
  a1->>u1: Open thread
  u1->>s1: View/Search Automation
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  Note over s1: 12 more exceptions: see table
```

[automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)

#### Preconditions

- Requires account, workspace read. [automations/routes.py:557-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L557-L557) [automations/routes.py:558-558](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L558-L558)

#### Main Flow

1. User with workspace read access opens Scheduled tasks workspace and chooses "['Open thread', 'Run history']". [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the request is rejected (automation missing). [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) | automation missing |  | [BR-AUTO-46](fn-rules--cap-10e20e47) |


#### Business Rules

[BR-AUTO-46](fn-rules--cap-10e20e47), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-321](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

#### Test Scenarios

- [Test Scenarios: Scheduled Automation and Task Management](fn-tests--cap-10e20e47) [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213)



## Screens

| Screen | Route |
|---|---|
| Automation settings [automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252) | — |
| Brief task editor [automations/brief-task-editor.tsx:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L316-L319) | — |
| Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) | — |
| Scheduled tasks workspace [automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507) | — |
| Task schedule line  | — |

### Rule editor

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Rule editor</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">This is an owner-created alias. The token is separate from your owner sign-in.</div><div style="font-size:12px;opacity:.7">Minimum interval is two minutes, five when an agent runs. Source sync schedules are edited in Data sources.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Rule name *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Rule name must be at least 1 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Minutes before due</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Days before deadline</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Webhook alias</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Call webhook action alias must match the required format</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Cron expression (5 fields)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Timezone</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Agent profile</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Add condition</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Preview</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Issue / rotate inbound token</span><span style="font-size:11px;opacity:.7">+4 more</span></div></div></div>

[automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) [automations/rule-editor.tsx:200-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L200-L203)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Rule name * | text | BR-AUTO-14 | — |
| Minutes before due | number | — | — |
| Days before deadline | number | — | — |
| Webhook alias | text | BR-GEN-20 | — |
| Cron expression (5 fields) | text | — | — |
| Timezone | text | — | — |
| Agent profile | select | — | — |
| Add condition | button (primary) | `Object.keys(fields).length === 0 \|\| draft.conditions.length >= 20` | [UC-AUTO-03](fn-uc--UC-AUTO-03) |
| Retry | button | — | — |
| Preview | button | `dry.isPending \|\| defined.errors.length > 0` | UC-AUTO-13 |
| Save rule | button | — | — |
| Cancel | button | — | — |
| Issue / rotate inbound token | button | `!draft.trigger.hook \|\| rotateWebhookCredential.isPending \|\| revokeInboundCredential.isPending` | UC-MCP-03 |
| Revoke inbound token | button | — | UC-MCP-06 |
| Move up | button | `index !== 0` | — |
| Move down | button | `index !== draft.actions.length - 1` | [UC-AUTO-12](fn-uc--UC-AUTO-12) |
| Remove | button | — | — |

### Scheduled tasks workspace

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Scheduled tasks workspace</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">No scheduled tasks yet</div><div style="font-weight:700;margin:4px 0">Scheduled tasks</div><div style="font-weight:700;margin:4px 0">Start from a template</div><div style="font-size:12px;opacity:.7">A morning summary of stories, markets, weather and your agenda, posted to a chat thread.</div><div style="font-size:12px;opacity:.7">Recurring jobs that run on a schedule and post their result into a chat thread.</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Set up</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Convert existing brief rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Run now</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Run history</span><span style="font-size:11px;opacity:.7">+4 more</span></div></div></div>

[automations/scheduled-tasks.tsx:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L507-L507) [automations/scheduled-tasks.tsx:222-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/scheduled-tasks.tsx#L222-L222)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Delete | button (primary) | — | [UC-AUTO-06](fn-uc--UC-AUTO-06) |
| Set up | button | `!blocked` | — |
| Convert existing brief rule | button | — | — |
| Run now | button | — | — |
| Edit | button | — | — |
| Run history | button | — | UC-AUTO-17 |
| Open thread | button | — | — |
| Retry | button | — | — |
| From a template | button | — | — |
| Blank task | button | — | UC-MCP-04 |

### Brief task editor

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Brief task editor</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Recurring jobs that run on a schedule and post their result into a chat thread.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Model</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Sections</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Extra instruction</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Time</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Days</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Convert existing rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span></div></div></div>

[automations/brief-task-editor.tsx:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L316-L319) [automations/brief-task-editor.tsx:120-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/brief-task-editor.tsx#L120-L121)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Model | select | — | — |
| Sections | checkbox | — | — |
| Extra instruction | textarea | — | — |
| Time | text | — | — |
| Days | select | — | — |
| Save | button (primary) | — | [UC-AUTO-09](fn-uc--UC-AUTO-09) |
| Convert existing rule | button | — | — |
| Cancel | button | — | — |

### Automation settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Automation settings</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Automation rules</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Edit</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Run now</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Run history</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="font-size:11px;opacity:.7">+1 more</span></div></div></div>

[automations/rule-list.tsx:150-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L150-L252) [automations/rule-list.tsx:59-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-list.tsx#L59-L61)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Edit | button (primary) | — | [UC-AUTO-11](fn-uc--UC-AUTO-11) |
| Run now | button | `!rule.enabled \|\| runPending` | — |
| Run history | button | — | UC-AUTO-16 |
| Delete | button | — | [UC-AUTO-05](fn-uc--UC-AUTO-05) |
| Cancel | button | — | — |
| Retry | button | — | — |
| New rule | button | — | — |

## Data

```mermaid
erDiagram
  e1["Automation"] {
    UUID workspace_id
    UUID id
    int owner_id
    str name
    bool enabled
    int revision
    datetime created_at
    datetime updated_at
  }
  e2["AutomationRevision"] {
    UUID id
    UUID automation_id
    int revision
    str name
    bool enabled
    dictstr trigger
    listdictstr conditions
    listdictstr actions
  }
  e3["AutomationSchedule"] {
    UUID automation_id
    int revision
    str cron
    str timezone
    datetime next_slot
    datetime last_slot
    str misfire_policy
  }
  e4["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e2 }o--|| e1 : "automation"
  %% {
  e3 }o--|| e1 : "automation"
  %% {
```

[automations/models.py:28-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L28-L73) [automations/models.py:76-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L76-L97)

## Rules

The business rules of this feature are listed in [Business Rules: Scheduled Automation and Task Management](fn-rules--cap-10e20e47): 83 validation, 3 state, 8 calculation [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-8 | Which business capability do the labels of cap-10e20e47 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTO-15 | `read_brief_schedule` [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) |
| UC-AUTO-08 | `get_connection_route` [tools/mcp_management_routes.py:657-657](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L657-L657) |
| UC-AUTO-01 | `cancel_browser_job_route` [tools/routes.py:229-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L229-L230) |
| UC-AUTO-07 | `draft_check_route` [tools/mcp_management_routes.py:659-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L659-L661) |
| UC-AUTO-18 | `save_brief_schedule` [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) |
| UC-AUTO-04 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-05 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-06 | `deleteAutomation` [automations/api.ts:191-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L191-L191) |
| UC-AUTO-09 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-10 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-11 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-12 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| UC-AUTO-02 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-03 | `createAutomation` [automations/api.ts:164-164](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L164-L164) |
| UC-AUTO-13 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-14 | `previewAutomation` [automations/api.ts:199-199](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L199-L199) |
| UC-AUTO-16 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-17 | `runAutomation` [automations/api.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L204-L204) |
| UC-AUTO-19 | — [automations/api.ts:139-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L139-L139) |
| UC-AUTO-20 | — [automations/api.ts:149-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L149-L149) |
| UC-AUTO-22 | — [automations/api.ts:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L144-L144) |
| UC-AUTO-21 | — [automations/api.ts:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L227-L227) [automations/api.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L213-L213) |
