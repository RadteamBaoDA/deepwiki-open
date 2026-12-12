# Owner goal and task management

## What It Is For

The Owner goal and task management feature lets owners create, view, update, and delete their goals and tasks in the web app. Owners can also review and accept plans proposed by AI as part of the goals module. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) When a goal is created, the system validates it, stores it, and calculates its progress value. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) Goal titles must be between 1 and 500 characters long. [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) Each goal can contain up to 100 milestones. [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) Milestone titles must be at most 500 characters long. [goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) Progress is limited to a value from 0 to 100. [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) Users with workspace write access can change a goal's details and progress, and the feature prevents conflicting edits from overwriting one another. [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) Owners can delete goals. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) Owners can search and view goals. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) Task updates use revision-based conflict handling to manage competing changes. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) Proposed tasks in an AI plan must pass a custom check. [goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306)

```mermaid
flowchart LR
  u1["Delete goal"]
  a1("User with workspace write access")
  e1[("Goal")]
  u2["Update goal"]
  u3["Create owner goal"]
  u4["View / search Action refresh current go…"]
  a2("User with workspace observer read access")
  u5["View / search Goal list"]
  a1 --> u1
  u1 -->|"D"| e1
  a1 --> u2
  u2 -->|"U"| e1
  a1 --> u3
  u3 -->|"C"| e1
  a2 --> u4
  u4 -.->|"R"| e1
  a2 --> u5
  u5 -.->|"R"| e1
```

[goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56)

## Who Uses It

- Signed-in user
- User

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-GOA-02 | Delete goal | The system deletes Goal. | User with workspace write access chooses "Delete goal" on Goal detail | [Open](fn-uc--UC-GOA-02) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-03 | Update goal |  | User with workspace write access chooses "Edit goal" on Goal detail | [Open](fn-uc--UC-GOA-03) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | Create owner goal |  | User with workspace write access starts "Create owner goal" on the screen | [Open](fn-uc--UC-GOA-01) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-05 | View/Search Goal |  | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | below [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-04 | View/Search Goal |  | User with workspace observer read access starts "View/Search Goal" on Goal list | below [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |

### UC-GOA-05: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-05 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | inferred [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Action refresh current goal
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
  s1->>s1: checks goal
  s1->>s1: checks task ids
  s1-->>u1: result
  break goal missing
  s1-->>u1: goal missing
  end
  break rejected
  s1-->>u1: Linked task lookup requires at most 100…
  end
```

[goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Action refresh current goal. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
2. The system verifies goal. [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)
3. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
4. The system checks that the request does not break this rule: Linked task lookup requires at most 100 unique IDs. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (goal missing). [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) | goal missing |  | [BR-GOA-12](fn-rules--cap-3f0d8680) |
| E2 | If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) | Linked task lookup requires at most 100 unique IDs |  | [BR-GEN-71](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-71](fn-rules--cap-gen), [BR-GOA-12](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680) [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

#### Test Scenarios

- [Test Scenarios: Owner goal and task management](fn-tests--cap-3f0d8680) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



### UC-GOA-04: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-04 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Goal list | inferred [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Goal list
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
  s1->>s1: checks task ids
  s1-->>u1: result
  break rejected
  s1-->>u1: Linked task lookup requires at most 100…
  end
```

[goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Goal list. [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
2. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
3. The system checks that the request does not break this rule: Linked task lookup requires at most 100 unique IDs. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) | Linked task lookup requires at most 100 unique IDs |  | [BR-GEN-71](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-71](fn-rules--cap-gen), [BR-GOA-24](fn-rules--cap-3f0d8680) [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

#### Test Scenarios

- [Test Scenarios: Owner goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)



## Screens

| Screen | Route |
|---|---|
| Goal detail  | — |
| Goal list  | — |
| Task detail  | — |
| Task form  | — |
| Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |
| Action refresh current goal  | — |

### Task form

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task form</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Editing revision {revision}</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title *</div><input disabled style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Title must be between 1 and 500 characters long</div><div style="font-size:11px;opacity:.7">Goal title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><input disabled style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Description must be at most 10000 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Goal reference ID</div><input disabled style="width:100%;box-sizing:border-box"></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity reference IDs</div><input disabled style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Entity_ids must contain at most 100 unique IDs</div><div style="font-size:11px;opacity:.7">Entity ids must be at most 100</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Status</div><select disabled style="width:100%;box-sizing:border-box"><option>…</option></select><div style="font-size:11px;opacity:.7">Status must pass its custom check</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Date-only deadline</div><input disabled placeholder="yyyy-mm-dd" style="width:100%;box-sizing:border-box"></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Due instant (ISO 8601 with Z or offset)</div><input disabled style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Due_at must include a timezone offset</div><div style="font-size:11px;opacity:.7">DueInstantOffsetRequired</div></div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Update task</button><button disabled style="margin-right:6px;padding:4px 10px;">Load current task</button><button disabled style="margin-right:6px;padding:4px 10px;">Keep my draft and use current revision {revision}</button><button disabled style="margin-right:6px;padding:4px 10px;">Cancel</button><button disabled style="margin-right:6px;padding:4px 10px;">Create owner task</button></div></div></div>

[tasks/task-form.tsx:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L53-L54) [tasks/task-form.tsx:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L57-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title * | text | BR-GEN-28, BR-GOA-06, BR-TAS-18, BR-TAS-19 +6 | — |
| Description | text | BR-TAS-02 | — |
| Goal reference ID | text | — | — |
| Entity reference IDs | text | BR-TAS-06, BR-GEN-109 | — |
| Status | select | BR-GEN-112 | — |
| Date-only deadline | date | — | — |
| Due instant (ISO 8601 with Z or offset) | text | BR-TAS-03, BR-GEN-09 | — |
| Update task | button (primary) | — | [UC-TAS-05](fn-uc--UC-TAS-05) |
| Load current task | button | `refreshing` | — |
| Keep my draft and use current revision {revision} | button | — | — |
| Cancel | button | — | — |
| Create owner task | button | — | [UC-TAS-02](fn-uc--UC-TAS-02) |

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

### Goal detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Milestones</div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Delete goal</button><button disabled style="margin-right:6px;padding:4px 10px;">Open task</button><button disabled style="margin-right:6px;padding:4px 10px;">Back</button><button disabled style="margin-right:6px;padding:4px 10px;">Edit goal</button><button disabled style="margin-right:6px;padding:4px 10px;">Refresh current goal</button><button disabled style="margin-right:6px;padding:4px 10px;">Retry</button></div></div></div>

[goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Delete goal | button (primary) | `disabledConfirm \|\| writesPending \|\| !deleteIntent \|\| deleteIntent.id !== current?.id` | [UC-GOA-02](fn-uc--UC-GOA-02) |
| Open task | button | — | — |
| Back | button | — | — |
| Edit goal | button | `disabled` | [UC-GOA-03](fn-uc--UC-GOA-03) |
| Refresh current goal | button | `disabled` | — |
| Retry | button | `!liveGoal.isFetching` | — |

### Goal list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal list</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Goals</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;">Retry</button><button disabled style="margin-right:6px;padding:4px 10px;">Previous page</button><button disabled style="margin-right:6px;padding:4px 10px;">Next owner page</button><button disabled style="margin-right:6px;padding:4px 10px;">New goal</button></div></div></div>

[goals/goal-list.tsx:80-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L80-L82) [goals/goal-list.tsx:131-133](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L131-L133)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retry | button | — | — |
| Previous page | button | `disabled={fetching}` | — |
| Next owner page | button | `disabled={fetching}` | — |
| New goal | button | — | — |

## Data

```mermaid
erDiagram
  e1["Goal"] {
    UUID workspace_id
    UUID id
    int owner_id
    str title
    str description
    str desired_outcome
    date deadline
    str status "state"
  }
  e2["Task"] {
    string id
    number owner_id
    string title
    string description
    TaskStatus status "state"
    string due_date
    string due_at
    string completed_at
  }
  e2 }o--|| e1 : "goal"
  %% {
```

[goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112) [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Owner goal and task management](fn-rules--cap-3f0d8680): 21 validation, 1 state, 2 calculation, 1 integrity [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-02 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-03 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-05 | — [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-04 | — [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
