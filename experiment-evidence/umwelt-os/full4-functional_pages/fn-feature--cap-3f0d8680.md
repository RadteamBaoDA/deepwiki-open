# Owner goal, task, and dashboard planning

## What It Is For

Owners can create, update, and delete goals, and they can accept plans that the AI proposes. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) Goal updates and deletions keep objectives current as priorities change. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

```mermaid
flowchart LR
  u1["GET /api/v1/context/current Daily Brief…"]
  a1("User with workspace observer read access")
  e1[("Goal , NewsObservation , Topic")]
  e2[("Notification , Task")]
  u2["GET /api/v1/search/global DocumentChunk"]
  e3[("Goal , Task , WorkspaceShare")]
  u3["View news stories"]
  e4[("WorkspaceShare")]
  e5[("NewsObservation , Topic")]
  u4["Review and mark notifications as read"]
  a2("User with account write and workspace r…")
  e6[("Notification")]
  e7[("ReplayHead , ReplayRecord")]
  u5["Update notification read state"]
  u6["Delete goal"]
  a3("User with workspace write access")
  e8[("Goal")]
  u7["Delete task"]
  e9[("Task")]
  u8["Update goal"]
  u9["Mark task state"]
  u10["Update task"]
  u11["Generate brief"]
  a4("User not determined")
  u12["Generate daily brief"]
  a1 --> u1
  u1 -.->|"R"| e1
  u1 -.->|"R"| e2
  a1 --> u2
  u2 -.->|"R"| e3
  a1 --> u3
  u3 -.->|"R"| e4
  u3 -.->|"R"| e5
  a2 --> u4
  u4 -->|"U"| e6
  u4 -->|"U"| e7
  a2 --> u5
  u5 -->|"U"| e6
  u5 -->|"U"| e7
  a3 --> u6
  u6 -->|"D"| e8
  u6 -->|"U"| e7
  a3 --> u7
  u7 -->|"R/U"| e8
  u7 -->|"U"| e9
  u7 -->|"U"| e7
  a3 --> u8
  u8 -->|"U"| e8
  u8 -->|"U"| e7
  a3 --> u9
  u9 -->|"R/U"| e8
  u9 -->|"U"| e9
  u9 -->|"U"| e7
  a3 --> u10
  u10 -->|"R/U"| e8
  u10 -->|"U"| e9
  u10 -->|"U"| e7
  a4 --> u11
  a4 --> u12
```

[dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)

> 10 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-GOA-05 | GET /api/v1/context/current Daily Brief Source Evidence | The system reads Notification, Task. | GET /api/v1/context/current | [Open](fn-uc--UC-GOA-05) [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |
| UC-GOA-10 | GET /api/v1/search/global DocumentChunk | The system recalculates progress. | GET /api/v1/search/global | below [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |
| UC-GOA-11 | View news stories | The system reads WorkspaceShare. | GET /api/v1/stories | below [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |
| UC-GOA-01 | Review and mark notifications as read |  | User with account write and workspace read and workspace write access chooses "Notifications, {count} unread" on Notification bell trigger | [Open](fn-uc--UC-GOA-01) [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) |
| UC-GOA-02 | Update notification read state |  | User with account write and workspace read and workspace write access starts "Update notification read state" on Notification items select | [Open](fn-uc--UC-GOA-02) [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) |
| UC-GOA-06 | Delete goal | The system deletes Goal. | User with workspace write access starts "Delete goal" on Goals gadget | below [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-07 | Delete task | The system updates Task. | User with workspace write access starts "Delete task" on Goals gadget | [Open](fn-uc--UC-GOA-07) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-GOA-14 | Update goal | The system updates Goal. | User with workspace write access starts "Update goal" on Goals gadget | below [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-15 | Mark task state | The system updates Task. | User with workspace write access chooses "Mark {title} {state}" on Task list | [Open](fn-uc--UC-GOA-15) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-16 | Update task | The system updates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-GOA-16) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-08 | Generate brief | Create a daily brief for the user's workspace from the first run setup screen. | User (not determined) chooses "Generate brief" on First run setup | below [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |
| UC-GOA-09 | Generate daily brief |  | User (not determined) chooses "Generate brief" on Daily brief | below [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |
| UC-GOA-03 | Create goal | The system creates Goal. | User with workspace write access starts "Create goal" on the screen | below [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-12 | Search or run a command | The system validates the request. | Signed-in user chooses "Search or run a command" on Command palette | [Open](fn-uc--UC-GOA-12) [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| UC-GOA-13 | Add selected context items | The system validates the request. | Signed-in user chooses "Add selected" on Context picker | [Open](fn-uc--UC-GOA-13) [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| UC-GOA-04 | Create task | The system creates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-GOA-04) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-22 | View/Search Goal |  | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | below [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-19 | View/Search daily brief evidence |  | User with workspace observer read access starts "View/Search daily brief evidence" on Shared briefs | below [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75) |
| UC-GOA-17 | View/Search daily brief evidence |  | User with owner workspace read and workspace observer read access starts "View/Search daily brief evidence" on First run setup | below [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11) |
| UC-GOA-18 | View/Search Goal |  | User with workspace observer read access starts "View/Search Goal" on Goals gadget | below [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| UC-GOA-21 | View/Search Task |  | User with workspace observer read access starts "View/Search Task" on Tasks gadget | below [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| UC-GOA-20 | Review current task |  | User with workspace observer read access chooses "Review current task" on Task list | below [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-GOA-10: GET /api/v1/search/global DocumentChunk

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-10 | The system recalculates progress. | User with workspace observer read access | GET /api/v1/search/global | inferred [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |

> Note: +27 more in the rule catalogue [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)
> Note: flow may be incomplete [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data Goal , Task , WorkspaceShare
  a1->>s1: GET /api/v1/search/global DocumentChunk
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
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
  s1-->>a1: Search query must contain non-whitespac…
  end
  Note over s1: 21 more exceptions: see table
```

[search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)

#### Preconditions

- Requires workspace observer read. [search/routes.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L94-L94)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/search/global. [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)
2. The system checks the entered data (Id must match the required format; Source ids must pass its custom check; Source ids may contain at least 1 items; Source ids may contain at most 100 items; timezone must be a valid IANA timezone; Timezone must be at most 64 characters long; Timezone must be a valid IANA timezone; Timezone must be at most 100 characters long; Timezone must be at least 1 characters long; Content types may contain at most 20 items; Limit must be at most 100; Query must be at most 1000 characters long; Query must be at least 1 characters long; Q must be at most 200 characters long; Source ids may contain at most 32 items; source_ids must be unique; Cursor must be at most 512 characters long; instant filters must include a timezone offset; Q must be at most 300 characters long; Source ids must be at most 32; Cursor must be at most 4096 characters long; Cursor must be at most 60 characters long; Cursor must be at most 1024 characters long; Source ids must be at most 100; Limit must be at most 50; News scope status requires 1 to 32 unique sources; openlibrary_query_invalid; Q must be at most 80 characters long; Q must be at least 2 characters long; Q must be at most 100 characters long; documentQueryBound; Query must be at most 40 characters long; Source ids must be at most 32 characters long; Source ids must be at least 1 characters long; Timezone must pass its custom check; timezone must be a valid IANA zone; Query must be at most 100 characters long; Cursor must be at most 2048 characters long; Limit must be at most 200). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/models.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L110-L110)
3. The system checks that the request does not break this rule: A positive actor ID is required; A valid workspace and membership role are required; A positive membership revision is required; A session digest is required; instant filters must include a timezone offset. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system recalculates excerpt, ranked chunk id. [search/public.py:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1012-L1012) [search/public.py:941-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L941-L941)
5. The system reads Goal, Task, WorkspaceShare. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718) [tasks/public.py:760-760](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L760-L760)
6. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Search query must contain non-whitespace characters" when the search query is empty or contains only whitespace [search/routes.py:112-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L112-L116) | Search query must contain non-whitespace characters |  | [BR-GOA-98](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a workspace context [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) | invariant violated: unexpected type for workspace |  | [BR-GOA-97](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "Remote search requires current source-generation fences" when the destination is remote and no current source-generation fences are supplied [search/public.py:1050-1051](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1050-L1051) | Remote search requires current source-generation fences |  | [BR-GOA-58](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "Workspace owner required" when the requester is a member and the search destination is not local or source generation fences are provided [search/public.py:1053-1054](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1053-L1054) | Workspace owner required |  | [BR-GOA-87](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E18 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E19 | Rejected with "invariant violated: unexpected type for scope" when the caller's scope is not a workspace context [search/public.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L140-L141) | invariant violated: unexpected type for scope |  | [BR-GEN-2706](fn-rules--cap-gen) |
| E20 | Rejected with "Owner scope has no share grants" when the caller's role is owner [workspaces/public.py:679-680](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L679-L680) | Owner scope has no share grants |  | [BR-GEN-3458](fn-rules--cap-gen) |
| E21 | Rejected with "Cursor does not match this query" when the cursor's scope does not match, its offset is negative or beyond the maximum, or it does not re-encode to the same cursor [core/pagination.py:147-153](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L147-L153) | Cursor does not match this query |  | [BR-GOA-64](fn-rules--cap-3f0d8680) |
| E22 | Rejected with "Saved endpoint is denied by deployment network policy" when the saved endpoint is denied by deployment network policy [search/public.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L775-L776) | Saved endpoint is denied by deployment network policy |  | [BR-GOA-57](fn-rules--cap-3f0d8680) |
| E23 | Rejected with "No permitted active embedding generation" when the embedding generation is missing, its dimensions or mapping is missing, or the policy does not allow embeddings [search/public.py:777-783](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L777-L783) | No permitted active embedding generation |  | [BR-GOA-65](fn-rules--cap-3f0d8680) |
| E24 | Rejected with "Previous generation has no recorded embedding provider" when the generation is a previous generation and no embedding provider is recorded for it [search/public.py:792-793](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L792-L793) | Previous generation has no recorded embedding provider |  | [BR-GOA-101](fn-rules--cap-3f0d8680) |
| E25 | Rejected with "Previous generation has no recorded embedding provider" when the previous generation has no recorded embedding provider or no recorded dimensions [indexing/_common.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_common.py#L371-L372) | Previous generation has no recorded embedding provider |  | [BR-GOA-66](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2706](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3458](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4244](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-516](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen), [BR-GEN-592](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-637](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-05](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-08](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-102](fn-rules--cap-3f0d8680), [BR-GOA-104](fn-rules--cap-3f0d8680), [BR-GOA-105](fn-rules--cap-3f0d8680), [BR-GOA-116](fn-rules--cap-3f0d8680), [BR-GOA-118](fn-rules--cap-3f0d8680), [BR-GOA-120](fn-rules--cap-3f0d8680), [BR-GOA-122](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-145](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-16](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-35](fn-rules--cap-3f0d8680), [BR-GOA-36](fn-rules--cap-3f0d8680), [BR-GOA-40](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-56](fn-rules--cap-3f0d8680), [BR-GOA-57](fn-rules--cap-3f0d8680), [BR-GOA-58](fn-rules--cap-3f0d8680), [BR-GOA-60](fn-rules--cap-3f0d8680), [BR-GOA-64](fn-rules--cap-3f0d8680), [BR-GOA-65](fn-rules--cap-3f0d8680), [BR-GOA-66](fn-rules--cap-3f0d8680), [BR-GOA-71](fn-rules--cap-3f0d8680), [BR-GOA-72](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-GOA-85](fn-rules--cap-3f0d8680), [BR-GOA-86](fn-rules--cap-3f0d8680), [BR-GOA-87](fn-rules--cap-3f0d8680), [BR-GOA-89](fn-rules--cap-3f0d8680), [BR-GOA-90](fn-rules--cap-3f0d8680), [BR-GOA-92](fn-rules--cap-3f0d8680), [BR-GOA-94](fn-rules--cap-3f0d8680), [BR-GOA-95](fn-rules--cap-3f0d8680), [BR-GOA-97](fn-rules--cap-3f0d8680), [BR-GOA-98](fn-rules--cap-3f0d8680), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-31](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69), [BR-WOR-01](fn-rules--cap-eeecd959) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)

#### Open Questions

- +27 more in the rule catalogue [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)
- flow may be incomplete [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91)


> Coverage: the analysed code path for this use case is incomplete.


### UC-GOA-11: View news stories

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-11 | The system reads WorkspaceShare. | User with workspace observer read access | GET /api/v1/stories | inferred [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |

> Note: +4 more in the rule catalogue [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)
> Note: flow may be incomplete [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  participant d1 as Data NewsObservation , Topic
  participant d2 as Data WorkspaceShare
  a1->>s1: View news stories
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Invalid story filter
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
  Note over s1: 21 more exceptions: see table
```

[news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)

#### Preconditions

- Requires workspace observer read. [news/routes.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L94-L94)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/stories. [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)
2. The system validates the request filters against the configured rules, including identifier format, source list size and uniqueness, cursor length, result limit, and search text length. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/models.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L110-L110)
3. The system confirms that the acting user ID is positive, the session digest is present, source IDs are unique, and story dates and cursor timestamps include a timezone. [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36) [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28)
4. The system reads the news observations and topics that the user is allowed to see. [stories/_member.py:131-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L131-L135) [news/topics.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L619-L619)
5. The system recalculates complete, progress, score. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [news/relevance.py:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/relevance.py#L357-L357)
6. The system reads the workspace share records that determine which stories the user may access. [workspaces/public.py:707-718](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L707-L718)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Invalid story filter". [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36)  | 422: Invalid story filter |  | [BR-GEN-3894](fn-rules--cap-gen), [BR-GEN-2076](fn-rules--cap-gen), [BR-GOA-93](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680), [BR-GOA-53](fn-rules--cap-3f0d8680), [BR-GEN-808](fn-rules--cap-gen), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-GOA-83](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | Rejected with "date_from must be earlier than date_to" when both a start date and an end date are given and the start date is not earlier than the end date [stories/_read.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L62-L63) | date_from must be earlier than date_to |  | [BR-GOA-62](fn-rules--cap-3f0d8680) |
| E17 | Rejected with "Story cursor timestamps must include a timezone" when a story cursor timestamp does not include a timezone [news/schemas.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L326-L327) | Story cursor timestamps must include a timezone |  | [BR-GOA-119](fn-rules--cap-3f0d8680) |
| E18 | Rejected with "Cursor source IDs must be unique" when the resolved source snapshot in the cursor contains a repeated source ID [news/schemas.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L318-L319) | Cursor source IDs must be unique |  | [BR-GOA-81](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "Workspace owner required" when a topic or entity filter is set by a caller who is not the owner or workspace owner [stories/_member.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L115-L116) | Workspace owner required |  | [BR-GOA-63](fn-rules--cap-3f0d8680) |
| E20 | Rejected with "Owner scope has no share grants" when the caller's role is owner [workspaces/public.py:679-680](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L679-L680) | Owner scope has no share grants |  | [BR-GEN-3458](fn-rules--cap-gen) |
| E21 | Rejected when no live topic matches the requested topic [news/topics.py:627-628](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L627-L628) | topic missing |  | [BR-GOA-115](fn-rules--cap-3f0d8680) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E23 | Rejected when the draft source name is blank (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202) | error | Enter a source name.  [en-us/sources.json:1016-1016](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1016-L1016) | [BR-GEN-749](fn-rules--cap-gen) |
| E24 | Rejected when the source type is missing or set to 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204) | error |  | [BR-GEN-797](fn-rules--cap-gen) |
| E25 | Rejected when the request token is no longer the current one (code editor_closed) [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) | dom exception | Source created. Configuration can be saved and enabled separately. [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) [en-us/sources.json:1013-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1013-L1013) | [BR-GEN-744](fn-rules--cap-gen) |

- Internal checks: BR-GOA-103, BR-GOA-117 [stories/_cursors.py:44-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L44-L54) [stories/_cursors.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L40-L41)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-196](fn-rules--cap-gen), [BR-GEN-2076](fn-rules--cap-gen), [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3458](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3894](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen), [BR-GEN-592](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-01](fn-rules--cap-3f0d8680), [BR-GOA-06](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-103](fn-rules--cap-3f0d8680), [BR-GOA-115](fn-rules--cap-3f0d8680), [BR-GOA-117](fn-rules--cap-3f0d8680), [BR-GOA-119](fn-rules--cap-3f0d8680), [BR-GOA-135](fn-rules--cap-3f0d8680), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-147](fn-rules--cap-3f0d8680), [BR-GOA-17](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-32](fn-rules--cap-3f0d8680), [BR-GOA-37](fn-rules--cap-3f0d8680), [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-48](fn-rules--cap-3f0d8680), [BR-GOA-53](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-62](fn-rules--cap-3f0d8680), [BR-GOA-63](fn-rules--cap-3f0d8680), [BR-GOA-81](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-GOA-93](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-31](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69), [BR-WOR-01](fn-rules--cap-eeecd959) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)

#### Open Questions

- +4 more in the rule catalogue [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)
- flow may be incomplete [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91)


> Coverage: the analysed code path for this use case is incomplete.


### UC-GOA-06: Delete goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-06 | The system deletes Goal. | User with workspace write access | User with workspace write access starts "Delete goal" on Goals gadget | inferred [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |

- Side effects (conditional): replay head, ReplayRecord [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

> Note: +6 more in the rule catalogue [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Goals gadget
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Delete goal
  u1->>s1: Delete goal
  s1->>s1: checks
  s1->>d1: deletes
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
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 21 more exceptions: see table
```

[goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

#### Preconditions

- Requires workspace write. [goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148)

#### Main Flow

1. A user with workspace write access starts the delete goal action from the Goals gadget. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
2. The system checks the request and the current workspace state before any change is made. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system deletes the Goal record. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)
4. The system calculates the excess, the final sequence, and the floor target for the remaining items. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
5. The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | Rejected with "Admin workspace access is read-only" when the workspace is locked and the caller holds admin read-only access to it [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E16 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | Rejected when the dashboard record is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GEN-3366](fn-rules--cap-gen) |
| E18 | If the goal has been changed since the expected revision, the system stops the action and reports a goal conflict. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)  | 409: goal conflict |  | [BR-GOA-68](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680) |
| E19 | Rejected with "A linked task revision counter is exhausted" when any linked task's revision counter has reached its maximum [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)  | 409: A linked task revision counter is exhausted |  | [BR-GOA-54](fn-rules--cap-3f0d8680) |
| E20 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)  | 422: A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E22 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)  | 422: Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E25 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)  | 422: Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |


#### Postconditions

- The system deletes the Goal record. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)
- The system may create, delete, or update the replay head and ReplayRecord entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3366](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-54](fn-rules--cap-3f0d8680), [BR-GOA-68](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

#### Open Questions

- +6 more in the rule catalogue [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)



### UC-GOA-14: Update goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-14 | The system updates Goal. | User with workspace write access | User with workspace write access starts "Update goal" on Goals gadget | inferred [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |

- Side effects (conditional): replay head, ReplayRecord [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

> Note: +14 more in the rule catalogue [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Goals gadget
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>u1: Update goal
  u1->>s1: Update goal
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
  s1-->>u1: goal patch must contain at least one mu…
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

#### Preconditions

- Requires workspace write. [goals/routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L127-L127)

#### Main Flow

1. A user with workspace write access starts the update goal action from the Goals gadget. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)
2. The system checks that the goal update includes at least one field to change besides the expected revision. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system recalculates goal progress. [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
4. The system updates the goal record with the new values. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)
5. The system calculates any excess replay entries, the final replay sequence, and the replay floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
6. The system may create, delete, or update the replay head and replay records for the goal. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "goal patch must contain at least one mutation field" when the goal patch contains only the expected revision and no mutation field [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | goal patch must contain at least one mutation field |  | [BR-GOA-61](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E8 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | Rejected with "Admin workspace access is read-only" when the workspace is locked and the caller holds admin read-only access to it [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E17 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E18 | Rejected when the dashboard record is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GEN-3366](fn-rules--cap-gen) |
| E19 | If the expected revision does not match the current goal revision, the system reports a goal conflict and does not apply the update. [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661)  | 409: goal conflict |  | [BR-GOA-100](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680) |
| E20 | Rejected with "title cannot be cleared" when the patch includes a title field set to empty [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670)  | 422: title cannot be cleared |  | [BR-GOA-50](fn-rules--cap-3f0d8680) |
| E21 | Rejected with "status cannot be cleared" when the update clears the goal status [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)  | 422: status cannot be cleared |  | [BR-GOA-125](fn-rules--cap-3f0d8680) |
| E22 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E23 | Rejected with "A goal may link at most 100 unique milestone tasks" when more than 100 milestone task IDs are linked, or the linked task IDs contain duplicates [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943)  | 422: A goal may link at most 100 unique milestone tasks |  | [BR-GOA-82](fn-rules--cap-3f0d8680) |
| E24 | Rejected with "Historical task links must also be present in the milestone list" when the retained historical task links are not all in the milestone list [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945)  | 422: Historical task links must also be present in the milestone list |  | [BR-GOA-99](fn-rules--cap-3f0d8680) |
| E25 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the milestone task links do not exactly match the requested task set, or any linked task is deleted without being listed in the allowed deleted tasks [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965)  | 422: Milestone task links must identify live tasks or existing tombstone history for this goal |  | [BR-GOA-107](fn-rules--cap-3f0d8680) |


#### Postconditions

- The system updates the goal record with the new values. [goals/public.py:716-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L716-L722)
- The system may create, delete, or update the replay head and replay records for the goal. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1469](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3366](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-100](fn-rules--cap-3f0d8680), [BR-GOA-107](fn-rules--cap-3f0d8680), [BR-GOA-125](fn-rules--cap-3f0d8680), [BR-GOA-141](fn-rules--cap-3f0d8680), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-18](fn-rules--cap-3f0d8680), [BR-GOA-50](fn-rules--cap-3f0d8680), [BR-GOA-61](fn-rules--cap-3f0d8680), [BR-GOA-69](fn-rules--cap-3f0d8680), [BR-GOA-74](fn-rules--cap-3f0d8680), [BR-GOA-82](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-GOA-99](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

#### Open Questions

- +14 more in the rule catalogue [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)



### UC-GOA-08: Generate brief

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-08 | Create a daily brief for the user's workspace from the first run setup screen. | User (not determined) | User (not determined) chooses "Generate brief" on First run setup | inferred [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI First run setup
  participant s1 as System
  participant x1 as POST /api/v1/briefs/generate
  a1->>u1: Generate brief
  u1->>s1: Generate brief
  s1->>x1: POST /api/v1/briefs/generate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)

#### Main Flow

1. The user chooses Generate brief on the First run setup screen. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)
2. The system sends the brief generation request to the backend service. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the reply reports a failure and, if it does, stops and returns the reported error. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends the brief generation request to the backend service. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)



### UC-GOA-09: Generate daily brief

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-09 | A user requests a new daily brief for the current workspace and receives either the generated result or an error if the request fails or the workspace has changed. | User (not determined) | User (not determined) chooses "Generate brief" on Daily brief | inferred [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Daily brief
  participant s1 as System
  participant x1 as POST /api/v1/briefs/generate
  a1->>u1: Generate brief
  u1->>s1: Generate daily brief
  s1->>x1: POST /api/v1/briefs/generate
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)

#### Main Flow

1. The user, whose role is not determined, chooses the Generate brief label on the Daily brief screen. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)
2. The system submits a request to generate the brief. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response reports a failure and, if it does, dispatches failure events and returns an error built from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits a request to generate the brief. [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65)



### UC-GOA-03: Create goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-03 | The system creates Goal. | User with workspace write access | User with workspace write access starts "Create goal" on the screen | inferred [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |

- Side effects (conditional): replay head, ReplayRecord [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

> Note: +7 more in the rule catalogue [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data ReplayHead , ReplayRecord
  a1->>s1: Create goal
  s1->>s1: checks
  s1->>d1: creates
  opt may writes ReplayHead , Replay…
  s1->>d2: writes
  end
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break rejected
  s1-->>a1: Milestone IDs must be unique
  end
  break rejected
  s1-->>a1: A new goal cannot link tasks before it…
  end
  break rejected
  s1-->>a1: A goal may contain at most 100 mileston…
  end
  Note over s1: 21 more exceptions: see table
```

[goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

#### Preconditions

- Requires workspace write. [goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90)

#### Main Flow

1. A user with workspace write access starts the create goal action. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)
2. The system checks that milestone IDs are unique. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system creates the goal record. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)
4. The system calculates the excess, final sequence, floor, and progress values. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
5. The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) | Milestone IDs must be unique |  | [BR-GOA-80](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "A new goal cannot link tasks before it exists" when any milestone in the new goal is already linked to a task [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)  | 422: A new goal cannot link tasks before it exists |  | [BR-GOA-52](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "A goal may contain at most 100 milestone and entity references" when the combined count of milestones and entity references exceeds 100 [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)  | 422: A goal may contain at most 100 milestone and entity references |  | [BR-GOA-78](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E12 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E17 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E18 | Rejected with "Admin workspace access is read-only" when the workspace is locked and the caller holds admin read-only access to it [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E19 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E20 | Rejected with "Entity must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: Entity must identify current canonical entities |  | [BR-GEN-1469](fn-rules--cap-gen) |
| E21 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)  | 422: A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E22 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E23 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)  | 422: Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |


#### Postconditions

- The system creates the goal record. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)
- The system may create, delete, or update replay head and replay record entries. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1469](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-30](fn-rules--cap-3f0d8680), [BR-GOA-33](fn-rules--cap-3f0d8680), [BR-GOA-43](fn-rules--cap-3f0d8680), [BR-GOA-46](fn-rules--cap-3f0d8680), [BR-GOA-52](fn-rules--cap-3f0d8680), [BR-GOA-78](fn-rules--cap-3f0d8680), [BR-GOA-80](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

#### Open Questions

- +7 more in the rule catalogue [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)



### UC-GOA-22: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-22 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | inferred [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Action refresh current goal
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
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
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 14 more exceptions: see table
```

[goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Action refresh current goal. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "Goal not found". [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)  | 404: Goal not found | You do not have permission to view this owner record.  [en-us/taskGoal.json:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L167-L167) | [BR-GOA-67](fn-rules--cap-3f0d8680) |
| E17 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E18 | If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  | 422: Linked task lookup requires at most 100 unique IDs |  | [BR-GOA-83](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-67](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



### UC-GOA-19: View/Search daily brief evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-19 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search daily brief evidence" on Shared briefs | inferred [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75) |

> Note: flow may be incomplete [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75)

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Shared briefs
  participant s1 as System
  a1->>u1: View/Search DailyBriefEvidence
  u1->>s1: View/Search DailyBriefEvidence
  s1->>s1: checks user id
  s1->>s1: checks workspace id, role
  s1->>s1: checks membership revision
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
  Note over s1: 14 more exceptions: see table
```

[dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:807-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L807-L807)

#### Main Flow

1. User with workspace observer read access starts "View/Search daily brief evidence" on Shared briefs. [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75)
2. The system checks that the request does not break this rule: A positive actor ID is required. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
3. The system checks that the request does not break this rule: A valid workspace and membership role are required. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
4. The system checks that the request does not break this rule: A positive membership revision is required. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
5. The system validates the request. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Brief lock page exceeds its bound". [dashboard/briefs.py:501-502](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L501-L502) | Brief lock page exceeds its bound |  | [BR-GOA-76](fn-rules--cap-3f0d8680) |
| E13 | If the condition is not met, the system shows "invariant violated: item.document_id must not be None". [dashboard/_brief_evidence.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L115-L116) | invariant violated: item.document_id must not be None |  | [BR-GOA-73](fn-rules--cap-3f0d8680) |
| E14 | If the condition is not met, the system shows "timezone must be a valid IANA timezone". [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29)  | 422: timezone must be a valid IANA timezone |  | [BR-GOA-121](fn-rules--cap-3f0d8680) |
| E15 | If the condition is not met, the system shows "invariant violated: unexpected type for scope". [dashboard/routes.py:820-821](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L820-L821) | invariant violated: unexpected type for scope |  | [BR-GEN-2706](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "A PublicationFence is required". [core/publication.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/publication.py#L24-L25) | A PublicationFence is required |  | [BR-OTH-169](fn-rules--cap-d0941e68) |
| E17 | If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E18 | If the condition is not met, the system shows "Locked brief support validation requires its original access fence". (only when `lock`) [dashboard/_brief_evidence.py:268-270](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L268-L270) | Locked brief support validation requires its original access fence |  | [BR-GOA-51](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2706](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-121](fn-rules--cap-3f0d8680), [BR-GOA-126](fn-rules--cap-3f0d8680), [BR-GOA-127](fn-rules--cap-3f0d8680), [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-21](fn-rules--cap-3f0d8680), [BR-GOA-22](fn-rules--cap-3f0d8680), [BR-GOA-51](fn-rules--cap-3f0d8680), [BR-GOA-59](fn-rules--cap-3f0d8680), [BR-GOA-73](fn-rules--cap-3f0d8680), [BR-GOA-76](fn-rules--cap-3f0d8680), [BR-GOA-79](fn-rules--cap-3f0d8680), [BR-GOA-91](fn-rules--cap-3f0d8680), [BR-OTH-169](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75)

#### Open Questions

- flow may be incomplete [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75)


> Coverage: the analysed code path for this use case is incomplete.


### UC-GOA-17: View/Search daily brief evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-17 | not stated | User with owner workspace read and workspace observer read access | User with owner workspace read and workspace observer read access starts "View/Search daily brief evidence" on First run setup | inferred [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11) |

> Note: +7 more in the rule catalogue [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)
> Note: flow may be incomplete [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)

```mermaid
sequenceDiagram
  participant a1 as User with owner workspace read and work…
  participant u1 as UI First run setup
  participant s1 as System
  participant d1 as Data Goal , NewsObservation , Notificat…
  a1->>u1: View/Search DailyBriefEvidence
  u1->>s1: View/Search DailyBriefEvidence
  s1->>s1: checks
  s1->>d1: reads
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: timezone must be a valid IANA timezone
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 21 more exceptions: see table
```

[dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)

#### Preconditions

- Requires account, owner workspace read, workspace observer read. [dashboard/routes.py:780-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L780-L780) [news/topics.py:1132-1132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L1132-L1132)

#### Main Flow

1. User with owner workspace read and workspace observer read access starts "View/Search daily brief evidence" on First run setup. [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)
2. The system checks that the request does not break this rule: source_ids must be unique; Story cursor timestamps must include a timezone; Cursor source IDs must be unique; instant filters must include a timezone offset. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system recalculates day relation. [dashboard/context.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/context.py#L51-L51)
4. The system reads Goal, News observation, Notification, Task, Topic. [stories/_member.py:131-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L131-L135) [news/topics.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L619-L619)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "timezone must be a valid IANA timezone". [dashboard/daily_schemas.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/daily_schemas.py#L28-L29)  | 422: timezone must be a valid IANA timezone |  | [BR-GOA-121](fn-rules--cap-3f0d8680), [BR-GOA-120](fn-rules--cap-3f0d8680) |
| E3 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "Admin workspace access is read-only". [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97) | Admin workspace access is read-only |  | [BR-GEN-966](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E18 | If the condition is not met, the system shows "invalid observation time window". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106) | invalid observation time window |  | [BR-GEN-3513](fn-rules--cap-gen) |
| E19 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E20 | If the condition is not met, the system shows "Story dates must include a timezone". [news/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L35-L36) | Story dates must include a timezone |  | [BR-GEN-3894](fn-rules--cap-gen) |
| E21 | If the condition is not met, the system shows "source_ids must be unique". [news/schemas.py:27-28](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L27-L28) | source_ids must be unique |  | [BR-GEN-2076](fn-rules--cap-gen) |
| E22 | If the condition is not met, the system shows "date_from must be earlier than date_to". [stories/_read.py:62-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_read.py#L62-L63) | date_from must be earlier than date_to |  | [BR-GOA-62](fn-rules--cap-3f0d8680) |
| E23 | If the condition is not met, the system shows "Story cursor timestamps must include a timezone". [news/schemas.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L326-L327) | Story cursor timestamps must include a timezone |  | [BR-GOA-119](fn-rules--cap-3f0d8680) |
| E24 | If the condition is not met, the system shows "Cursor source IDs must be unique". [news/schemas.py:318-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L318-L319) | Cursor source IDs must be unique |  | [BR-GOA-81](fn-rules--cap-3f0d8680) |
| E25 | If the condition is not met, the system shows "Workspace owner required". [stories/_member.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_member.py#L115-L116) | Workspace owner required |  | [BR-GOA-63](fn-rules--cap-3f0d8680) |

- Internal checks: BR-GOA-103, BR-GOA-117 [stories/_cursors.py:44-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L44-L54) [stories/_cursors.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/stories/_cursors.py#L40-L41)

#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2076](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-325](fn-rules--cap-gen), [BR-GEN-3513](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3894](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-591](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-594](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-966](fn-rules--cap-gen), [BR-GOA-01](fn-rules--cap-3f0d8680), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-GOA-06](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-103](fn-rules--cap-3f0d8680), [BR-GOA-11](fn-rules--cap-3f0d8680), [BR-GOA-115](fn-rules--cap-3f0d8680), [BR-GOA-117](fn-rules--cap-3f0d8680), [BR-GOA-118](fn-rules--cap-3f0d8680), [BR-GOA-119](fn-rules--cap-3f0d8680), [BR-GOA-120](fn-rules--cap-3f0d8680), [BR-GOA-121](fn-rules--cap-3f0d8680), [BR-GOA-126](fn-rules--cap-3f0d8680), [BR-GOA-127](fn-rules--cap-3f0d8680), [BR-GOA-134](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-37](fn-rules--cap-3f0d8680), [BR-GOA-38](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-51](fn-rules--cap-3f0d8680), [BR-GOA-62](fn-rules--cap-3f0d8680), [BR-GOA-63](fn-rules--cap-3f0d8680), [BR-GOA-79](fn-rules--cap-3f0d8680), [BR-GOA-81](fn-rules--cap-3f0d8680), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)

#### Open Questions

- +7 more in the rule catalogue [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)
- flow may be incomplete [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11)


> Coverage: the analysed code path for this use case is incomplete.


### UC-GOA-18: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-18 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Goals gadget | inferred [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Goals gadget
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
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
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 17 more exceptions: see table
```

[goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Goals gadget. [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "Cursor must be unpadded". [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23)  | 422: Cursor must be unpadded |  | [BR-GEN-808](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "Cursor is not canonical URL-safe base64". [core/pagination.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L25-L26)  | 422: Cursor is not canonical URL-safe base64 |  | [BR-OTH-66](fn-rules--cap-d0941e68) |
| E18 | If the condition is not met, the system shows "Cursor must contain a timestamp and UUID". [core/pagination.py:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L28-L33)  | 422: Cursor must contain a timestamp and UUID |  | [BR-OTH-191](fn-rules--cap-d0941e68) |
| E19 | If the condition is not met, the system shows "Cursor timestamp must include a timezone". [core/pagination.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L36-L37)  | 422: Cursor timestamp must include a timezone |  | [BR-OTH-237](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E21 | If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  | 422: Linked task lookup requires at most 100 unique IDs |  | [BR-GOA-83](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-144](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)



### UC-GOA-21: View/Search Task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-21 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Task" on Tasks gadget | inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Tasks gadget
  participant s1 as System
  a1->>u1: View/Search Task
  u1->>s1: View/Search Task
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks value
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Invalid task filters
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 17 more exceptions: see table
```

[tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)

#### Preconditions

- Requires workspace observer read. [tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66)

#### Main Flow

1. User with workspace observer read access starts "View/Search Task" on Tasks gadget. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: instant filters must include a timezone offset. [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
5. The system validates the request. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Invalid task filters". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [tasks/routes.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L99) | 422: Invalid task filters |  | [BR-GOA-118](fn-rules--cap-3f0d8680) |
| E3 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E17 | If the condition is not met, the system shows "timezone must be a valid IANA timezone". [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: timezone must be a valid IANA timezone |  | [BR-GOA-120](fn-rules--cap-3f0d8680) |
| E18 | If the condition is not met, the system shows "Cursor must be unpadded". [core/pagination.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L22-L23) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Cursor must be unpadded |  | [BR-GEN-808](fn-rules--cap-gen) |
| E19 | If the condition is not met, the system shows "Cursor is not canonical URL-safe base64". [core/pagination.py:25-26](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L25-L26) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Cursor is not canonical URL-safe base64 |  | [BR-OTH-66](fn-rules--cap-d0941e68) |
| E20 | If the condition is not met, the system shows "Cursor must contain a timestamp and UUID". [core/pagination.py:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L28-L33) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Cursor must contain a timestamp and UUID |  | [BR-OTH-191](fn-rules--cap-d0941e68) |
| E21 | If the condition is not met, the system shows "Cursor timestamp must include a timezone". [core/pagination.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/pagination.py#L36-L37) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Cursor timestamp must include a timezone |  | [BR-OTH-237](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-321](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-491](fn-rules--cap-gen), [BR-GEN-808](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-118](fn-rules--cap-3f0d8680), [BR-GOA-120](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-15](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OTH-191](fn-rules--cap-d0941e68), [BR-OTH-237](fn-rules--cap-d0941e68), [BR-OTH-66](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29)



### UC-GOA-20: Review current task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-20 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Review current task" on Task list | inferred [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Task list
  participant s1 as System
  a1->>u1: Review current task
  u1->>s1: Review current task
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
  s1-->>u1: Instance operator identity is required
  end
  Note over s1: 12 more exceptions: see table
```

[tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Preconditions

- Requires workspace observer read. [tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140)

#### Main Flow

1. User with workspace observer read access opens Task list and chooses "Review current task". [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E15 | If the condition is not met, the system shows "The configured multi-workspace feature flag must be a boolean". [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E16 | If the condition is not met, the system shows "Task not found". [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found |  | [BR-GOA-110](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GOA-110](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Test Scenarios

- [Test Scenarios: Owner goal, task, and dashboard planning](fn-tests--cap-3f0d8680) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| Context picker [chat/chat-context-bar.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L156-L156) | — |
| First run setup [dashboard/first-run-setup.tsx:45-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/first-run-setup.tsx#L45-L109) | — |
| Goals gadget  | — |
| Notification bell trigger  | — |
| Notification items select  | — |
| Shared briefs [dashboard/brief-sharing.tsx:75-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L75-L108) | — |
| Task form  | — |
| Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |
| Tasks gadget [gadgets/tasks-gadget.tsx:26-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/tasks-gadget.tsx#L26-L99) | — |
| Action refresh current goal  | — |

### Task form

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task form</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Editing revision {revision}</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Task title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Task description must be at most 10000 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Goal reference ID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity reference IDs</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Entity_ids must contain at most 100 unique IDs</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Status</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Date-only deadline</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Due instant (ISO 8601 with Z or offset)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Due_at must include a timezone offset</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Update task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep my draft and use current revision {revision}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Create task</span></div></div></div>

[tasks/task-form.tsx:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L53-L54) [tasks/task-form.tsx:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L57-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title * | text | BR-GEN-646 | — |
| Description | text | BR-GEN-137 | — |
| Goal reference ID | text | — | — |
| Entity reference IDs | text | BR-GEN-158 | — |
| Status | select | — | — |
| Date-only deadline | date | — | — |
| Due instant (ISO 8601 with Z or offset) | text | BR-GOA-12 | — |
| Update task | button (primary) | — | [UC-GOA-16](fn-uc--UC-GOA-16) |
| Load current task | button | `refreshing` | — |
| Keep my draft and use current revision {revision} | button | — | — |
| Cancel | button | — | — |
| Create task | button | — | [UC-GOA-04](fn-uc--UC-GOA-04) |

### Context picker

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Context picker</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Search your documents and choose up to {max} to ground this chat. Only the passage that matched your search is used. Local-only documents can&#x27;t be sent to cloud models.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Search documents</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Add selected</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Preview text for {title}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Remove context: {label}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Add context</span></div></div></div>

[chat/chat-context-bar.tsx:156-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L156-L156) [chat/chat-context-bar.tsx:159-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-context-bar.tsx#L159-L166)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Search documents | text | — | — |
| Add selected | button (primary) | — | [UC-GOA-13](fn-uc--UC-GOA-13) |
| Cancel | button | — | — |
| Preview text for {title} | button | — | — |
| Remove context: {label} | button | — | — |
| Add context | button | `items.length < MAX_ITEMS` | — |

### Task list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task list</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Task views</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Mark {title} {state}</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Review current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Previous page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Next owner page</span></div></div></div>

[tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) [tasks/task-list.tsx:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L107-L108)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Task views | select | — | — |
| Mark {title} {state} | checkbox | — | — |
| Retry | button | — | — |
| Review current task | button | — | — |
| Previous page | button | — | — |
| Next owner page | button | — | — |

### First run setup

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>First run setup</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Create your owner account</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Generate brief</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Connect a source</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pick topics</span></div></div></div>

[dashboard/first-run-setup.tsx:45-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/first-run-setup.tsx#L45-L109) [dashboard/first-run-setup.tsx:92-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/first-run-setup.tsx#L92-L94)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Generate brief | button (primary) | `generate.isPending` | UC-GOA-08 |
| Connect a source | button | — | — |
| Pick topics | button | — | — |

## Data

```mermaid
erDiagram
  e1["DailyBriefEvidence"] {
    uuid id
    uuid brief_id
    int fact_ref
    str fact_kind
    str fact_id
    str fact_hash
    int support_index
    uuid document_id
  }
  e2["Goal"] {
    UUID workspace_id
    UUID id
    int owner_id
    str title
    str description
    str desired_outcome
    date deadline
    str status "state"
  }
  e3["NewsObservation"] {
    UUID workspace_id
    UUID id
    UUID story_id
    UUID document_id
    UUID document_version_id
    UUID chunk_id
    UUID source_id
    int source_generation
  }
  e4["Notification"] {
    UUID workspace_id
    UUID id
    int owner_id
    str dedupe_key
    str kind
    str title
    dictstr params
    str body
  }
  e5["ReplayHead"] {
    UUID workspace_id
    int user_id
    UUID epoch
    int sequence
    int floor_sequence
    datetime updated_at
  }
  e6["Task"] {
    string id
    number owner_id
    string title
    string description
    TaskStatus status "state"
    string due_date
    string due_at
    string completed_at
  }
  e6 }o--o| e2 : "goal"
  %% {
```

[dashboard/models.py:349-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L349-L396) [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## Rules

The business rules of this feature are listed in [Business Rules: Owner goal, task, and dashboard planning](fn-rules--cap-3f0d8680): 123 validation, 10 state, 16 calculation, 4 integrity [news/schemas.py:324-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L324-L328) [providers/gutendex.py:182-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/gutendex.py#L182-L183).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-05 | `current_context` [dashboard/routes.py:753-754](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L753-L754) |
| UC-GOA-10 | `global_search` [search/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L90-L91) |
| UC-GOA-11 | `list_stories_route` [news/routes.py:90-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L90-L91) |
| UC-GOA-01 | `NotificationBell` [notifications/notification-bell.tsx:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L107-L107) |
| UC-GOA-02 | `NotificationItems` [notifications/notification-bell.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/notifications/notification-bell.tsx#L79-L81) |
| UC-GOA-06 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-07 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-GOA-14 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-15 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-16 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-08 | `generateBrief` [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |
| UC-GOA-09 | `generateBrief` [dashboard/daily-api.ts:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L65-L65) |
| UC-GOA-03 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-12 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| UC-GOA-13 | `searchDocuments` [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) |
| UC-GOA-04 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-22 | — [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-19 | — [dashboard/daily-api.ts:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L75-L75) |
| UC-GOA-17 | — [dashboard/daily-api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/daily-api.ts#L60-L60) [news/api.ts:11-11](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L11-L11) |
| UC-GOA-18 | — [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| UC-GOA-21 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) |
| UC-GOA-20 | — [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
