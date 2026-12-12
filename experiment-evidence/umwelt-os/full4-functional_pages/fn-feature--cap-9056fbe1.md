# Connected knowledge ingestion and grounded querying

## What It Is For

Owners can upload documents into their workspace, and the platform reads those uploads under the account owner's access. [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) External sources can also be connected, and an RSS source is checked and previewed in a bounded, validated form before an authorized user relies on it. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

```mermaid
flowchart LR
  u1["GET /api/v1/auth/setup-status Account o…"]
  a1("External client")
  u2["GET /api/v1/chat/templates Account owner"]
  u3["Read agent run activity for a conversat…"]
  u4["Retrieve the live map configuration for…"]
  a2("User with workspace observer read access")
  e1[("Owner")]
  u5["Read live map events for a workspace"]
  u6["GET /api/v1/live-map/weather/ layer / z…"]
  u7["GET /api/v1/realtime/snapshot Account o…"]
  a3("Signed-in user")
  e2[("ReplayHead")]
  u8["Start a bounded browser crawl for agent…"]
  u9["Preview RSS source"]
  u10["POST /api/v1/approvals/ approval_id /ap…"]
  a4("User with account write and default wor…")
  e3[("AgentApproval")]
  e4[("AgentEffect")]
  e5[("AgentActivityLink , AuthSession , Docum…")]
  e6[("AgentEffect , AgentRun")]
  e7[("AgentRun , AgentToolCall")]
  e8[("ReplayHead , ReplayRecord")]
  u11["Deny a pending agent action approval"]
  u12["Upload document to workspace"]
  a5("User with workspace write access")
  e9[("Owner")]
  a1 --> u1
  a1 --> u2
  a1 --> u3
  a2 --> u4
  u4 -.->|"R"| e1
  a2 --> u5
  u5 -.->|"R"| e1
  a2 --> u6
  u6 -.->|"R"| e1
  a3 --> u7
  u7 -.->|"R"| e2
  a1 --> u8
  a1 --> u9
  a4 --> u10
  u10 -->|"U"| e3
  u10 -->|"C"| e4
  u10 -.->|"R"| e5
  u10 -.->|"R"| e6
  u10 -->|"U"| e7
  u10 -->|"U"| e8
  a4 --> u11
  u11 -->|"U"| e3
  u11 -->|"C"| e4
  u11 -.->|"R"| e5
  u11 -.->|"R"| e6
  u11 -->|"U"| e7
  u11 -->|"U"| e8
  a5 --> u12
  u12 -.->|"R"| e9
```

[auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)

> 6 more use cases are listed in the table below.

## Who Uses It

- External client
- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OWN-13 | GET /api/v1/auth/setup-status Account owner |  | GET /api/v1/auth/setup-status | below [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-10 | GET /api/v1/chat/templates Account owner |  | GET /api/v1/chat/templates | below [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-11 | Read agent run activity for a conversation | The system checks that the request does not break this rule: Conversation not found. | GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity | below [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-12 | Retrieve the live map configuration for a workspace | The system reads Account owner. | GET /api/v1/live-map/config | [Open](fn-uc--UC-OWN-12) [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) |
| UC-OWN-08 | Read live map events for a workspace | The system reads Account owner. | GET /api/v1/live-map/events | [Open](fn-uc--UC-OWN-08) [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| UC-OWN-16 | GET /api/v1/live-map/weather/{layer}/{z}/{x}/{y} Login session | The system reads Account owner. | GET /api/v1/live-map/weather/{layer}/{z}/{x}/{y} | [Open](fn-uc--UC-OWN-16) [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) |
| UC-OWN-09 | GET /api/v1/realtime/snapshot Account owner | The system reads replay head. | GET /api/v1/realtime/snapshot | [Open](fn-uc--UC-OWN-09) [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-04 | Start a bounded browser crawl for agent reads | The system checks that the request does not break this rule: Browser download limit exceeded. | POST /agent-reads/instance/crawl | below [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-OWN-05 | Preview RSS source | Return a bounded, validated preview of an external RSS source for an authorized caller. | POST /agent-reads/instance/rss | below [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-OWN-03 | POST /api/v1/approvals/{approval_id}/approve Agent Action Approval | The system updates Agent Action Approval. | POST /api/v1/approvals/{approval_id}/approve | [Open](fn-uc--UC-OWN-03) [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-OWN-07 | Deny a pending agent action approval | The system updates Agent Action Approval. | POST /api/v1/approvals/{approval_id}/deny | [Open](fn-uc--UC-OWN-07) [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-OWN-06 | Upload document to workspace | The system reads Account owner. | POST /api/v1/documents | [Open](fn-uc--UC-OWN-06) [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-OWN-01 | Create owner Account owner | The system creates Account owner. | Create owner | [Open](fn-uc--UC-OWN-01) [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-14 | Submit response input | The system validates the request. | Visitor submits Use chat session commands handle submit input | below [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-15 | Accept workspace invitation |  | Signed-in user chooses "Accept invitation" on Invite accept | [Open](fn-uc--UC-OWN-15) [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-02 | Collect web job for Source Observation | The system creates Source Observation. | Signed-in user starts "Collect web job for Source Observation" on Process ingestion event | [Open](fn-uc--UC-OWN-02) [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| UC-OWN-18 | View/Search Owner |  | Signed-in user starts "View/Search Owner" on the screen | below [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-17 | View/Search Owner |  | Signed-in user starts "View/Search Owner" on Share document | below [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |

### UC-OWN-13: GET /api/v1/auth/setup-status Account owner

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-13 | The system checks the entered data (Id must match the required format; Terms version must match the required format). | External client | GET /api/v1/auth/setup-status | confirmed [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: GET /api/v1/auth/setup-status Account o…
  s1->>s1: validates the request
  s1-->>a1: result
```

[auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)

#### Main Flow

1. External client calls GET /api/v1/auth/setup-status. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)
2. The system checks that the identifier matches the required format and that the terms version matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)

#### Business Rules

[BR-AUT-209](fn-rules--cap-5fb87755), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463) [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235)



### UC-OWN-10: GET /api/v1/chat/templates Account owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-10 | The system checks that the request does not break this rule: A positive membership revision is required. | External client | GET /api/v1/chat/templates | inferred [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: GET /api/v1/chat/templates Account owner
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
  s1-->>a1: Workspace not found
  end
```

[chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)

#### Main Flow

1. An external client requests the list of chat templates. [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)
2. The system checks that the request identifiers match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
5. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/dependencies.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/dependencies.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27)



### UC-OWN-11: Read agent run activity for a conversation

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-11 | The system checks that the request does not break this rule: Conversation not found. | External client | GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity | inferred [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Read agent run activity for a conversat…
  s1->>s1: validates the request
  s1->>s1: checks user id
  s1->>s1: checks scope role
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
  s1-->>a1: Workspace not found
  end
  Note over s1: 3 more exceptions: see table
```

[chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)

#### Main Flow

1. An external client requests the activity of a specific agent run within a specific conversation. [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)
2. The system checks that the conversation and run identifiers match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
4. The system checks that the request does not break this rule: Workspace owner required. [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337)
5. The system checks that the request does not break this rule: Conversation not found. [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [chat/routes.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L336-L337) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E6 | Rejected with "Conversation not found" when the conversation is missing [chat/routes.py:344-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L344-L345) | Conversation not found |  | [BR-GEN-1280](fn-rules--cap-gen) |
| E7 | Rejected with "This temporary conversation has expired" when the conversation is ephemeral and either has no expiry time or its expiry time has passed [_routes/guards.py:65-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/guards.py#L65-L68) | This temporary conversation has expired |  | [BR-GEN-1282](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1280](fn-rules--cap-gen), [BR-GEN-1282](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/dependencies.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/dependencies.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327)



### UC-OWN-04: Start a bounded browser crawl for agent reads

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-04 | The system checks that the request does not break this rule: Browser download limit exceeded. | External client | POST /agent-reads/instance/crawl | inferred [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Start a bounded browser crawl for agent…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: A browser job is already running
  end
  break rejected
  s1-->>a1: Only credential-free HTTP S URLs are al…
  end
  break rejected
  s1-->>a1: URL resolves to a non-public address
  end
  break rejected
  s1-->>a1: Web URL has no host
  end
  Note over s1: 13 more exceptions: see table
```

[connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)

#### Main Flow

1. An external client sends a request to the agent-read instance crawl endpoint. [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)
2. The service checks the request arguments against the crawl rules, including backend and connector revisions, source generation, depth, page, timeout, and mode limits. [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)
3. The system checks a condition that the request must meet. [connectors/crawl.py:853-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L853-L853)
4. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L393-L394)
5. The service applies a rating filter of greater than or equal to the requested value. [providers/hardcover.py:64-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L64-L64)
6. The service checks whether the browser download limit has been exceeded and rejects the request if it has. [connectors/crawl.py:381-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L381-L382)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A browser job is already running" when a browser job is already running [connectors/crawl.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L393-L394) | A browser job is already running |  | [BR-GEN-908](fn-rules--cap-gen) |
| E2 | Rejected with "Only credential-free HTTP(S) URLs are allowed" when the URL scheme is neither HTTP nor HTTPS, or the URL has no hostname, or it carries a username or password [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45) | Only credential-free HTTP(S) URLs are allowed |  | [BR-GEN-3055](fn-rules--cap-gen) |
| E3 | Rejected with "URL resolves to a non-public address" when the host resolves to no address or to any non-public address [service/collection_requests.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L62-L63) | URL resolves to a non-public address |  | [BR-GEN-2321](fn-rules--cap-gen) |
| E4 | Rejected with "Web URL has no host" when the web URL has no host name [connectors/crawl.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L108-L109) | Web URL has no host |  | [BR-OWN-98](fn-rules--cap-9056fbe1) |
| E5 | Rejected when the destination resolves to no address or to any non-public address (code non_public_destination) [providers/rest.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L106-L107) | unsafe destination |  | [BR-GEN-2320](fn-rules--cap-gen) |
| E6 | Rejected with "Web host did not resolve to a public address" when the web host resolves to no address [connectors/crawl.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L112-L113) | Web host did not resolve to a public address |  | [BR-OWN-81](fn-rules--cap-9056fbe1) |
| E7 | Rejected when the Hardcover mode is neither catalog nor upcoming (code hardcover_mode_required) [providers/hardcover.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/hardcover.py#L57-L58) | value error |  | [BR-GEN-2209](fn-rules--cap-gen) |
| E8 | Rejected with "Web redirect has no location" when the web redirect response carries no target location [connectors/crawl.py:149-150](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L149-L150) | Web redirect has no location |  | [BR-OWN-96](fn-rules--cap-9056fbe1) |
| E9 | Rejected with "Web redirect limit exceeded" (condition: for loop completed without break (redirect limit exceeded)) [connectors/crawl.py:153-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L153-L154) | Web redirect limit exceeded |  | [BR-OWN-62](fn-rules--cap-9056fbe1) |
| E10 | Rejected with "Web response was not received" when the web response was not received [connectors/crawl.py:155-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L155-L156) | Web response was not received |  | [BR-OWN-115](fn-rules--cap-9056fbe1) |
| E11 | Rejected with "_BROWSER_LIMIT_DETAIL" when the declared content length is greater than the shared byte budget minus the bytes already received [connectors/crawl.py:169-170](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L169-L170) | _BROWSER_LIMIT_DETAIL |  | [BR-OWN-145](fn-rules--cap-9056fbe1) |
| E12 | Rejected with "_BROWSER_LIMIT_DETAIL" when the accumulated body size is greater than the maximum allowed bytes [connectors/crawl.py:174-175](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L174-L175) | _BROWSER_LIMIT_DETAIL |  | [BR-OWN-147](fn-rules--cap-9056fbe1) |
| E13 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E14 | Rejected with "Browser download limit exceeded" when the browser size limit has been exceeded [connectors/crawl.py:381-382](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L381-L382) | Browser download limit exceeded |  | [BR-OWN-132](fn-rules--cap-9056fbe1) |
| E15 | Rejected with "Browser response could not be bounded" when an interception error has been recorded for the browser response [connectors/crawl.py:383-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L383-L384) | Browser response could not be bounded |  | [BR-OWN-133](fn-rules--cap-9056fbe1) |
| E16 | If the browser job maximum pages value is invalid, the request fails with the message Browser request arguments are invalid. [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) | Browser request arguments are invalid |  | [BR-GEN-374](fn-rules--cap-gen) |
| E17 | If the packaged collection wake timeout is out of range, the request fails with the message Packaged collection wake timeout is out of range. [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/packaged.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/packaged.py#L266-L267) | Packaged collection wake timeout is out of range |  | [BR-GEN-631](fn-rules--cap-gen) |


#### Business Rules

[BR-AIS-04](fn-rules--cap-f165507e), [BR-AIS-07](fn-rules--cap-f165507e), [BR-AIS-23](fn-rules--cap-f165507e), [BR-GEN-2209](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-2321](fn-rules--cap-gen), [BR-GEN-3055](fn-rules--cap-gen), [BR-GEN-359](fn-rules--cap-gen), [BR-GEN-360](fn-rules--cap-gen), [BR-GEN-361](fn-rules--cap-gen), [BR-GEN-368](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-370](fn-rules--cap-gen), [BR-GEN-371](fn-rules--cap-gen), [BR-GEN-373](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-38](fn-rules--cap-gen), [BR-GEN-391](fn-rules--cap-gen), [BR-GEN-392](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-4374](fn-rules--cap-gen), [BR-GEN-582](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-629](fn-rules--cap-gen), [BR-GEN-630](fn-rules--cap-gen), [BR-GEN-631](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-908](fn-rules--cap-gen), [BR-OWN-115](fn-rules--cap-9056fbe1), [BR-OWN-132](fn-rules--cap-9056fbe1), [BR-OWN-133](fn-rules--cap-9056fbe1), [BR-OWN-145](fn-rules--cap-9056fbe1), [BR-OWN-147](fn-rules--cap-9056fbe1), [BR-OWN-62](fn-rules--cap-9056fbe1), [BR-OWN-81](fn-rules--cap-9056fbe1), [BR-OWN-96](fn-rules--cap-9056fbe1), [BR-OWN-98](fn-rules--cap-9056fbe1) [connectors/collection_schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L33-L33) [connectors/collection_schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L32-L32)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841)



### UC-OWN-05: Preview RSS source

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-05 | Return a bounded, validated preview of an external RSS source for an authorized caller. | External client | POST /agent-reads/instance/rss | inferred [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |

> Note: flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: Preview RSS source
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>s1: checks job lock
  s1-->>a1: result
  break rejected
  s1-->>a1: A browser job is already running
  end
  break rejected
  s1-->>a1: RSS source could not be collected
  end
  break rejected
  s1-->>a1: invariant violated client must not be N…
  end
  break rejected
  s1-->>a1: Model request denied by privacy policy
  end
  Note over s1: 12 more exceptions: see table
```

[connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Main Flow

1. An external client submits a request to preview an RSS source. [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)
2. The system validates that the cursor is at most 4096 characters long, at most 512 characters long, at most 60 characters long, at most 1024 characters long, and at most 2048 characters long. [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072) [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332)
3. The system checks a condition that the request must meet. [connectors/crawl.py:875-875](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L875-L875)
4. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85)
5. The system checks that the request does not break this rule: Only credential-free HTTP(S) URLs are allowed. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)
6. The system validates the request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A browser job is already running" when a browser job is already running [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85) | A browser job is already running |  | [BR-GEN-908](fn-rules--cap-gen) |
| E2 | The RSS source could not be collected when the URL scheme is not HTTP or HTTPS, the hostname is missing, or the URL contains a username or password. [service/collection_requests.py:39-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/collection_requests.py#L39-L45)  | 422: RSS source could not be collected |  | [BR-GEN-3055](fn-rules--cap-gen), [BR-GEN-2321](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-OWN-135](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "invariant violated: client must not be None" when no HTTP client is available to perform the pinned RSS request [connectors/n8n.py:475-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L475-L476) | invariant violated: client must not be None |  | [BR-OWN-53](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E5 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E8 | Rejected when the body is not a byte sequence or is empty [providers/news.py:301-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L301-L302) | provider payload error |  | [BR-OWN-87](fn-rules--cap-9056fbe1) |
| E9 | Rejected when the streamed response body grows beyond the allowed byte limit [providers/news.py:303-304](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L303-L304) | provider payload error |  | [BR-GEN-1857](fn-rules--cap-gen) |
| E10 | Rejected when the XML declares an encoding other than UTF-8 [providers/news.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L310-L311) | provider payload error |  | [BR-OWN-57](fn-rules--cap-9056fbe1) |
| E11 | Rejected when the feed text contains a document type or entity declaration [providers/news.py:313-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/news.py#L313-L314) | provider payload error |  | [BR-OWN-41](fn-rules--cap-9056fbe1) |
| E12 | Rejected when the draft source name is blank (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202) | error | Enter a source name.  [en-us/sources.json:1016-1016](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1016-L1016) | [BR-GEN-749](fn-rules--cap-gen) |
| E13 | Rejected when the source type is missing or set to 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204) | error |  | [BR-GEN-797](fn-rules--cap-gen) |
| E14 | Rejected when the request token is no longer the current one (code editor_closed) [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) | dom exception | Source created. Configuration can be saved and enabled separately. [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) [en-us/sources.json:1013-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1013-L1013) | [BR-GEN-744](fn-rules--cap-gen) |
| E15 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E16 | Rejected with "RSS redirect has no location" when the RSS redirect response carries no target location (only when `response.is_redirect`) [connectors/n8n.py:492-493](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L492-L493)  | 422: RSS source could not be collected |  | [BR-OWN-95](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-118](fn-rules--cap-gen), [BR-GEN-1857](fn-rules--cap-gen), [BR-GEN-2320](fn-rules--cap-gen), [BR-GEN-2321](fn-rules--cap-gen), [BR-GEN-3055](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-GEN-908](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OWN-135](fn-rules--cap-9056fbe1), [BR-OWN-41](fn-rules--cap-9056fbe1), [BR-OWN-53](fn-rules--cap-9056fbe1), [BR-OWN-57](fn-rules--cap-9056fbe1), [BR-OWN-87](fn-rules--cap-9056fbe1), [BR-OWN-95](fn-rules--cap-9056fbe1) [service/schemas.py:1072-1072](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L1072-L1072) [providers/rest.py:367-368](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/rest.py#L367-L368)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)

#### Open Questions

- flow may be incomplete [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863)


> Coverage: the analysed code path for this use case is incomplete.


### UC-OWN-14: Submit response input

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-14 | The system validates the request. | Visitor | Visitor submits Use chat session commands handle submit input | inferred [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant u1 as UI Use chat session commands handle sub…
  participant s1 as System
  a1->>u1: Submit response input
  u1->>s1: Submit response input
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 1 more exceptions: see table
```

[chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)

#### Main Flow

1. The visitor submits a response input from the chat session commands. [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/schemas.py:868-868](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L868-L868)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Workspace not found" when no workspace context can be resolved for the account and the selected workspace [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-01](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-22](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/dependencies.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/dependencies.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552)



### UC-OWN-18: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-18 | not stated | Signed-in user | Signed-in user starts "View/Search Owner" on the screen | inferred [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |

> Note: +2 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data ReplayHead
  a1->>s1: View/Search Owner
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>s1: checks selected
  s1->>s1: checks initial, head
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
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 21 more exceptions: see table
```

[core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Preconditions

- Requires account. [realtime/routes.py:697-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L697-L697)

#### Main Flow

1. Signed-in user starts "View/Search Owner" on the screen. [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)
2. The system validates the request. [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
3. The system reads replay head. [realtime/service.py:990-997](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L990-L997)
4. The system checks that the request does not break this rule: Replay cursor is invalid. [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718)
5. The system checks that the request does not break this rule: Replay cursor is ahead of the current stream. [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721)
6. The system checks that the request does not break this rule: Realtime connection limit reached. [realtime/routes.py:749-752](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L749-L752)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Authentication required". [realtime/routes.py:385-386](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L385-L386) | Authentication required |  | [BR-OWN-86](fn-rules--cap-9056fbe1) |
| E8 | If the condition is not met, the system shows "Authentication required". [realtime/routes.py:392-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L392-L393) | Authentication required |  | [BR-OWN-54](fn-rules--cap-9056fbe1) |
| E9 | If the condition is not met, the request is rejected (http exception). [realtime/routes.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L400-L401) | http exception |  | [BR-OWN-66](fn-rules--cap-9056fbe1) |
| E10 | If the condition is not met, the system shows "Workspace not found". [realtime/routes.py:403-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L403-L404) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "A typed replay scope is required". [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "Actual configured flag and original access fence are required". [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "Workspace access fence changed". [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "Workspace access fence changed". [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E18 | If the condition is not met, the system shows "Realtime replay storage unavailable". [realtime/service.py:1000-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L1000-L1005) | Realtime replay storage unavailable |  | [BR-OWN-65](fn-rules--cap-9056fbe1) |
| E19 | If the condition is not met, the system shows "Replay cursor is invalid". [realtime/service.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L315-L316) [realtime/routes.py:717-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L717) | 400: Replay cursor is invalid |  | [BR-OWN-77](fn-rules--cap-9056fbe1), [BR-OWN-78](fn-rules--cap-9056fbe1), [BR-OWN-134](fn-rules--cap-9056fbe1), [BR-OWN-127](fn-rules--cap-9056fbe1) |
| E20 | If the condition is not met, the system shows "Replay cursor is invalid". [realtime/routes.py:717-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L717-L718) | Replay cursor is invalid |  | [BR-OWN-108](fn-rules--cap-9056fbe1) |
| E21 | If the condition is not met, the system shows "Replay cursor is ahead of the current stream". [realtime/routes.py:720-721](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L720-L721) | Replay cursor is ahead of the current stream |  | [BR-OWN-67](fn-rules--cap-9056fbe1) |
| E22 | If the condition is not met, the system shows "asyncio reported process exit without a return code". [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) | asyncio reported process exit without a return code |  | [BR-GEN-1223](fn-rules--cap-gen) |
| E23 | If the condition is not met, the system shows "Realtime connection limit reached". [realtime/routes.py:749-752](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L749-L752) | Realtime connection limit reached |  | [BR-OWN-126](fn-rules--cap-9056fbe1) |
| E24 | If the condition is not met, the request is rejected (superseded snapshot attempt). [core/realtime-connection.ts:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L58-L58) | superseded snapshot attempt |  | [BR-OWN-31](fn-rules--cap-9056fbe1) |
| E25 | If the condition is not met, the system shows "Authentication required". [core/realtime-connection.ts:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L59-L59) | Authentication required |  | [BR-OWN-117](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1223](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-785](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-OWN-108](fn-rules--cap-9056fbe1), [BR-OWN-117](fn-rules--cap-9056fbe1), [BR-OWN-126](fn-rules--cap-9056fbe1), [BR-OWN-127](fn-rules--cap-9056fbe1), [BR-OWN-134](fn-rules--cap-9056fbe1), [BR-OWN-23](fn-rules--cap-9056fbe1), [BR-OWN-31](fn-rules--cap-9056fbe1), [BR-OWN-33](fn-rules--cap-9056fbe1), [BR-OWN-34](fn-rules--cap-9056fbe1), [BR-OWN-35](fn-rules--cap-9056fbe1), [BR-OWN-36](fn-rules--cap-9056fbe1), [BR-OWN-37](fn-rules--cap-9056fbe1), [BR-OWN-38](fn-rules--cap-9056fbe1), [BR-OWN-54](fn-rules--cap-9056fbe1), [BR-OWN-55](fn-rules--cap-9056fbe1), [BR-OWN-65](fn-rules--cap-9056fbe1), [BR-OWN-66](fn-rules--cap-9056fbe1), [BR-OWN-67](fn-rules--cap-9056fbe1), [BR-OWN-77](fn-rules--cap-9056fbe1), [BR-OWN-78](fn-rules--cap-9056fbe1), [BR-OWN-86](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)

#### Open Questions

- +2 more in the rule catalogue [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272)



### UC-OWN-17: View/Search Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-17 | not stated | Signed-in user | Signed-in user starts "View/Search Owner" on Share document | inferred [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Share document
  participant s1 as System
  participant d1 as Data WorkspaceMembership
  a1->>u1: View/Search Owner
  u1->>s1: View/Search Owner
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: A positive actor ID is required
  end
  break rejected
  s1-->>u1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>u1: A positive membership revision is requi…
  end
  Note over s1: 3 more exceptions: see table
```

[knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)

#### Preconditions

- Requires account. [workspaces/routes.py:229-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L229-L229) [workspaces/routes.py:302-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L302-L302)

#### Main Flow

1. Signed-in user opens Share document and chooses "['Share', 'list workspace members']". [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads WorkspaceMembership. [workspaces/public.py:418-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L418-L422)
6. The system recalculates size. [workspaces/public.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L421-L421)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Workspace not found". [workspaces/public.py:368-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L368-L369) | Workspace not found |  | [BR-GEN-3453](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Workspace owner required". [workspaces/public.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L370-L371) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Resource not found". [workspaces/public.py:883-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L883-L884) | Resource not found |  | [BR-OWN-111](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3453](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4342](fn-rules--cap-gen), [BR-OWN-111](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142)

#### Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900)



## Screens

| Screen | Route |
|---|---|
| Chat document preview [chat/chat-document-preview.tsx:69-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-document-preview.tsx#L69-L96) | — |
| Document detail [knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) | — |
| Google connect  | — |
| Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) | — |
| Native google  | — |
| Process ingestion event  | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |
| Use chat session commands handle submit input  | — |

### Document detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Document detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Details</div><div style="font-weight:700;margin:4px 0">Version history</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Content</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Chat message exceeds the export content bound</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Metadata (JSON object)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:56px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Metadata (JSON object) must pass its custom check</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete document</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Inspect original file and provenance</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save content</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Use latest version number</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save details</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="font-size:11px;opacity:.7">+1 more</span></div></div></div>

[knowledge/document-detail.tsx:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L60-L60) [knowledge/document-detail.tsx:226-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-detail.tsx#L226-L232)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Content | textarea | BR-AUT-05 | — |
| Title * | text | BR-AUTH-19 | — |
| Metadata (JSON object) | textarea | BR-GEN-387 | — |
| Delete document | button (primary) | — | UC-AUTH-18 |
| Inspect original file and provenance | button | — | — |
| Save content | button | `!saveContent.isPending` | UC-AUT-13 |
| Use latest version number | button | — | — |
| Save details | button | `saveMetadata.isPending` | — |
| Retry | button | — | — |
| Load more versions | button | `versions.isFetchingNextPage` | — |

### Google connect

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Google connect</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Leave blank to keep the saved credential. Replacement is held in memory until activation.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Bearer token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Bot token action</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Telegram bot token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Authentication</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Header name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Provider credential</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Connect Google</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Disconnect Google</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Connect Reddit</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Disconnect Reddit</span></div></div></div>

[sources/connector-connect-sections.tsx:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-connect-sections.tsx#L112-L112) [sources/connector-connect-sections.tsx:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-connect-sections.tsx#L162-L162)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Bearer token | password | — | — |
| Bot token action | select | — | — |
| Telegram bot token | password | — | — |
| Authentication | select | — | — |
| Header name | text | — | — |
| Provider credential | password | — | — |
| Connect Google | button (primary) | `locked \|\| !sourceId \|\| dirty \|\| revision < 1` | UC-REP-31 |
| Disconnect Google | button | — | [UC-REP-13](fn-uc--UC-REP-13) |
| Connect Reddit | button | — | — |
| Disconnect Reddit | button | — | — |

### Builtin pick step

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Builtin pick step</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Save and test fetch</div><div style="font-size:12px;opacity:.7">Confirm the provider terms and declare how you use the data. A test fetch runs next.</div><div style="font-size:12px;opacity:.7">Pick the built-in source to add. Sources already added are disabled; resume them from the table.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Deployment use</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Data tracking mode</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Resume</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Connect a source</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Clear filter</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Try again</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Done</span></div></div></div>

[sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) [sources/builtin-sources.tsx:210-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L210-L212)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Deployment use | select | — | — |
| Data tracking mode | select | — | — |
| Resume | button (primary) | `busyId !== null` | [UC-REP-01](fn-uc--UC-REP-01) |
| Connect a source | button | — | UC-CON2-15 |
| Clear filter | button | — | UC-AUT2-06 |
| Retry | button | — | — |
| Try again | button | — | — |
| Done | button | `verified` | — |

### Share document

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Share document</span></div><div style="padding:12px"><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Share</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Revoke</span></div></div></div>

[knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) [knowledge/document-sharing.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L79-L81)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Share | button (primary) | `!busy` | UC-AUTH-17 |
| Revoke | button | `!busy` | — |

## Data

```mermaid
erDiagram
  e1["AgentActivityLink"] {
    UUID workspace_id
    UUID id
    UUID conversation_id
    UUID agent_run_id
    int owner_id
    str auth_session_hash
    list activities
    bool ephemeral
  }
  e2["AgentApproval"] {
    UUID workspace_id
    UUID id
    UUID action_id
    UUID run_id
    int owner_id
    str auth_session_hash
    int ordinal
    str status "state"
  }
  e3["AgentEffect"] {
    UUID workspace_id
    int actor_user_id
    UUID action_id
    UUID run_id
    str provider_key
    str profile_alias
    str profile_revision
    str state "state"
  }
  e4["AgentRun"] {
    UUID workspace_id
    int membership_revision
    int configuration_revision
    UUID id
    int owner_id
    str auth_session_hash
    str agent_id
    str status "state"
  }
  e5["AgentToolCall"] {
    UUID id
    UUID run_id
    int ordinal
    str tool_name
    str tool_version
    str schema_fingerprint
    dictstr arguments
    str status "state"
  }
  e6["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e7["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e8["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e9["SourceObservation"] {
    UUID id
    UUID source_id
    UUID batch_id
    str provider_id
    str record_hash
    dict payload
    datetime observed_at
    datetime received_at
  }
  e1 }o--|| e4 : "agent_run"
  %% {
  e1 }o--|| e7 : "owner"
  %% {
  e2 }o--|| e7 : "owner"
  %% {
  e4 }o--|| e7 : "owner"
  %% {
  e6 }o--|| e7 : "owner"
  %% {
```

[chat/models.py:301-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L301-L354) [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)

## Rules

The business rules of this feature are listed in [Business Rules: Connected knowledge ingestion and grounded querying](fn-rules--cap-9056fbe1): 142 validation, 1 authorization, 21 state, 1 calculation, 1 integrity [chat/schemas.py:869-869](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L869-L869) [chat/user_input.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L112-L112).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-3 | Which business capability do the labels of cap-9056fbe1 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-13 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-10 | `list_chat_templates` [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) |
| UC-OWN-11 | `read_agent_activity` [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) |
| UC-OWN-12 | `read_config` [dashboard/live_config_routes.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L42-L43) |
| UC-OWN-08 | `events` [dashboard/live_map_routes.py:312-313](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L312-L313) |
| UC-OWN-16 | `weather` [dashboard/live_map_routes.py:414-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L414-L415) |
| UC-OWN-09 | `get_snapshot` [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) |
| UC-OWN-04 | `collect` [connectors/crawl.py:840-841](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L840-L841) |
| UC-OWN-05 | `collect_rss` [connectors/crawl.py:862-863](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L862-L863) |
| UC-OWN-03 | `approve_action` [agents/routes.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L386-L387) |
| UC-OWN-07 | `deny_action` [agents/routes.py:407-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/routes.py#L407-L408) |
| UC-OWN-06 | `create_document` [documents/routes.py:351-352](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L351-L352) |
| UC-OWN-01 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| UC-OWN-14 | `submitResponseInput` [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) |
| UC-OWN-15 | `useInviteRequests` [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) |
| UC-OWN-02 | `_collect_web_job` [_worker/collect.py:277-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_worker/collect.py#L277-L281) |
| UC-OWN-18 | — [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) |
| UC-OWN-17 | — [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) |
