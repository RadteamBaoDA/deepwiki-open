# Automations and specialist agent orchestration

## What It Is For

Automations and specialist agent orchestration let owners set up bounded helpers that run work on their behalf within a workspace. Owners configure agent profiles with firm limits, such as a maximum of 32 allowed tools per profile.

```mermaid
flowchart LR
  u1["Revoke inbound token AutomationWebhookC…"]
  a1("User with account write and workspace w…")
  e1[("AutomationWebhookCredential")]
  e2[("ReplayHead , ReplayRecord")]
  u2["Delete scheduled task"]
  u3["Update agent profile"]
  a2("User with account write and default wor…")
  e3[("AgentProfileRevision")]
  e4[("AgentProfile")]
  e5[("ModuleLifecycleRecord , Source")]
  u4["Cancel agent run"]
  u5["Issue or rotate inbound token"]
  e6[("AutomationWebhookCredential")]
  u6["Blank task AutomationWebhookCredential"]
  u7["create mcp inbound client McpInboundCli…"]
  a3("Visitor")
  e7[("McpInboundClient")]
  u8["revoke mcp inbound client McpInboundCli…"]
  a4("User not determined")
  u9["rotate mcp inbound client McpInboundCli…"]
  e8[("McpInboundClient")]
  u10["View / search Settings mcp page"]
  a5("User with workspace read access")
  e9[("ModuleLifecycleRecord")]
  a1 --> u1
  u1 -->|"U"| e1
  u1 -->|"U"| e2
  a1 --> u2
  u2 -->|"U"| e1
  u2 -->|"U"| e2
  a2 --> u3
  u3 -.->|"R"| e3
  u3 -->|"U"| e4
  u3 -.->|"R"| e5
  u3 -->|"U"| e2
  a2 --> u4
  a1 --> u5
  u5 -->|"U"| e6
  u5 -->|"U"| e2
  a1 --> u6
  u6 -->|"U"| e6
  u6 -->|"U"| e2
  a3 --> u7
  u7 -->|"C"| e7
  u7 -->|"U"| e2
  a4 --> u8
  u8 -->|"U"| e7
  u8 -->|"U"| e2
  a4 --> u9
  u9 -->|"U"| e8
  u9 -->|"U"| e2
  a5 --> u10
  u10 -.->|"R"| e7
  u10 -.->|"R"| e9
```

[automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

## Who Uses It

- External client
- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-MCP-06 | Revoke inbound token AutomationWebhookCredential | The system updates AutomationWebhookCredential. | User with account write and workspace write access chooses "Revoke inbound token" on Rule editor | below [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-07 | Delete scheduled task | The system updates AutomationWebhookCredential. | User with account write and workspace write access chooses "Delete" on Scheduled tasks workspace | below [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-09 | Update agent profile | The system creates/updates Agent Profile. | User with account write and default workspace write access chooses "Save profile" on Agent settings workspace | [Open](fn-uc--UC-MCP-09) [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MCP-01 | Cancel agent run | The system verifies response. | User with account write and default workspace write access chooses "Discard changes" on Agent settings workspace | below [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MCP-03 | Issue or rotate inbound token |  | User with account write and workspace write access chooses "Issue / rotate inbound token" on Rule editor | below [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-04 | Blank task AutomationWebhookCredential | The system creates/updates AutomationWebhookCredential. | User with account write and workspace write access chooses "Blank task" on Scheduled tasks workspace | below [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-02 | create mcp inbound client mcp inbound client | The system creates mcp inbound client. | Visitor starts "create mcp inbound client mcp inbound client" on Settings mcp page | below [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) |
| UC-MCP-05 | revoke mcp inbound client mcp inbound client | The system updates mcp inbound client. | User (not determined) starts "revoke mcp inbound client mcp inbound client" on Settings mcp page | below [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) |
| UC-MCP-08 | rotate mcp inbound client mcp inbound client | The system creates/updates mcp inbound client. | User (not determined) starts "rotate mcp inbound client mcp inbound client" on Settings mcp page | below [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) |
| UC-MCP-10 | View/Search mcp inbound client |  | User with workspace read access starts "View/Search mcp inbound client" on Settings mcp page | below [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128) |

### UC-MCP-06: Revoke inbound token AutomationWebhookCredential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-06 | The system updates AutomationWebhookCredential. | User with account write and workspace write access | User with account write and workspace write access chooses "Revoke inbound token" on Rule editor | inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |

- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

> Note: +2 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Rule editor
  participant s1 as System
  participant d1 as Data AutomationWebhookCredential
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Revoke inbound token
  u1->>s1: Revoke inbound token AutomationWebhookC…
  s1->>s1: checks
  s1->>d1: updates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L248-L248) [automations/routes.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L249-L249)

#### Main Flow

1. User with account write and workspace write access opens Rule editor and chooses "Revoke inbound token". [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates AutomationWebhookCredential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E18 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E21 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E22 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E23 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E24 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |
| E25 | Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the replay event byte limit in UTF-8 bytes [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) | Replay event exceeds its byte limit |  | [BR-GEN-2050](fn-rules--cap-gen) |


#### Postconditions

- The system updates AutomationWebhookCredential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-MCP-07: Delete scheduled task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-07 | The system updates AutomationWebhookCredential. | User with account write and workspace write access | User with account write and workspace write access chooses "Delete" on Scheduled tasks workspace | inferred [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |

- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

> Note: +2 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Scheduled tasks workspace
  participant s1 as System
  participant d1 as Data AutomationWebhookCredential
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Delete
  u1->>s1: Delete scheduled task
  s1->>s1: checks
  s1->>d1: updates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L248-L248) [automations/routes.py:249-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L249-L249)

#### Main Flow

1. The User with account write and workspace write access chooses Delete on the Scheduled tasks workspace. [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)
2. The system checks the delete request before making any change. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
4. The system calculates the excess target in the final sequence, rounded down to the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E18 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E21 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E22 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E23 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E24 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |
| E25 | Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds the replay event byte limit in UTF-8 bytes [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948) | Replay event exceeds its byte limit |  | [BR-GEN-2050](fn-rules--cap-gen) |


#### Postconditions

- The system updates the automation webhook credential. [automations/routes.py:264-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L264-L264)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)

#### Open Questions

- +2 more in the rule catalogue [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159)



### UC-MCP-01: Cancel agent run

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-01 | The system verifies response. | User with account write and default workspace write access | User with account write and default workspace write access chooses "Discard changes" on Agent settings workspace | inferred [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant u1 as UI Agent settings workspace
  participant s1 as System
  a1->>u1: Discard changes
  u1->>s1: Cancel agent run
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
```

[agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)

#### Preconditions

- Requires account write, default workspace write. [agents/routes.py:256-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L256-L256) [agents/routes.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L257-L257)

#### Main Flow

1. User with account write and default workspace write access opens Agent settings workspace and chooses "Discard changes". [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. If the response indicates a failure, the system dispatches failure events and returns the error to the user instead of the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "invariant violated: unexpected type for flag" when the multi-workspace flag is not of type bool [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53) | invariant violated: unexpected type for flag |  | [BR-GEN-2521](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2521](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [memory/routes.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L50-L51) [agents/routes.py:52-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L52-L53)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89)



### UC-MCP-03: Issue or rotate inbound token

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-03 | Give an authorized user in the Rule editor a new or replacement inbound webhook token for an automation rule. | User with account write and workspace write access | User with account write and workspace write access chooses "Issue / rotate inbound token" on Rule editor | inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |

- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

> Note: +3 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Rule editor
  participant s1 as System
  participant d1 as Data AutomationWebhookCredential
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Issue / rotate inbound token
  u1->>s1: Issue or rotate inbound token
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L194-L194) [automations/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L195-L195)

#### Main Flow

1. A user with account write and workspace write access chooses to issue or rotate the inbound token in the Rule editor. [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks the request before any token change is made. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system calculates the excess items to remove, using the final sequence and rounding down. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may update or delete the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Inbound token is invalid" when the raw token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89) | Inbound token is invalid |  | [BR-GEN-2840](fn-rules--cap-gen) |
| E17 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E18 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E19 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E22 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E23 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E24 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E25 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |


#### Postconditions

- The system creates or updates the automation webhook credential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may update or delete the replay head and replay records. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-20](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2840](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-497](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Open Questions

- +3 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-MCP-04: Blank task AutomationWebhookCredential

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-04 | The system creates/updates AutomationWebhookCredential. | User with account write and workspace write access | User with account write and workspace write access chooses "Blank task" on Scheduled tasks workspace | inferred [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |

- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

> Note: +3 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

```mermaid
sequenceDiagram
  participant a1 as User with account write and workspace w…
  participant u1 as UI Scheduled tasks workspace
  participant s1 as System
  participant d1 as Data AutomationWebhookCredential
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Blank task
  u1->>s1: Blank task AutomationWebhookCredential
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Preconditions

- Requires account write, workspace write. [automations/routes.py:194-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L194-L194) [automations/routes.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L195-L195)

#### Main Flow

1. User with account write and workspace write access opens Scheduled tasks workspace and chooses "Blank task". [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates/updates AutomationWebhookCredential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Inbound token is invalid" when the raw token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89) | Inbound token is invalid |  | [BR-GEN-2840](fn-rules--cap-gen) |
| E17 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E18 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E19 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E22 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E23 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E24 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |
| E25 | Rejected with "Replay draft principal does not match admission" when any replay draft carries a principal value that differs from the admitted principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) | Replay draft principal does not match admission |  | [BR-GEN-3961](fn-rules--cap-gen) |


#### Postconditions

- The system creates/updates AutomationWebhookCredential. [automations/routes.py:224-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L224-L224) [automations/routes.py:226-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L226-L230)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-20](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2840](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-497](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)

#### Open Questions

- +3 more in the rule catalogue [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154)



### UC-MCP-02: create mcp inbound client mcp inbound client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-02 | The system creates mcp inbound client. | Visitor | Visitor starts "create mcp inbound client mcp inbound client" on Settings mcp page | inferred [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

> Note: +2 more in the rule catalogue [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpInboundClient
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: create mcp inbound client McpInboundCli…
  u1->>s1: create mcp inbound client McpInboundCli…
  s1->>s1: checks
  s1->>d1: creates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Inbound capability scope exceeds its ag…
  end
  break rejected
  s1-->>u1: Inbound capability labels must be nonem…
  end
  break rejected
  s1-->>u1: Inbound client needs unique bindings an…
  end
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

#### Main Flow

1. Visitor starts "create mcp inbound client mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)
2. The system checks that the request does not break this rule: Inbound capability scope exceeds its aggregate size limit; Inbound capability labels must be nonempty strings of at most 80 characters; Inbound client needs unique bindings and a future expiry. [tools/mcp_schemas.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L320-L321) [tools/mcp_schemas.py:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L316-L319)
3. The system creates mcp inbound client. [tools/mcp_repository.py:867-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L867-L867)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Inbound capability scope exceeds its aggregate size limit" when the combined UTF-8 byte length of the inbound client's capability labels exceeds 1_024 bytes [tools/mcp_schemas.py:320-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L320-L321) | Inbound capability scope exceeds its aggregate size limit |  | [BR-MCP-33](fn-rules--cap-a5615052) |
| E3 | Rejected with "Inbound capability labels must be nonempty strings of at most 80 characters" when any capability label is empty or longer than 80 characters [tools/mcp_schemas.py:316-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L316-L319) | Inbound capability labels must be nonempty strings of at most 80 characters |  | [BR-MCP-15](fn-rules--cap-a5615052) |
| E4 | Rejected with "Inbound client needs unique bindings and a future expiry" when the inbound client expiry is not later than the current time, or two tool bindings share the same name, version and schema fingerprint [tools/mcp_schemas.py:308-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L308-L311) | Inbound client needs unique bindings and a future expiry |  | [BR-MCP-31](fn-rules--cap-a5615052) |
| E5 | Rejected with "Inbound client expiry must include a timezone" when the inbound client expiry lacks a timezone [tools/mcp_schemas.py:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L305-L306) | Inbound client expiry must include a timezone |  | [BR-MCP-32](fn-rules--cap-a5615052) |
| E6 | Rejected with "Inbound client scopes must be unique" when the inbound client's source scopes or capability scopes contain a duplicate value [tools/mcp_schemas.py:312-315](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L312-L315) | Inbound client scopes must be unique |  | [BR-MCP-22](fn-rules--cap-a5615052) |
| E7 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E9 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E10 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E14 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E15 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E16 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E17 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E18 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E20 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E22 | If the condition is not met, the system shows "Inbound client input is invalid". [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89)  | 422: Inbound client input is invalid |  | [BR-GEN-2840](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |


#### Postconditions

- The system creates mcp inbound client. [tools/mcp_repository.py:867-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L867-L867)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2840](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-497](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-701](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MCP-02](fn-rules--cap-a5615052), [BR-MCP-05](fn-rules--cap-a5615052), [BR-MCP-07](fn-rules--cap-a5615052), [BR-MCP-08](fn-rules--cap-a5615052), [BR-MCP-09](fn-rules--cap-a5615052), [BR-MCP-10](fn-rules--cap-a5615052), [BR-MCP-11](fn-rules--cap-a5615052), [BR-MCP-12](fn-rules--cap-a5615052), [BR-MCP-15](fn-rules--cap-a5615052), [BR-MCP-22](fn-rules--cap-a5615052), [BR-MCP-31](fn-rules--cap-a5615052), [BR-MCP-32](fn-rules--cap-a5615052), [BR-MCP-33](fn-rules--cap-a5615052), [BR-MCP-41](fn-rules--cap-a5615052), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)

#### Open Questions

- +2 more in the rule catalogue [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175)



### UC-MCP-05: revoke mcp inbound client mcp inbound client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-05 | The system updates mcp inbound client. | User (not determined) | User (not determined) starts "revoke mcp inbound client mcp inbound client" on Settings mcp page | inferred [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)

> Note: +4 more in the rule catalogue [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpInboundClient
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: revoke mcp inbound client McpInboundCli…
  u1->>s1: revoke mcp inbound client McpInboundCli…
  s1->>s1: checks
  s1->>d1: updates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)

#### Main Flow

1. User (not determined) starts "revoke mcp inbound client mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)
2. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
3. The system updates mcp inbound client. [tools/mcp_repository.py:953-954](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L953-L954)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E17 | Rejected with "Inbound MCP client not found" when the inbound MCP client is not found [tools/mcp_repository.py:950-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L950-L951) [tools/mcp_management_routes.py:599-599](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L599-L599) | 404: Inbound MCP client not found |  | [BR-MCP-30](fn-rules--cap-a5615052) |
| E18 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E20 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E23 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |
| E24 | Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341) | Private replay requires a typed owner scope |  | [BR-GEN-1765](fn-rules--cap-gen) |
| E25 | Rejected with "A typed replay draft is required" when the draft is not a source changed, ingestion changed, knowledge changed or dashboard changed replay draft [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939) | A typed replay draft is required |  | [BR-GEN-2505](fn-rules--cap-gen) |


#### Postconditions

- The system updates mcp inbound client. [tools/mcp_repository.py:953-954](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L953-L954)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-701](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MCP-07](fn-rules--cap-a5615052), [BR-MCP-08](fn-rules--cap-a5615052), [BR-MCP-09](fn-rules--cap-a5615052), [BR-MCP-12](fn-rules--cap-a5615052), [BR-MCP-30](fn-rules--cap-a5615052), [BR-MCP-41](fn-rules--cap-a5615052), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)

#### Open Questions

- +4 more in the rule catalogue [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179)



### UC-MCP-08: rotate mcp inbound client mcp inbound client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-08 | The system creates/updates mcp inbound client. | User (not determined) | User (not determined) starts "rotate mcp inbound client mcp inbound client" on Settings mcp page | inferred [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) |

- Side effects (conditional): replay head, ReplayRecord [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

> Note: +7 more in the rule catalogue [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data McpInboundClient
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: rotate mcp inbound client McpInboundCli…
  u1->>s1: rotate mcp inbound client McpInboundCli…
  s1->>s1: checks
  s1->>d1: writes
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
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
  Note over s1: 21 more exceptions: see table
```

[sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

#### Main Flow

1. User (not determined) starts "rotate mcp inbound client mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)
2. The system checks that the request does not break this rule: A valid workspace ID is required; A valid workspace owner is required; Inbound client audience requires canonical reissue. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
3. The system creates/updates mcp inbound client. [tools/mcp_repository.py:896-897](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L896-L897) [tools/mcp_repository.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L912-L912)
4. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E7 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "Inbound MCP client not found". [tools/mcp_repository.py:1155-1156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L1155-L1156)  | 404: Inbound MCP client not found |  | [BR-MCP-30](fn-rules--cap-a5615052), [BR-MCP-26](fn-rules--cap-a5615052) |
| E18 | Rejected with "Inbound client audience requires canonical reissue" when the current inbound client audience differs from the MCP runtime audience [tools/mcp_management_routes.py:627-630](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L627-L630) | Inbound client audience requires canonical reissue |  | [BR-MCP-17](fn-rules--cap-a5615052) |
| E19 | Rejected with "Inbound client is changed, revoked, or expired" when the inbound client revision differs from the expected revision, it has been revoked, or it has expired as of the current time [tools/mcp_repository.py:889-894](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L889-L894) [tools/mcp_management_routes.py:643-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L643-L643) | 409: Inbound client changed; reload and retry |  | [BR-MCP-27](fn-rules--cap-a5615052) |
| E20 | Rejected with "Inbound token is invalid" when the raw token is empty or longer than 512 characters [tools/mcp_credentials.py:88-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_credentials.py#L88-L89) | Inbound token is invalid |  | [BR-GEN-2840](fn-rules--cap-gen) |
| E21 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E23 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |


#### Postconditions

- The system creates/updates mcp inbound client. [tools/mcp_repository.py:896-897](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L896-L897) [tools/mcp_repository.py:912-912](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L912-L912)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2840](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-497](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-701](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MCP-07](fn-rules--cap-a5615052), [BR-MCP-08](fn-rules--cap-a5615052), [BR-MCP-09](fn-rules--cap-a5615052), [BR-MCP-12](fn-rules--cap-a5615052), [BR-MCP-17](fn-rules--cap-a5615052), [BR-MCP-26](fn-rules--cap-a5615052), [BR-MCP-27](fn-rules--cap-a5615052), [BR-MCP-30](fn-rules--cap-a5615052), [BR-MCP-41](fn-rules--cap-a5615052), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)

#### Open Questions

- +7 more in the rule catalogue [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184)



### UC-MCP-10: View/Search mcp inbound client

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MCP-10 | not stated | User with workspace read access | User with workspace read access starts "View/Search mcp inbound client" on Settings mcp page | inferred [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128) |

> Note: flow may be incomplete [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Settings mcp page
  participant s1 as System
  participant d1 as Data ModuleLifecycleRecord
  a1->>u1: View/Search McpInboundClient
  u1->>s1: View/Search McpInboundClient
  s1->>s1: checks workspace id
  s1->>s1: validates the request
  s1->>s1: checks scope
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
  Note over s1: 19 more exceptions: see table
```

[sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

#### Preconditions

- Requires account, workspace read. [tools/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L80-L80)

#### Main Flow

1. User with workspace read access starts "View/Search mcp inbound client" on Settings mcp page. [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)
2. The system checks that the request does not break this rule: A valid workspace ID is required. [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
3. The system validates the request. [tools/models.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L163-L163)
4. The system checks that the request does not break this rule: MCP connection catalog exceeds its 100-connection limit. [tools/mcp_management_routes.py:84-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L88)
5. The system validates the request. [tools/mcp_schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L253-L253) [tools/models.py:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L321-L321)
6. The system checks that the request does not break this rule: Workspace owner required. [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84)
7. The system reads ModuleLifecycleRecord. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)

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
| E16 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L61-L62) | Workspace owner required |  | [BR-GEN-1764](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "MCP connection catalog exceeds its 100-connection limit". [tools/mcp_repository.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L199-L200) [tools/mcp_management_routes.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L84) | 409: MCP connection catalog exceeds its 100-connection limit |  | [BR-MCP-20](fn-rules--cap-a5615052) |
| E18 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E19 | If the condition is not met, the system shows "MCP connection not found". [tools/mcp_repository.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_repository.py#L175-L176) | MCP connection not found |  | [BR-GEN-3371](fn-rules--cap-gen) |
| E20 | If the condition is not met, the system shows "MCP connection catalog exceeds its 100-connection limit". [tools/mcp_management_routes.py:84-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_management_routes.py#L84-L88) | MCP connection catalog exceeds its 100-connection limit |  | [BR-MCP-29](fn-rules--cap-a5615052) |
| E21 | If the condition is not met, the system shows "Workspace owner required". [tools/routes.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L83-L84) | Workspace owner required |  | [BR-GEN-924](fn-rules--cap-gen) |
| E22 | If the condition is not met, the system shows "Duplicate module id". [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E23 | If the condition is not met, the system shows "Module {descriptor.id} has missing dependencies". [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1764](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3371](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4435](fn-rules--cap-gen), [BR-GEN-701](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-924](fn-rules--cap-gen), [BR-MCP-07](fn-rules--cap-a5615052), [BR-MCP-08](fn-rules--cap-a5615052), [BR-MCP-09](fn-rules--cap-a5615052), [BR-MCP-12](fn-rules--cap-a5615052), [BR-MCP-20](fn-rules--cap-a5615052), [BR-MCP-29](fn-rules--cap-a5615052), [BR-MCP-41](fn-rules--cap-a5615052), [BR-MEM-150](fn-rules--cap-76e1076d), [BR-MEM-151](fn-rules--cap-76e1076d), [BR-MEM-32](fn-rules--cap-76e1076d), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-23](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Automations and specialist agent orchestration](fn-tests--cap-a5615052) [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)

#### Open Questions

- flow may be incomplete [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128)


> Coverage: the analysed code path for this use case is incomplete.


## Screens

| Screen | Route |
|---|---|
| Agent settings workspace [agents/agent-settings.tsx:72-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/agent-settings.tsx#L72-L101) | — |
| Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191) | — |
| Settings mcp page [mcp/page.tsx:4-6](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/sources/mcp/page.tsx#L4-L6) | — |
| Use chat send handle send  | — |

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

## Data

```mermaid
erDiagram
  e1["AgentProfile"]
  e2["AgentProfileRevision"] {
    UUID workspace_id
    UUID id
    str profile_id
    int owner_id
    int revision
    dictstr snapshot
    str snapshot_hash
    datetime created_at
  }
  e3["McpInboundClient"] {
    UUID id
    int owner_id
    str name
    str token_hash
    str token_prefix
    str audience
    listdictstr bindings
    liststr source_ids
  }
  e4["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e5["Source"] {
    UUID workspace_id
    UUID id
    str type
    str name
    str provider
    str status "state"
    bool local_only
    bool graph_enabled
  }
```

[agents/models.py:381-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L381-L387) [agents/models.py:430-468](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L430-L468)

## Rules

The business rules of this feature are listed in [Business Rules: Automations and specialist agent orchestration](fn-rules--cap-a5615052): 36 validation, 4 state, 1 integrity [agents/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/schemas.py#L86-L86) [agents/models.py:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L396-L396).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-12 | Which business capability do the labels of cap-a5615052 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-MCP-06 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-07 | `revokeWebhookCredential` [automations/api.ts:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L159-L159) |
| UC-MCP-09 | `updateAgentProfile` [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) |
| UC-MCP-01 | `cancelAgentRun` [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) |
| UC-MCP-03 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-04 | `issueWebhookCredential` [automations/api.ts:154-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L154-L154) |
| UC-MCP-02 | `createMcpInboundClient` [sources/mcp-api.ts:175-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L175-L175) |
| UC-MCP-05 | `revokeMcpInboundClient` [sources/mcp-api.ts:179-179](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L179-L179) |
| UC-MCP-08 | `rotateMcpInboundClient` [sources/mcp-api.ts:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L184-L184) |
| UC-MCP-10 | — [sources/mcp-api.ts:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L108-L108) [sources/mcp-api.ts:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L128-L128) [sources/mcp-api.ts:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L148-L148) [sources/mcp-api.ts:152-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L152-L152) |
