# UC-GOA-05: Delete task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-05 | The system updates Task (deleted at). | User with workspace write access | User with workspace write access chooses "Delete task" on Task detail | inferred [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |

- Side effects (conditional): Goal (milestones, progress, revision) when milestones or progress changed [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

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

1. The User with workspace write access chooses Delete task on the Task detail screen. [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)
2. The system confirms that the task is still live in the workspace and, when no goal is linked, rejects the request with "Task not found" if no matching live task exists. [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802)
3. The system reads the Goal that the task belongs to. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
4. The system confirms that the task exists and rejects the request with "Task not found" if it does not. [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816)
5. The system confirms that the task's current revision matches the revision the user expected and rejects the request with the stale_revision state if it does not. [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822)
6. The system marks the task as deleted by recording a deleted-at time, while keeping its status and completion history unchanged. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
7. The system recalculates the goal progress and increases the task revision. [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525)
8. The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If no goal is linked and no live task matches the request in the workspace, the system rejects the request with "Task not found". [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found |  | [BR-GOA-49](fn-rules--cap-3f0d8680), [BR-GOA-84](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "Goal link is missing or foreign" (HTTP 422) when the goals found for the task do not exactly match the requested goal links [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign |  | [BR-GOA-96](fn-rules--cap-3f0d8680) |
| E3 | Rejected when the task revision differs from the expected revision (code stale_revision) [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: task conflict | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-89](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "Task revision counter has reached the maximum safe integer limit" (HTTP 409) when the task revision has reached the maximum safe limit [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task revision counter has reached the maximum safe integer limit | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-90](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal's revision counter has reached the maximum safe limit (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-05) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-07) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-08) (shown as "Goal revision counter has reached the maximum safe integer limit" on UC-GOA-01) [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  | 409: Goal revision counter has reached the maximum safe integer limit | Task revision is stale; no deletion was replayed. [tasks/task-detail.tsx:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L180-L180) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-47](fn-rules--cap-3f0d8680) |


## Postconditions

- The system marks the task as deleted by recording a deleted-at time, while keeping its status and completion history unchanged. [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831)
- The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GOA-08](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-100](fn-rules--cap-3f0d8680), [BR-GOA-104](fn-rules--cap-3f0d8680), [BR-GOA-106](fn-rules--cap-3f0d8680), [BR-GOA-109](fn-rules--cap-3f0d8680), [BR-GOA-47](fn-rules--cap-3f0d8680), [BR-GOA-49](fn-rules--cap-3f0d8680), [BR-GOA-84](fn-rules--cap-3f0d8680), [BR-GOA-89](fn-rules--cap-3f0d8680), [BR-GOA-90](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76)

## Test Scenarios

- [Test Scenarios: Goal and task planning](fn-tests--cap-3f0d8680) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
| S2 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) |
| S3 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S4 | `delete_task` [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| S5 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) |
| S6 | `delete_task` [tasks/public.py:831-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L832) [tasks/public.py:831-831](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L831-L831) |
| S7 | `delete_task` [tasks/public.py:832-832](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L832-L832) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S8 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `delete_task` [tasks/public.py:795-802](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L795-L802) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) [tasks/public.py:815-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L815-L816) |
| E2 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E3 | `delete_task` [tasks/public.py:817-822](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L817-L822) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E4 | `delete_task` [tasks/public.py:823-828](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L823-L828) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E5 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| UC-GOA-05 | `deleteTask` [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) |
