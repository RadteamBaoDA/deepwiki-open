# Persistence model representing an actionable owner task.

## What It Is For



```mermaid
flowchart LR
  u1["delete task"]
  a1("User with workspace write access")
  e1[("Task")]
  u2["Mark title state Task list"]
  u3["update task Task form"]
  u4["accept plan Task"]
  u5["create task"]
  e2[("Goal")]
  u6["View / search Task list"]
  a2("User with workspace observer read access")
  a1 --> u1
  u1 -->|"U"| e1
  a1 --> u2
  u2 -->|"U"| e1
  a1 --> u3
  u3 -->|"U"| e1
  a1 --> u4
  u4 -->|"C"| e1
  a1 --> u5
  u5 -->|"U"| e2
  u5 -->|"C"| e1
  a2 --> u6
  u6 -.->|"R"| e1
```

[apps/web/src/modules/tasks/api.ts:85-85]() [apps/web/src/modules/tasks/api.ts:72-72]()

## Who Uses It

- User with workspace write access
- User with workspace observer read access [apps/web/src/modules/tasks/api.ts:85-85]() [apps/web/src/modules/tasks/api.ts:72-72]()

## Use Cases

| Id | Use case | Trigger | Page |
|---|---|---|---|
| UC-TAS-03 | delete task | User with workspace write access chooses "Delete task" on Task detail | [Open](fn-uc--UC-TAS-03) [apps/web/src/modules/tasks/api.ts:85-85]() |
| UC-TAS-04 | Mark {title} {state} (Task list) | User with workspace write access chooses "Mark {title} {state}" on Task list | [Open](fn-uc--UC-TAS-04) [apps/web/src/modules/tasks/api.ts:72-72]() |
| UC-TAS-05 | update task (Task form) | User with workspace write access submits Task form | [Open](fn-uc--UC-TAS-05) [apps/web/src/modules/tasks/api.ts:72-72]() |
| UC-TAS-01 | accept plan Task | User with workspace write access chooses "Accept plan" on Proposal review | [Open](fn-uc--UC-TAS-01) [apps/web/src/modules/goals/api.ts:79-79]() |
| UC-TAS-02 | create task | User with workspace write access submits Task form | [Open](fn-uc--UC-TAS-02) [apps/web/src/modules/tasks/api.ts:60-60]() |
| UC-TAS-06 | View/Search Task | User with workspace observer read access starts "View/Search Task" on Task list | [Open](fn-uc--UC-TAS-06) [apps/web/src/modules/tasks/api.ts:29-29]() [apps/web/src/modules/tasks/api.ts:34-34]() |

## Screens

| Screen | Route |
|---|---|
| Proposal review  | — |
| Task detail  | — |
| Task list [apps/web/src/modules/tasks/task-list.tsx:83-99]() | — |

### Task list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task list</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Task views</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Mark {title} {state}</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Mark {title} {state}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Review current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Previous page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Next owner page</span></div></div></div>

[apps/web/src/modules/tasks/task-list.tsx:83-99]() [apps/web/src/modules/tasks/task-list.tsx:107-108]()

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

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Proposal review</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Proposed milestones ({count})</div><div style="font-weight:700;margin:4px 0">Proposed tasks ({count})</div><div style="font-weight:700;margin:4px 0">Review proposed plan</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Accept plan</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Confirm acceptance</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Close</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[apps/web/src/modules/goals/proposal-review.tsx:315-317]() [apps/web/src/modules/goals/proposal-review.tsx:119-121]()

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Accept plan | button (primary) | — | [UC-TAS-01](fn-uc--UC-TAS-01) |
| Load current goal | button | — | — |
| Confirm acceptance | button | `!pending && confirmationReady(confirmation, goalId, ownerVerified, current)` | — |
| Close | button | — | — |
| Retry | button | — | — |

### Task detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task detail</span></div><div style="padding:12px"><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Review and use revision {revision} for delete</span></div></div></div>

[apps/web/src/modules/tasks/task-detail.tsx:107-109]() [apps/web/src/modules/tasks/task-detail.tsx:104-106]()

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Delete task | button (primary) | — | [UC-TAS-03](fn-uc--UC-TAS-03) |
| Edit task | button | `disabled` | — |
| Refresh current task | button | — | — |
| Review and use revision {revision} for delete | button | — | — |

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

[apps/web/src/modules/tasks/types.ts:9-23]()

## Rules

The business rules of this feature are listed in [Business Rules: Persistence model representing an actionable owner task.](fn-rules--cap-81273fd8): 45 validation, 2 state, 5 calculation [modules/tasks/schemas.py:160-160]() [modules/tasks/routes.py:80-80]().

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-3 | Which business capability do the labels of cap-81273fd8 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-TAS-03 | `deleteTask` [apps/web/src/modules/tasks/api.ts:85-85]() |
| UC-TAS-04 | `updateTask` [apps/web/src/modules/tasks/api.ts:72-72]() |
| UC-TAS-05 | `updateTask` [apps/web/src/modules/tasks/api.ts:72-72]() |
| UC-TAS-01 | `acceptPlan` [apps/web/src/modules/goals/api.ts:79-79]() |
| UC-TAS-02 | `createTask` [apps/web/src/modules/tasks/api.ts:60-60]() |
| UC-TAS-06 | — [apps/web/src/modules/tasks/api.ts:29-29]() [apps/web/src/modules/tasks/api.ts:34-34]() |
