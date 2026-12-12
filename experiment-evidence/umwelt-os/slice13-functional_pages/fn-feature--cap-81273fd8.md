# Owner task and goal management

## What It Is For

Edits are checked against revision numbers, so the system can detect and handle conflicting changes. Owners can also track goals through lists, detail views, and create and edit forms. They can review AI-proposed plans and accept them, which creates new tasks for the owner. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) The feature covers several task actions: creating a task, updating a task, marking a task with a new state, and deleting a task. [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) Task descriptions can be at most 10,000 characters. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) Task cursors can be at most 512 characters. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) Due dates must include a time zone offset. [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) Date-and-time filters must also include a time zone offset. [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168) A single filter can reference at most 100 unique IDs. [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) Goal updates must include an expected revision of at least 1. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) The records do not describe how AI-proposed plans are generated, only that owners review and accept them. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79)

```mermaid
flowchart LR
  u1["Delete task"]
  a1("User with workspace write access")
  e1[("Goal")]
  e2[("Task")]
  u2["Mark a task with a new state"]
  u3["Update task"]
  u4["Accept AI-proposed plan"]
  u5["Create owner task"]
  u6["View / search Task list"]
  a2("User with workspace observer read access")
  a1 --> u1
  u1 -->|"R/U"| e1
  u1 -->|"U"| e2
  a1 --> u2
  u2 -->|"R/U"| e1
  u2 -->|"U"| e2
  a1 --> u3
  u3 -->|"R/U"| e1
  u3 -->|"U"| e2
  a1 --> u4
  u4 -->|"C"| e2
  a1 --> u5
  u5 -->|"R/U"| e1
  u5 -->|"C"| e2
  a2 --> u6
  u6 -.->|"R"| e2
```

[tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Who Uses It

- Signed-in user
- User

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-TAS-03 | Delete task | The system updates Task. | User with workspace write access chooses "Delete task" on Task detail | [Open](fn-uc--UC-TAS-03) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-04 | Mark a task with a new state | The system updates Task. | User with workspace write access chooses "Mark {title} {state}" on Task list | [Open](fn-uc--UC-TAS-04) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-05 | Update task | The system updates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-TAS-05) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | Accept AI-proposed plan | The system creates Task. | User with workspace write access chooses "Accept plan" on Proposal review | [Open](fn-uc--UC-TAS-01) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-02 | Create owner task | The system creates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-TAS-02) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-06 | View/Search Task |  | User with workspace observer read access starts "View/Search Task" on Task list | below [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-TAS-06: View/Search Task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-06 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Task" on Task list | inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Task list
  participant s1 as System
  a1->>u1: View/Search Task
  u1->>s1: View/Search Task
  s1->>s1: checks value
  s1->>s1: validates the request
  s1->>s1: checks filter timezone
  s1-->>u1: result
  break rejected
  s1-->>u1: instant filters must include a timezone…
  end
  break rejected
  s1-->>u1: timezone must be a valid IANA timezone
  end
  break task missing
  s1-->>u1: task missing
  end
```

[tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Preconditions

- Requires workspace observer read. [tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66) [tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140)

#### Main Flow

1. User with workspace observer read access opens Task list and chooses "['Review current task', 'fetch tasks']". [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system checks that the request does not break this rule: instant filters must include a timezone offset. [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
3. The system validates the request. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
4. The system checks that the request does not break this rule: timezone must be a valid IANA timezone. [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
5. The system verifies task. [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "instant filters must include a timezone offset". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) | instant filters must include a timezone offset |  | [BR-TAS-48](fn-rules--cap-81273fd8) |
| E2 | If the condition is not met, the system shows "timezone must be a valid IANA timezone". [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) | timezone must be a valid IANA timezone |  | [BR-TAS-49](fn-rules--cap-81273fd8) |
| E3 | If the condition is not met, the request is rejected (task missing). [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) | task missing |  | [BR-TAS-41](fn-rules--cap-81273fd8) |


#### Business Rules

[BR-TAS-01](fn-rules--cap-81273fd8), [BR-TAS-04](fn-rules--cap-81273fd8), [BR-TAS-05](fn-rules--cap-81273fd8), [BR-TAS-11](fn-rules--cap-81273fd8), [BR-TAS-12](fn-rules--cap-81273fd8), [BR-TAS-13](fn-rules--cap-81273fd8), [BR-TAS-15](fn-rules--cap-81273fd8), [BR-TAS-17](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8), [BR-TAS-48](fn-rules--cap-81273fd8), [BR-TAS-49](fn-rules--cap-81273fd8) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80)

#### Test Scenarios

- [Test Scenarios: Owner task and goal management](fn-tests--cap-81273fd8) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| Proposal review  | — |
| Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |

### Task list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task list</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Task views</div><select disabled style="width:100%;box-sizing:border-box"><option>…</option></select></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Mark {title} {state}</div><input type=checkbox disabled></div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Mark {title} {state}</button><button disabled style="margin-right:6px;padding:4px 10px;">Retry</button><button disabled style="margin-right:6px;padding:4px 10px;">Review current task</button><button disabled style="margin-right:6px;padding:4px 10px;">Previous page</button><button disabled style="margin-right:6px;padding:4px 10px;">Next owner page</button></div></div></div>

[tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) [tasks/task-list.tsx:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L107-L108)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Task views | select | — | — |
| Mark {title} {state} | checkbox | — | — |
| Mark {title} {state} | button (primary) | `!(isAdminViewer \|\| toggleMutation.isPending)` | [UC-TAS-04](fn-uc--UC-TAS-04) |
| Retry | button | — | — |
| Review current task | button | — | — |
| Previous page | button | — | — |
| Next owner page | button | — | — |

### Proposal review

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Proposal review</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Proposed milestones ({count})</div><div style="font-weight:700;margin:4px 0">Proposed tasks ({count})</div><div style="font-weight:700;margin:4px 0">Review proposed plan</div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Accept plan</button><button disabled style="margin-right:6px;padding:4px 10px;">Load current goal</button><button disabled style="margin-right:6px;padding:4px 10px;">Confirm acceptance</button><button disabled style="margin-right:6px;padding:4px 10px;">Close</button><button disabled style="margin-right:6px;padding:4px 10px;">Retry</button></div></div></div>

[goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [goals/proposal-review.tsx:119-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L119-L121)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Accept plan | button (primary) | — | [UC-TAS-01](fn-uc--UC-TAS-01) |
| Load current goal | button | — | — |
| Confirm acceptance | button | `!pending && confirmationReady(confirmation, goalId, ownerVerified, current)` | — |
| Close | button | — | — |
| Retry | button | — | — |

## Data

```mermaid
erDiagram
  e1["Task"] {
    string id
    number owner_id
    string title
    string description
    TaskStatus status "state"
    string due_date
    string due_at
    string completed_at
  }
```

[tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Owner task and goal management](fn-rules--cap-81273fd8): 50 validation, 3 state, 7 calculation [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80).

## Traceability

| Use case | Code |
|---|---|
| UC-TAS-03 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-TAS-04 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-05 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-TAS-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-TAS-02 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-TAS-06 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
