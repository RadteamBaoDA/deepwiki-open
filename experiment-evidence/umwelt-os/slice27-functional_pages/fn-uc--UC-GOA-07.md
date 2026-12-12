# UC-GOA-07: Mark task state

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-07 | User with workspace write access mark (title) (state) (Task) | User with workspace write access | User with workspace write access chooses "Mark (title) (state)" on Task list | inferred [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |

- Side effects (conditional): Goal (milestones, progress, revision) when milestones or progress changed [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task list
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data Task
  a1->>u1: Mark title state
  u1->>s1: Mark task state
  s1->>s1: checks model fields set
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: updates
  opt may update Goal
  s1->>d1: updates
  end
  s1-->>u1: result
  break task patch must contain at least one mutation field
  s1-->>u1: Task update failed. Refresh the task and review its current…
  end
  break instant timestamps must include a timezone offset
  s1-->>u1: Task update failed. Refresh the task and review its current…
  end
  break title cannot be cleared
  s1-->>u1: Task update failed. Refresh the task and review its current…
  end
  break status cannot be cleared
  s1-->>u1: Task update failed. Refresh the task and review its current…
  end
  Note over s1: 10 more exceptions: see table
```

[tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Preconditions

- Requires workspace write. [tasks/routes.py:159-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L159-L159)

## Main Flow

1. A user with workspace write access chooses to mark a task with the given state from the task list. [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)
2. The system checks that the request does not break this rule: BR-GOA-78: Rejected with "task patch must contain at least one mutation field" when the patch's model_fields_set is a subset of or equal to {"expected_revision"}. [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71)
3. The system checks that the request does not break this rule: BR-GOA-90: Rejected with "instant timestamps must include a timezone offset" when the due instant or completion instant is set and lacks a timezone offset. [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64)
4. The system checks that the request does not break this rule: BR-GOA-35: Rejected with "title cannot be cleared" when the patch includes a title and the title is empty. [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73)
5. The system receives and accepts the change request. [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49)
6. The system reads the goal linked to the task. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
7. The system calculates the completion time for the task. [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520)
8. The system updates the task with the new state and related changes. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
9. The system calculates the goal's progress from its milestones. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
10. The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "task patch must contain at least one mutation field" when the patch's model_fields_set is a subset of or equal to {"expected_revision"} [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) | 422: "Request validation failed" (detail: "task patch must contain at least one mutation field") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-78](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "instant timestamps must include a timezone offset" when the due instant or completion instant is set and lacks a timezone offset [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) | 422: "Request validation failed" (detail: "instant timestamps must include a timezone offset") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-90](fn-rules--cap-3f0d8680) |
| E3 | The request is rejected when it would clear the task title, with the message "title cannot be cleared". [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) | 422: "Request validation failed" (detail: "title cannot be cleared") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-35](fn-rules--cap-3f0d8680), [BR-GOA-34](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "status cannot be cleared" when the patch includes status and its value is empty [tasks/schemas.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L74-L75) | 422: "Request validation failed" (detail: "status cannot be cleared") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-33](fn-rules--cap-3f0d8680) |
| E5 | The request is rejected when both a due date and a due time are set, with the message "due_date and due_at are mutually exclusive". [tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77) [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) | 422: "Request validation failed" (detail: "due_date and due_at are mutually exclusive") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-74](fn-rules--cap-3f0d8680), [BR-GOA-67](fn-rules--cap-3f0d8680) |
| E6 | Rejected with "entity_ids must contain at most 100 unique IDs" when the linked entity list is set and contains duplicate IDs or more than 100 IDs [tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81) | 422: "Request validation failed" (detail: "entity_ids must contain at most 100 unique IDs") | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-75](fn-rules--cap-3f0d8680) |
| E7 | The request is rejected when the task cannot be found, with the message "Task not found". [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) | 404: Task not found | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-66](fn-rules--cap-3f0d8680), [BR-GOA-80](fn-rules--cap-3f0d8680) |
| E8 | Rejected with "Goal link is missing or foreign" (HTTP 422) when the goals found for the requested goal links are not exactly the goals requested [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-92](fn-rules--cap-3f0d8680) |
| E9 | Rejected with "Task link changed during update" (HTTP 409) when the goal id changed between the first read and the locked read [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Task link changed during update | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-83](fn-rules--cap-3f0d8680) |
| E10 | Rejected with "Expected revision (expected revision) but task is at (revision)" (HTTP 409) when the task's revision differs from the expected revision [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | 409: Expected revision (expected revision) but task is at (revision) | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-84](fn-rules--cap-3f0d8680) |
| E11 | Rejected with "goal_id must identify an active goal owned by this account" (HTTP 422) when the goal is not found [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: goal_id must identify an active goal owned by this account | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-42](fn-rules--cap-3f0d8680) |
| E12 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) when `entities.get_entity_refs(session, list(entity_ids), for_write=True, scope=scope, multi_workspace_enabled=multi_workspace_enabled) raises LookupError` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: entity_ids must identify current canonical entities | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-39](fn-rules--cap-3f0d8680) |
| E13 | Rejected with "completed_at is only valid for a done task" (HTTP 422) when a completion time is supplied for a task whose next status is not 'done' [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: completed_at is only valid for a done task | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-93](fn-rules--cap-3f0d8680) |
| E14 | Rejected with "Goal revision counter has reached the maximum safe integer limit" (HTTP 409) when the goal's current revision is at or above the maximum safe revision limit [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  | 409: Goal revision counter has reached the maximum safe integer limit | Task update failed. Refresh the task and review its current revision before retrying. [tasks/task-list.tsx:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L226-L226) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-44](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "Task revision counter has reached the maximum safe integer limit" (HTTP 409) when the task's stored revision is at or above the maximum revision limit [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) | Task revision counter has reached the maximum safe integer limit | [BR-GOA-86](fn-rules--cap-3f0d8680) |


## Postconditions

- The system updates the task with the new state and related changes. [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639)
- The system may update Goal (milestones, progress, revision) when milestones or progress changed. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GOA-10](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-103](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-28](fn-rules--cap-3f0d8680), [BR-GOA-33](fn-rules--cap-3f0d8680), [BR-GOA-34](fn-rules--cap-3f0d8680), [BR-GOA-35](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-44](fn-rules--cap-3f0d8680), [BR-GOA-66](fn-rules--cap-3f0d8680), [BR-GOA-67](fn-rules--cap-3f0d8680), [BR-GOA-74](fn-rules--cap-3f0d8680), [BR-GOA-75](fn-rules--cap-3f0d8680), [BR-GOA-78](fn-rules--cap-3f0d8680), [BR-GOA-80](fn-rules--cap-3f0d8680), [BR-GOA-83](fn-rules--cap-3f0d8680), [BR-GOA-84](fn-rules--cap-3f0d8680), [BR-GOA-86](fn-rules--cap-3f0d8680), [BR-GOA-90](fn-rules--cap-3f0d8680), [BR-GOA-92](fn-rules--cap-3f0d8680), [BR-GOA-93](fn-rules--cap-3f0d8680), [BR-GOA-99](fn-rules--cap-3f0d8680) [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Test Scenarios

- [Test Scenarios: Goal and Task Management](fn-tests--cap-3f0d8680) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72)

## Traceability

| Item | Code |
|---|---|
| S1 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
| S2 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| S3 | `TaskUpdate.instants_must_be_aware` [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) |
| S4 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) |
| S5 | — [tasks/schemas.py:57-57](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L57-L57) [tasks/schemas.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L49-L49) |
| S6 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S7 | `_apply_task_patch` [tasks/public.py:516-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L516-L520) |
| S8 | `update_task` [tasks/public.py:639-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L639-L639) |
| S9 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S10 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L70-L71) |
| E2 | `TaskUpdate.instants_must_be_aware` [tasks/schemas.py:63-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L63-L64) |
| E3 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:72-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L72-L73) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E4 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:74-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L74-L75) |
| E5 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:76-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L76-L77) [tasks/public.py:613-614](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L613-L614) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E6 | `TaskUpdate.due_fields_are_exclusive` [tasks/schemas.py:78-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L78-L81) |
| E7 | `_task_goal_locator` [tasks/public.py:537-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L537-L544) [tasks/routes.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L43) [tasks/public.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L599-L600) |
| E8 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E9 | `_require_update_revision` [tasks/public.py:553-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L553-L554) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E10 | `_require_update_revision` [tasks/public.py:555-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L555-L560) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| E11 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E12 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E13 | `update_task` [tasks/public.py:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L628-L629) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E14 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)  [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| C1 | `_require_update_revision` [tasks/public.py:561-566](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L561-L566) [tasks/routes.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L48) |
| UC-GOA-07 | `updateTask` [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) |
