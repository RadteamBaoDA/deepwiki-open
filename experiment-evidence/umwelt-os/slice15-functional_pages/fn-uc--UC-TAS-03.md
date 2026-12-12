# UC-TAS-03: Delete task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-03 | The system updates Task. | User with workspace write access | User with workspace write access chooses "Delete task" on Task detail | inferred [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

- Side effects (conditional): Goal [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task detail
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data Task
  a1->>u1: Delete task
  u1->>s1: Delete task
  s1->>s1: checks goal id, task id
  s1->>d1: reads
  s1->>s1: checks task
  s1->>s1: checks task revision, expected revision
  s1->>d2: updates
  Note over d2: status set from request
  opt may update Goal
  s1->>d1: updates
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: Task not found
  end
  break rejected
  s1-->>u1: Goal link is missing or foreign
  end
  break task conflict
  s1-->>u1: Task revision is stale no deletion was…
  end
  break rejected
  s1-->>u1: Task revision is stale no deletion was…
  end
  Note over s1: 1 more exceptions: see table
```

[tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Preconditions

- Requires workspace write. [tasks/routes.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L180-L180)

## Main Flow

1. The user with workspace write access chooses to delete the task from the Task detail screen. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
2. The system verifies goal id, task id. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)
3. The system reads the goal that the task belongs to. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
4. The system rejects the request if the task cannot be found. [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816)
5. The system rejects the request if the task's current revision differs from the expected revision, as a stale revision. [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822)
6. The system updates the task record. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)
7. The system sets the task's deletion time to the current UTC time while keeping its status and completion time as history. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
8. The system recalculates the goal progress and the task revision. [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
9. The system may update the goal record when the recalculated goal progress changes. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | The request fails with Task not found when no goal is given and no live task matches the task in the workspace. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found |  | [BR-TAS-26](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8) |
| E2 | Rejected with "Goal link is missing or foreign" when the goals returned by the lookup do not exactly match the goal IDs requested [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign |  | [BR-TAS-50](fn-rules--cap-81273fd8) |
| E3 | Rejected when the task's current revision differs from the expected revision (code stale_revision) [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: task conflict | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-45](fn-rules--cap-81273fd8) |
| E4 | Rejected with "Task revision counter has reached the maximum safe integer limit" when the task's revision counter is at or above the maximum safe integer limit [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task revision counter has reached the maximum safe integer limit | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-46](fn-rules--cap-81273fd8) |
| E5 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision is at or above the maximum safe revision limit [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  | 409: Goal revision counter has reached the maximum safe integer limit | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-TAS-25](fn-rules--cap-81273fd8) |


## Postconditions

- The system updates the task record. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832)
- The system sets the task's deletion time to the current UTC time while keeping its status and completion time as history. [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
- The system may update the goal record when the recalculated goal progress changes. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-07](fn-rules--cap-81273fd8), [BR-TAS-08](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-26](fn-rules--cap-81273fd8), [BR-TAS-41](fn-rules--cap-81273fd8), [BR-TAS-45](fn-rules--cap-81273fd8), [BR-TAS-46](fn-rules--cap-81273fd8), [BR-TAS-50](fn-rules--cap-81273fd8), [BR-TAS-53](fn-rules--cap-81273fd8), [BR-TAS-60](fn-rules--cap-81273fd8) [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)

## Test Scenarios

- [Test Scenarios: Owner task and strategic goal planning](fn-tests--cap-81273fd8) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| S2 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) |
| S3 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S4 | `delete_task` [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| S5 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) |
| S6 | `delete_task` [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) |
| S7 | `delete_task` [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
| S8 | `delete_task` [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S9 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| E2 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E3 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E4 | `delete_task` [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E5 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| UC-TAS-03 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
