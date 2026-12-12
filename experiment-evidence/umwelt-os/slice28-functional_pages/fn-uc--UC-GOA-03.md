# UC-GOA-03: Create task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-03 | The user creates a task from the task form, with its deadline, goal link, and entity links validated before the task is saved. | User with workspace write access | User with workspace write access submits Task form | inferred [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Task form
  participant s1 as System
  participant d1 as Data Goal
  participant d2 as Data Task
  a1->>u1: Create task
  u1->>s1: Create task
  s1->>s1: checks due date, due at
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: creates
  s1-->>u1: result
  break due_date and due_at are mutually exclusive
  s1-->>u1: due_date and due_at are mutually exclusive
  end
  break due_at must include a timezone offset
  s1-->>u1: due_at must include a timezone offset
  end
  break entity_ids must contain at most 100 unique IDs
  s1-->>u1: entity_ids must contain at most 100 unique IDs
  end
  break Goal link is missing or foreign
  s1-->>u1: Goal link is missing or foreign
  end
  Note over s1: 2 more exceptions: see table
```

[tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)

## Preconditions

- Requires workspace write. [tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122)

## Main Flow

1. The user with workspace write access submits the task form to create the task. [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)
2. The system checks that the request does not break this rule: BR-GOA-74: Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due date-time are supplied. [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
3. The system checks that the request does not break this rule: BR-GOA-88: Rejected with "due_at must include a timezone offset" when a new task's due instant lacks a timezone offset. [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31)
4. The system checks that the request does not break this rule: BR-GOA-60: Rejected with "entity_ids must contain at most 100 unique IDs" when the task's entity IDs contain duplicates or more than 100 entries. [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)
5. The system checks that the exact due date-time includes a time zone offset and that the linked entities are unique and number no more than 100. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
6. The system reads the goal that the task is linked to. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
7. The system recalculates completed at. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
8. The system creates the task record. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
9. The system recalculates the progress of the linked goal. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due date-time are supplied [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) | 422: "Request validation failed" (detail: "due_date and due_at are mutually exclusive") | — | [BR-GOA-74](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "due_at must include a timezone offset" when a new task's due instant lacks a timezone offset [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) | 422: "Request validation failed" (detail: "due_at must include a timezone offset") | — | [BR-GOA-88](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "entity_ids must contain at most 100 unique IDs" when the task's entity IDs contain duplicates or more than 100 entries [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) | 422: "Request validation failed" (detail: "entity_ids must contain at most 100 unique IDs") | — | [BR-GOA-60](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "Goal link is missing or foreign" (HTTP 422) when the set of row ids from the locked query rows is not equal to set(goal_ids) [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign | — | [BR-GOA-92](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) when `entities.get_entity_refs(session, list(entity_ids), for_write=True, scope=scope, multi_workspace_enabled=multi_workspace_enabled) raises LookupError` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: entity_ids must identify current canonical entities | — | [BR-GOA-39](fn-rules--cap-3f0d8680) |
| E6 | Rejected with "goal_id must identify an active goal owned by this account" (HTTP 422) when the lookup for a Goal whose id equals goal_id, whose workspace_id equals scope.workspace_id and whose status equals "active" returns None [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: goal_id must identify an active goal owned by this account | — | [BR-GOA-42](fn-rules--cap-3f0d8680) |


## Postconditions

- The system creates the task record. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)

## Business Rules

[BR-GOA-02](fn-rules--cap-3f0d8680), [BR-GOA-03](fn-rules--cap-3f0d8680), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-25](fn-rules--cap-3f0d8680), [BR-GOA-28](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-GOA-60](fn-rules--cap-3f0d8680), [BR-GOA-74](fn-rules--cap-3f0d8680), [BR-GOA-88](fn-rules--cap-3f0d8680), [BR-GOA-92](fn-rules--cap-3f0d8680), [BR-GOA-96](fn-rules--cap-3f0d8680), [BR-GOA-99](fn-rules--cap-3f0d8680) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)

## Traceability

| Item | Code |
|---|---|
| S1 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| S2 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| S3 | `TaskCreate.due_at_must_be_aware` [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) |
| S4 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) |
| S5 | — [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) |
| S6 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S7 | `create_task_in_uow` [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438) |
| S8 | `create_task_in_uow` [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| S9 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| E2 | `TaskCreate.due_at_must_be_aware` [tasks/schemas.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L30-L31) |
| E3 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) |
| E4 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E5 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E6 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| UC-GOA-03 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
