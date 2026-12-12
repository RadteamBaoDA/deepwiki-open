# Manage connected sources and knowledge workspace

## What It Is For

Built-in sources can be listed, added, and resumed from one place. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) When a request refers to a source that cannot be found, the system rejects it rather than changing anything, which protects the consistency of the workspace. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

```mermaid
flowchart LR
  u1["Record browser job event"]
  a1("Signed-in user")
  e1[("BrowserReadJob")]
  e2[("RemoteHeavyGuard")]
  e3[("AuthSession , Owner , RemoteHeavyGuard")]
  u2["Remove highlight rule"]
  a2("User with workspace write access")
  u3["Clear source list filter"]
  u4["Cancel preset picker selection"]
  u5["Clear filter"]
  u6["Handle browser read requests"]
  u7["Update a chat to-do item"]
  a3("Visitor")
  e4[("ChatTodo")]
  e5[("Owner")]
  u8["Recover failed browser read job dispatch"]
  a4("User not determined")
  u9["Replace the chat to-do list"]
  e6[("ChatTodo")]
  u10["View / search Todos panel"]
  u11["View / search Feed gadget"]
  a5("User with workspace observer read access")
  a1 --> u1
  u1 -->|"U"| e1
  u1 -->|"C/R"| e2
  u1 -.->|"R"| e3
  a2 --> u2
  a2 --> u3
  a2 --> u4
  a2 --> u5
  a1 --> u6
  a3 --> u7
  u7 -->|"U"| e4
  u7 -.->|"R"| e5
  a4 --> u8
  u8 -->|"U"| e1
  u8 -->|"R/U"| e2
  a3 --> u9
  u9 -.->|"R"| e5
  u9 -->|"U"| e6
  a4 --> u10
  u10 -.->|"R"| e4
  u10 -.->|"R"| e5
  a5 --> u11
```

[tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUT2-07 | Record browser job event |  | POST /api/v1/browser-control/jobs/{job_id}/event | [Open](fn-uc--UC-AUT2-07) [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| UC-AUT2-03 | Remove highlight rule | The system checks that the request does not break this rule: Source not found. | User with workspace write access chooses "Remove highlight rule" on Datasource picker | below [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-04 | Clear source list filter | The system checks that the request does not break this rule: Source not found. | User with workspace write access chooses "Clear filter" on Source list | below [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-05 | Cancel preset picker selection | The system checks that the request does not break this rule: Source not found. | User with workspace write access chooses "Cancel" on Preset picker | below [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-06 | Clear filter | The system checks that the request does not break this rule: Source not found. | User with workspace write access chooses "Clear filter" on Builtin pick step | below [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-01 | Handle browser read requests | The system calls POST /jobs/{payload.job_id}/event. | Signed-in user starts "Handle browser read requests" on Handle browser read | [Open](fn-uc--UC-AUT2-01) [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
| UC-AUT2-08 | Update a chat to-do item | The system updates Chat To-Do Item. | Visitor chooses "Show tasks" on Todo item | [Open](fn-uc--UC-AUT2-08) [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
| UC-AUT2-02 | Recover failed browser read job dispatch |  | User (not determined) starts "Recover failed browser read job dispatch" on Handle browser read | [Open](fn-uc--UC-AUT2-02) [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
| UC-AUT2-09 | Replace the chat to-do list | The system creates/deletes Chat To-Do Item. | Visitor chooses "Show tasks" on Use todo actions add | [Open](fn-uc--UC-AUT2-09) [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
| UC-AUT2-10 | View/Search chat todo |  | User (not determined) chooses "Show tasks" on Todos panel | below [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) |
| UC-AUT2-11 | Load more |  | User with workspace observer read access chooses "Load more" on Feed gadget | below [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) |

### UC-AUT2-03: Remove highlight rule

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-03 | The system checks that the request does not break this rule: Source not found. | User with workspace write access | User with workspace write access chooses "Remove highlight rule" on Datasource picker | inferred [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Datasource picker
  participant s1 as System
  a1->>u1: Remove highlight rule
  u1->>s1: Remove highlight rule
  s1->>s1: checks is stale
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

#### Preconditions

- Requires workspace write. [sources/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L226-L226)

#### Main Flow

1. A user with workspace write access chooses Remove highlight rule in the datasource picker. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks whether the operation was found and rejects the request with "Source not found" if it was not. [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239)
4. The system checks whether the source exists and rejects the request with "Source not found" if it does not; otherwise it returns no content. [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "Source not found" when the requested source is not found [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263) | Source not found |  | [BR-GEN-3645](fn-rules--cap-gen) |
| E10 | Rejected with "Source not found" when the operation is missing (only when `with_data`) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) | Source not found |  | [BR-AUT2-30](fn-rules--cap-262f19d2) |


#### Business Rules

[BR-AUT2-30](fn-rules--cap-262f19d2), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)



### UC-AUT2-04: Clear source list filter

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-04 | The system checks that the request does not break this rule: Source not found. | User with workspace write access | User with workspace write access chooses "Clear filter" on Source list | inferred [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Source list
  participant s1 as System
  a1->>u1: Clear filter
  u1->>s1: Clear source list filter
  s1->>s1: checks is stale
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

#### Preconditions

- Requires workspace write. [sources/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L226-L226)

#### Main Flow

1. A user with workspace write access chooses Clear filter on the Source list screen. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: Source not found. [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239)
4. The system checks that the request does not break this rule: Source not found. [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "Source not found" when the requested source is not found [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263) | Source not found |  | [BR-GEN-3645](fn-rules--cap-gen) |
| E10 | Rejected with "Source not found" when the operation is missing (only when `with_data`) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) | Source not found |  | [BR-AUT2-30](fn-rules--cap-262f19d2) |


#### Business Rules

[BR-AUT2-30](fn-rules--cap-262f19d2), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)



### UC-AUT2-05: Cancel preset picker selection

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-05 | The system checks that the request does not break this rule: Source not found. | User with workspace write access | User with workspace write access chooses "Cancel" on Preset picker | inferred [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Preset picker
  participant s1 as System
  a1->>u1: Cancel
  u1->>s1: Cancel preset picker selection
  s1->>s1: checks is stale
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

#### Preconditions

- Requires workspace write. [sources/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L226-L226)

#### Main Flow

1. The user with workspace write access chooses Cancel in the Preset picker. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: Source not found. [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239)
4. The system checks that the request does not break this rule: Source not found. [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "Source not found" when the requested source is not found [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263) | Source not found |  | [BR-GEN-3645](fn-rules--cap-gen) |
| E10 | Rejected with "Source not found" when the operation is missing (only when `with_data`) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) | Source not found |  | [BR-AUT2-30](fn-rules--cap-262f19d2) |


#### Business Rules

[BR-AUT2-30](fn-rules--cap-262f19d2), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)



### UC-AUT2-06: Clear filter

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-06 | The system checks that the request does not break this rule: Source not found. | User with workspace write access | User with workspace write access chooses "Clear filter" on Builtin pick step | inferred [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Builtin pick step
  participant s1 as System
  a1->>u1: Clear filter
  u1->>s1: Clear filter
  s1->>s1: checks is stale
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  break rejected
  s1-->>u1: A valid workspace and positive revision…
  end
  Note over s1: 6 more exceptions: see table
```

[sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)

#### Preconditions

- Requires workspace write. [sources/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L226-L226)

#### Main Flow

1. A user with workspace write access chooses Clear filter from the builtin pick step. [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: Source not found. [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239)
4. The system checks that the request does not break this rule: Source not found. [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [sources/routes.py:71-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L71-L72) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |
| E9 | Rejected with "Source not found" when the requested source is not found [sources/routes.py:262-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L262-L263) | Source not found |  | [BR-GEN-3645](fn-rules--cap-gen) |
| E10 | Rejected with "Source not found" when the operation is missing (only when `with_data`) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) | Source not found |  | [BR-AUT2-30](fn-rules--cap-262f19d2) |


#### Business Rules

[BR-AUT2-30](fn-rules--cap-262f19d2), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3645](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [sources/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/routes.py#L238-L239) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523)



### UC-AUT2-10: View/Search chat todo

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-10 | not stated | User (not determined) | User (not determined) chooses "Show tasks" on Todos panel | inferred [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Todos panel
  participant s1 as System
  participant d1 as Data Owner
  a1->>u1: Show tasks
  u1->>s1: View/Search ChatTodo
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
  Note over s1: 2 more exceptions: see table
```

[todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)

#### Main Flow

1. User (not determined) opens Todos panel and chooses "Show tasks". [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "Workspace not found". [chat/scope.py:32-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/scope.py#L32-L33) | Workspace not found |  | [BR-GEN-1264](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "Conversation not found". [chat/todos.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/todos.py#L115-L116) | Conversation not found |  | [BR-GEN-1280](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1264](fn-rules--cap-gen), [BR-GEN-1280](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/dependencies.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/dependencies.py#L89-L90)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36)



### UC-AUT2-11: Load more

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-11 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Load more" on Feed gadget | inferred [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Feed gadget
  participant s1 as System
  a1->>u1: Load more
  u1->>s1: Load more
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:643-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L643-L643)

#### Main Flow

1. User with workspace observer read access opens Feed gadget and chooses "Load more". [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-321](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)

#### Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579)



## Screens

| Screen | Route |
|---|---|
| Share document [knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) | — |
| Todo item  | — |
| Todos panel  | — |
| Handle browser read  | — |
| Feed gadget [gadgets/feed-gadget.tsx:66-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/feed-gadget.tsx#L66-L96) | — |
| Builtin pick step [sources/builtin-sources.tsx:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L370-L371) | — |
| Change password dialog [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |
| Use todo actions add  | — |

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

### Change password dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Change password dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Other signed-in sessions will be signed out. This session stays signed in.</div><div style="font-size:12px;opacity:.7">Use at least 12 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">New password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm new password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Change password</span></div></div></div>

[account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) [account/change-password-dialog.tsx:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L100-L106)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | — | — |
| New password | password | — | — |
| Confirm new password | password | — | — |
| Change password | button (primary) | `!ready \|\| change.isPending` | [UC-AUTH-24](fn-uc--UC-AUTH-24) |

### Share document

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Share document</span></div><div style="padding:12px"><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Share</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Revoke</span></div></div></div>

[knowledge/document-sharing.tsx:128-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L128-L173) [knowledge/document-sharing.tsx:79-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-sharing.tsx#L79-L81)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Share | button (primary) | `!busy` | UC-AUTH-17 |
| Revoke | button | `!busy` | — |

### Todo item

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Todo item</span></div><div style="padding:12px"><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Show tasks</span></div></div></div>

[todos/todos-panel.tsx:287-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/todos-panel.tsx#L287-L294)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Show tasks | button (primary) | — | [UC-AUT2-08](fn-uc--UC-AUT2-08) |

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
  e2["ChatTodo"] {
    UUID id
    UUID workspace_id
    int actor_user_id
    UUID conversation_id
    str title
    str description
    str emoji
    str status "state"
  }
  e3["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e3 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [chat/models.py:357-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L357-L398)

## Rules

The business rules of this feature are listed in [Business Rules: Manage connected sources and knowledge workspace](fn-rules--cap-262f19d2): 37 validation, 10 state [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-9 | Which business capability do the labels of cap-262f19d2 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUT2-07 | `browser_control_event` [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| UC-AUT2-03 | `archiveSource` [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-04 | `archiveSource` [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-05 | `archiveSource` [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-06 | `archiveSource` [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) |
| UC-AUT2-01 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
| UC-AUT2-08 | `patchTodo` [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) |
| UC-AUT2-02 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
| UC-AUT2-09 | `replaceTodos` [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) |
| UC-AUT2-10 | — [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) |
| UC-AUT2-11 | — [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) |
