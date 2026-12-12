# Goal

## What It Is For



```mermaid
flowchart LR
  u1["delete goal"]
  a1("User with workspace write access")
  e1[("Goal")]
  u2["update goal"]
  u3["create goal"]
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

[apps/web/src/modules/goals/api.ts:69-69]() [apps/web/src/modules/goals/api.ts:56-56]()

## Who Uses It

- User with workspace write access
- User with workspace observer read access [apps/web/src/modules/goals/api.ts:69-69]() [apps/web/src/modules/goals/api.ts:56-56]()

## Use Cases

| Id | Use case | Trigger | Page |
|---|---|---|---|
| UC-GOA-02 | delete goal | User with workspace write access chooses "Delete goal" on Goal detail | [Open](fn-uc--UC-GOA-02) [apps/web/src/modules/goals/api.ts:69-69]() |
| UC-GOA-03 | update goal | User with workspace write access chooses "Edit goal" on Goal detail | [Open](fn-uc--UC-GOA-03) [apps/web/src/modules/goals/api.ts:56-56]() |
| UC-GOA-01 | create goal | User with workspace write access starts "create goal" on the screen | [Open](fn-uc--UC-GOA-01) [apps/web/src/modules/goals/api.ts:44-44]() |
| UC-GOA-05 | View/Search Goal | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | [Open](fn-uc--UC-GOA-05) [apps/web/src/modules/goals/goal-form.tsx:424-424]() |
| UC-GOA-04 | View/Search Goal | User with workspace observer read access starts "View/Search Goal" on Goal list | [Open](fn-uc--UC-GOA-04) [apps/web/src/modules/goals/api.ts:13-13]() |

## Screens

| Screen | Route |
|---|---|
| Goal detail  | — |
| Goal list  | — |
| Task form  | — |
| Action refresh current goal  | — |

### Task form

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task form</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Editing revision {revision}</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Task title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Description must be at most 10000 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Goal reference ID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity reference IDs</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Entity_ids must contain at most 100 unique IDs</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Status</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Date-only deadline</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Due instant (ISO 8601 with Z or offset)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Due_at must include a timezone offset</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">update task (Task form)</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep my draft and use current revision {revision}</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">create task</span></div></div></div>

[apps/web/src/modules/tasks/task-form.tsx:53-54]() [apps/web/src/modules/tasks/task-form.tsx:57-58]()

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title | text | BR-TAS-18 | — |
| Description | text | BR-TAS-02 | — |
| Goal reference ID | text | — | — |
| Entity reference IDs | text | BR-TAS-06 | — |
| Status | select | — | — |
| Date-only deadline | date | — | — |
| Due instant (ISO 8601 with Z or offset) | text | BR-TAS-03 | — |
| update task (Task form) | button (primary) | — | [UC-TAS-05](fn-uc--UC-TAS-05) |
| Load current task | button | `refreshing` | — |
| Keep my draft and use current revision {revision} | button | — | — |
| Cancel | button | — | — |
| create task | button | — | [UC-TAS-02](fn-uc--UC-TAS-02) |

### Goal detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Milestones</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Back</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh current goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[apps/web/src/modules/goals/goal-detail.tsx:124-147]() [apps/web/src/modules/goals/goal-detail.tsx:56-58]()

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

[apps/web/src/modules/goals/goal-list.tsx:80-82]() [apps/web/src/modules/goals/goal-list.tsx:131-133]()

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

[modules/goals/models.py:30-112]() [apps/web/src/modules/tasks/types.ts:9-23]()

## Rules

The business rules of this feature are listed in [Business Rules: Goal](fn-rules--cap-3f0d8680): 21 validation, 1 state, 2 calculation, 1 integrity [apps/web/src/modules/goals/goal-form.tsx:85-85]() [modules/goals/models.py:58-58]().

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-3f0d8680 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-02 | `deleteGoal` [apps/web/src/modules/goals/api.ts:69-69]() |
| UC-GOA-03 | `updateGoal` [apps/web/src/modules/goals/api.ts:56-56]() |
| UC-GOA-01 | `createGoal` [apps/web/src/modules/goals/api.ts:44-44]() |
| UC-GOA-05 | — [apps/web/src/modules/goals/goal-form.tsx:424-424]() |
| UC-GOA-04 | — [apps/web/src/modules/goals/api.ts:13-13]() |
