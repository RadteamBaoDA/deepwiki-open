# Goal and task planning management

## What It Is For

This feature helps account owners plan their work by managing strategic goals and the actionable tasks that support them. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) Owners can create, view, edit, and delete goals, and they can search and browse goals in list views. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

```mermaid
flowchart LR
  u1["Delete goal"]
  a1("User with workspace write access")
  e1[("Goal")]
  u2["Delete task"]
  e2[("Task")]
  u3["Update goal"]
  u4["Mark task state on task list"]
  u5["Update a task from the task form"]
  u6["Create owner goal"]
  u7["Accept an AI-proposed plan for a goal"]
  u8["Create task"]
  u9["View / search Action refresh current goal"]
  a2("User with workspace observer read access")
  u10["View / search Goal list"]
  u11["View / search Task list"]
  a1 --> u1
  u1 -->|"D"| e1
  a1 --> u2
  u2 -->|"R/U"| e1
  u2 -->|"U"| e2
  a1 --> u3
  u3 -->|"U"| e1
  a1 --> u4
  u4 -->|"R/U"| e1
  u4 -->|"U"| e2
  a1 --> u5
  u5 -->|"R/U"| e1
  u5 -->|"U"| e2
  a1 --> u6
  u6 -->|"C"| e1
  a1 --> u7
  u7 -->|"U"| e1
  u7 -->|"C/R"| e2
  a1 --> u8
  u8 -.->|"R"| e1
  u8 -->|"C"| e2
  a2 --> u9
  u9 -.->|"R"| e1
  a2 --> u10
  u10 -.->|"R"| e1
  a2 --> u11
  u11 -.->|"R"| e2
```

[goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Who Uses It

- Signed-in user
- User

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-GOA-04 | Delete goal | User with workspace write access delete goal (Goal) | User with workspace write access chooses "Delete goal" on Goal detail | [Open](fn-uc--UC-GOA-04) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-05 | Delete task | User with workspace write access delete task (Task) | User with workspace write access chooses "Delete task" on Task detail | [Open](fn-uc--UC-GOA-05) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-GOA-06 | Update goal | User with workspace write access edit goal (Goal) | User with workspace write access chooses "Edit goal" on Goal detail | [Open](fn-uc--UC-GOA-06) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-07 | Mark task state on task list | User with workspace write access mark (title) (state) (Task) | User with workspace write access chooses "Mark (title) (state)" on Task list | [Open](fn-uc--UC-GOA-07) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-08 | Update a task from the task form | The system updates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-GOA-08) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-02 | Create owner goal | The system creates Goal. | User with workspace write access starts "Create owner goal" on the screen | [Open](fn-uc--UC-GOA-02) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-01 | Accept an AI-proposed plan for a goal | User with workspace write access accept plan (Goal) | User with workspace write access chooses "Accept plan" on Proposal review | [Open](fn-uc--UC-GOA-01) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-GOA-03 | Create task | The system creates Task. | User with workspace write access submits Task form | [Open](fn-uc--UC-GOA-03) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-11 | View/Search Goal | View/Search Goal | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | below [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-09 | View/Search Goal | View/Search Goal | User with workspace observer read access starts "View/Search Goal" on Goal list | below [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| UC-GOA-10 | View/Search Task | View/Search Task | User with workspace observer read access starts "View/Search Task" on Task list | below [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

### UC-GOA-11: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-11 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Action refresh current goal | inferred [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Action refresh current goal
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
  s1->>s1: checks
  s1->>s1: checks goal
  s1->>s1: checks task ids
  s1-->>u1: result
  break Goal not found
  s1-->>u1: This goal no longer exists or is unavailable.
  end
```

[goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L108-L108)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Action refresh current goal. [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)
2. The system checks that the request does not break this rule: A goal may contain at most 100 milestone, task, and entity references. [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)
3. The system checks that the request does not break this rule: Goal not found. [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)
4. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
5. The system checks that the request does not break this rule: Linked task lookup requires at most 100 unique IDs. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the goal is not found, the system shows "Goal not found". [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)  | 404: Goal not found | This goal no longer exists or is unavailable.  [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-41](fn-rules--cap-3f0d8680) |

##### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | If the goal's milestones, linked task IDs and entity references together total more than 100, the system shows "A goal may contain at most 100 milestone, task, and entity references". [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-55](fn-rules--cap-3f0d8680) |
| C2 | If the linked task lookup requests more than 100 task IDs, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  | Linked task lookup requires at most 100 unique IDs | [BR-GOA-64](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-41](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-64](fn-rules--cap-3f0d8680) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738)

#### Test Scenarios

- [Test Scenarios: Goal and task planning management](fn-tests--cap-3f0d8680) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424)



### UC-GOA-09: View/Search Goal

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-09 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Goal" on Goal list | inferred [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Goal list
  participant s1 as System
  a1->>u1: View/Search Goal
  u1->>s1: View/Search Goal
  s1->>s1: checks
  s1->>s1: checks task ids
  s1-->>u1: result
```

[goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)

#### Preconditions

- Requires workspace observer read. [goals/routes.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L65-L65)

#### Main Flow

1. User with workspace observer read access starts "View/Search Goal" on Goal list. [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)
2. The system checks that the request does not break this rule: A goal may contain at most 100 milestone, task, and entity references. [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)
3. The system recalculates progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
4. The system checks that the request does not break this rule: Linked task lookup requires at most 100 unique IDs. [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)

#### Alternative and Exception Flows

##### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | If the goal's milestones, linked task IDs and entity references together total more than 100, the system shows "A goal may contain at most 100 milestone, task, and entity references". [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-55](fn-rules--cap-3f0d8680) |
| C2 | If the linked task lookup requests more than 100 task IDs, the system shows "Linked task lookup requires at most 100 unique IDs". [tasks/public.py:916-917](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L916-L917)  | Linked task lookup requires at most 100 unique IDs | [BR-GOA-64](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-64](fn-rules--cap-3f0d8680) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)

#### Test Scenarios

- [Test Scenarios: Goal and task planning management](fn-tests--cap-3f0d8680) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13)



### UC-GOA-10: View/Search Task

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-10 | not stated | User with workspace observer read access | User with workspace observer read access starts "View/Search Task" on Task list | inferred [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |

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
  break Invalid task filters
  s1-->>u1: Invalid task filters
  end
  break timezone must be a valid IANA timezone
  s1-->>u1: timezone must be a valid IANA timezone
  end
  break Task not found
  s1-->>u1: Task not found
  end
```

[tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)

#### Preconditions

- Requires workspace observer read. [tasks/routes.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L66-L66) [tasks/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L140-L140)

#### Main Flow

1. User with workspace observer read access opens Task list and chooses "Review current task or fetch tasks". [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)
2. The system checks that the request does not break this rule: Invalid task filters. [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167)
3. The system validates the request. [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/schemas.py:162-168](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L162-L168)
4. The system checks that the request does not break this rule: timezone must be a valid IANA timezone. [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747)
5. The system checks that the request does not break this rule: Task not found. [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If `value is not None and (value.tzinfo is None or value.utcoffset() is None)`, the system shows "Invalid task filters". [tasks/schemas.py:166-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L166-L167) [tasks/routes.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L99) | 422: Invalid task filters | — | [BR-GOA-89](fn-rules--cap-3f0d8680) |
| E2 | If the condition is not met, the system shows "timezone must be a valid IANA timezone". [tasks/public.py:746-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L746-L747) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: timezone must be a valid IANA timezone | — | [BR-GOA-91](fn-rules--cap-3f0d8680) |
| E3 | If no live task matching the workspace is found, the system shows "Task not found". [tasks/public.py:680-681](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L680-L681) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found | — | [BR-GOA-80](fn-rules--cap-3f0d8680) |


#### Business Rules

[BR-GOA-01](fn-rules--cap-3f0d8680), [BR-GOA-05](fn-rules--cap-3f0d8680), [BR-GOA-06](fn-rules--cap-3f0d8680), [BR-GOA-12](fn-rules--cap-3f0d8680), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680), [BR-GOA-20](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-80](fn-rules--cap-3f0d8680), [BR-GOA-89](fn-rules--cap-3f0d8680), [BR-GOA-91](fn-rules--cap-3f0d8680) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80)

#### Test Scenarios

- [Test Scenarios: Goal and task planning management](fn-tests--cap-3f0d8680) [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34)



## Screens

| Screen | Route |
|---|---|
| Goal detail  | — |
| Goal list  | — |
| Proposal review  | — |
| Task detail  | — |
| Task form  | — |
| Task list [tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) | — |
| Action refresh current goal  | — |

### Task form

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task form</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Editing revision (revision)</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Title must be between 1 and 500 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Description</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Description must be at most 10000 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Goal reference ID</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Entity reference IDs</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Entity_ids must contain at most 100 unique IDs</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Status</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Date-only deadline</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Due instant (ISO 8601 with Z or offset)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Due_at must include a timezone offset</div><div style="font-size:11px;opacity:.7">Due instant offset required</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Update a task from the task form</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Keep my draft and use current revision (revision)</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Create task</span></div></div></div>

[tasks/task-form.tsx:53-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L53-L54) [tasks/task-form.tsx:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L57-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title * | text | BR-GEN-27, BR-GOA-29 | — |
| Description | text | BR-GOA-02 | — |
| Goal reference ID | text | — | — |
| Entity reference IDs | text | BR-GOA-07 | — |
| Status | select | — | — |
| Date-only deadline | date | Disabled when due at is set | — |
| Due instant (ISO 8601 with Z or offset) | text | BR-GOA-03, BR-GOA-04 | — |
| Update a task from the task form | button (primary) | — | [UC-GOA-08](fn-uc--UC-GOA-08) |
| Load current task | button | Disabled when refreshing is set | — |
| Keep my draft and use current revision (revision) | button | — | — |
| Cancel | button | — | — |
| Create task | button | — | [UC-GOA-03](fn-uc--UC-GOA-03) |

### Goal detail

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Goal detail</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Milestones</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Back</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh current goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[goals/goal-detail.tsx:124-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L124-L147) [goals/goal-detail.tsx:56-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L56-L58)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Delete goal | button (primary) | Disabled when `disabledConfirm \|\| writesPending \|\| !deleteIntent \|\| deleteIntent.id !== current?.id \|\| deleteIntent.revision !== current?.revision` | [UC-GOA-04](fn-uc--UC-GOA-04) |
| Open task | button | — | — |
| Back | button | — | — |
| Edit goal | button | Disabled when `disabled` | [UC-GOA-06](fn-uc--UC-GOA-06) |
| Refresh current goal | button | Disabled when `disabled` | — |
| Retry | button | Enabled when live goal is not in progress | — |

### Task list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Task list</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Task views</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Mark (title) (state)</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Review current task</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Previous page</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Next owner page</span></div></div></div>

[tasks/task-list.tsx:83-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L83-L99) [tasks/task-list.tsx:107-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L107-L108)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Task views | select | — | — |
| Mark (title) (state) | checkbox | Disabled when admin viewer is set or toggle mutation is in progress | — |
| Retry | button | — | — |
| Review current task | button | — | — |
| Previous page | button | — | — |
| Next owner page | button | — | — |

### Proposal review

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Proposal review</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Proposed milestones (count)</div><div style="font-weight:700;margin:4px 0">Proposed tasks (count)</div><div style="font-weight:700;margin:4px 0">Review proposed plan</div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Accept plan</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load current goal</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Confirm acceptance</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Close</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[goals/proposal-review.tsx:315-317](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L315-L317) [goals/proposal-review.tsx:119-121](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L119-L121)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Accept plan | button (primary) | — | [UC-GOA-01](fn-uc--UC-GOA-01) |
| Load current goal | button | — | — |
| Confirm acceptance | button | Enabled when `!pending && confirmationReady(confirmation, goalId, ownerVerified, current)` | — |
| Close | button | — | — |
| Retry | button | — | — |

## Field Limits

| Field | Limit | Rule |
|---|---|---|
| description | at most 10000 characters | [BR-GOA-02](fn-rules--cap-3f0d8680) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) |
| expected revision | at most 9007199254740991 | [BR-GOA-08](fn-rules--cap-3f0d8680) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) |
| Goal expected revision | at least 1 | [BR-GOA-09](fn-rules--cap-3f0d8680) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) |
| Goal milestones | at most 100 items | [BR-GOA-17](fn-rules--cap-3f0d8680) [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) |
| Goal title | at most 500 characters | [BR-GOA-24](fn-rules--cap-3f0d8680) [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| Goal title | at least 1 character | [BR-GOA-27](fn-rules--cap-3f0d8680) [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| key | at most 128 characters | [BR-GOA-11](fn-rules--cap-3f0d8680) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412) |
| limit | at most 100 | [BR-GOA-12](fn-rules--cap-3f0d8680) [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) |
| limit | at least 1 | [BR-GOA-13](fn-rules--cap-3f0d8680) [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) |
| position | between 0 &lt;= position &lt; 100 | [BR-GOA-18](fn-rules--cap-3f0d8680) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412) |
| Progress (0–100) | api, db: between 0.0..100.0; ui: between 0-100 | [BR-GOA-19](fn-rules--cap-3f0d8680) [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) |
| Proposal milestone task index | between 0..99 | [BR-GOA-21](fn-rules--cap-3f0d8680) [goals/schemas.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L163-L163) |
| Task cursor | at most 512 characters | [BR-GOA-01](fn-rules--cap-3f0d8680) [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80) |
| Task expected revision | between 1..9007199254740991 | [BR-GOA-10](fn-rules--cap-3f0d8680) [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) |
| Task limit | between 1..100 | [BR-GOA-14](fn-rules--cap-3f0d8680) [tasks/schemas.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L159-L159) |
| Task q | at most 300 characters | [BR-GOA-20](fn-rules--cap-3f0d8680) [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) |
| Task timezone | at most 64 characters | [BR-GOA-23](fn-rules--cap-3f0d8680) [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78) |
| Task title | at most 500 characters | [BR-GOA-25](fn-rules--cap-3f0d8680) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| Task title | at least 1 character | [BR-GOA-28](fn-rules--cap-3f0d8680) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |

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
  e2 }o--o| e1 : "goal"
  %% {
```

[goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112) [tasks/types.ts:9-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/types.ts#L9-L23)

## Rules

The business rules of this feature are listed in [Business Rules: Goal and task planning management](fn-rules--cap-3f0d8680): 92 validation, 3 state, 9 calculation, 1 integrity [tasks/schemas.py:160-160](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L160-L160) [tasks/routes.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L80-L80).

## Traceability

| Use case | Code |
|---|---|
| UC-GOA-04 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| UC-GOA-05 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| UC-GOA-06 | `updateGoal` [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) |
| UC-GOA-07 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-08 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| UC-GOA-02 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| UC-GOA-01 | `acceptPlan` [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| UC-GOA-03 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| UC-GOA-11 | — [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| UC-GOA-09 | — [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) |
| UC-GOA-10 | — [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) |
