# Goal and task management for owners

## What It Is For

The goal and task management feature lets owners turn strategic direction into concrete work inside the web app. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) Owners can create strategic goals, view and search them, update them, and delete them. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

```mermaid
flowchart LR
  u1["Delete goal"]
  a1("User with workspace write access")
  e1[("Goal")]
  u2["Update goal"]
  u3["Create goal"]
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
| UC-GOA-03 | Update goal | The system updates Goal. | User with workspace write access chooses "Edit goal" on Goal detail | [Open](fn-uc--UC-GOA-03) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | Create goal | The system creates Goal. | User with workspace write access starts "Create goal" on the screen | [Open](fn-uc--UC-GOA-01) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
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

- [Test Scenarios: Goal and task management for owners](fn-tests--cap-3f0d8680) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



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

- [Test Scenarios: Goal and task management for owners](fn-tests--cap-3f0d8680) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)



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

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task form</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Editing revision {revision}</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Task title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Description must be at most 10000 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Goal reference ID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity reference IDs</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Entity_ids must contain at most 100 unique IDs</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Status</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Date-only deadline</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Due instant (ISO 8601 with Z or offset)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Due_at must include a timezone offset</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Update task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep my draft and use current revision {revision}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Create task</span></div></div></div>

[tasks/task-form.tsx:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L53-L54) [tasks/task-form.tsx:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L57-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title | text | BR-TAS-18 | — |
| Description | text | BR-TAS-02 | — |
| Goal reference ID | text | — | — |
| Entity reference IDs | text | BR-TAS-06 | — |
| Status | select | — | — |
| Date-only deadline | date | — | — |
| Due instant (ISO 8601 with Z or offset) | text | BR-TAS-03 | — |
| Update task | button (primary) | — | [UC-TAS-05](fn-uc--UC-TAS-05) |
| Load current task | button | `refreshing` | — |
| Keep my draft and use current revision {revision} | button | — | — |
| Cancel | button | — | — |
| Create task | button | — | [UC-TAS-02](fn-uc--UC-TAS-02) |

### Task list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task list</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Task views</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Mark {title} {state}</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Mark {title} {state}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Review current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Previous page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Next owner page</span></div></div></div>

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

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Milestones</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Back</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh current goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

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

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal list</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Goals</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Previous page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Next owner page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">New goal</span></div></div></div>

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

The business rules of this feature are listed in [Business Rules: Goal and task management for owners](fn-rules--cap-3f0d8680): 21 validation, 1 state, 2 calculation, 1 integrity [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-02 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-03 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-01 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-05 | — [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-04 | — [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
