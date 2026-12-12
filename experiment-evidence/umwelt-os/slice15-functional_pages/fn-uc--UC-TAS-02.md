# UC-TAS-02: Create task

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-TAS-02 | The system creates Task. | User with workspace write access | User with workspace write access submits Task form | inferred [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |

- Side effects (conditional): Goal [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)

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
  s1->>s1: validates the request
  s1->>d1: reads
  s1->>s1: checks rows, goal ids
  s1->>d2: creates
  opt may update Goal
  s1->>d1: updates
  end
  s1-->>u1: result
  break rejected
  s1-->>u1: due_date and due_at are mutually exclus…
  end
  break rejected
  s1-->>u1: Goal link is missing or foreign
  end
  break rejected
  s1-->>u1: entity_ids must identify current canoni…
  end
  break rejected
  s1-->>u1: goal_id must identify an active goal ow…
  end
  Note over s1: 1 more exceptions: see table
```

[tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)

## Preconditions

- Requires workspace write. [tasks/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L122-L122)

## Main Flow

1. A user with workspace write access submits the task form to create a task. [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)
2. The system checks that the request does not break this rule: due_date and due_at are mutually exclusive. [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38)
3. The system checks that a timestamp deadline includes a timezone offset and that the list of linked entities contains at most 100 unique IDs. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31)
4. The system reads the goal referenced by the task. [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447)
5. The system checks that the request does not break this rule: Goal link is missing or foreign. [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450)
6. The system recalculates completed at. [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438)
7. The system writes a new task record. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
8. The system recalculates the progress of the linked goal. [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
9. The system checks that the request does not break this rule: Goal revision counter has reached the maximum safe integer limit. [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534)
10. The system may update the linked goal to record the new task and its progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "due_date and due_at are mutually exclusive" when both a due date and a due timestamp are set [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) | due_date and due_at are mutually exclusive |  | [BR-TAS-39](fn-rules--cap-81273fd8) |
| E2 | Rejected with "Goal link is missing or foreign" when the goals returned by the lookup do not exactly match the goal IDs requested [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: Goal link is missing or foreign |  | [BR-TAS-50](fn-rules--cap-81273fd8) |
| E3 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |
| E4 | Rejected with "goal_id must identify an active goal owned by this account" when no active goal owned by this account matches the given goal identifier [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) | 422: goal_id must identify an active goal owned by this account |  | [BR-TAS-24](fn-rules--cap-81273fd8) |
| E5 | Rejected with "Goal revision counter has reached the maximum safe integer limit" when the goal revision is at or above the maximum safe revision limit [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) | Goal revision counter has reached the maximum safe integer limit |  | [BR-TAS-25](fn-rules--cap-81273fd8) |


## Postconditions

- The system writes a new task record. [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443)
- The system may update the linked goal to record the new task and its progress. [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537)

## Business Rules

[BR-GEN-55](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-TAS-02](fn-rules--cap-81273fd8), [BR-TAS-03](fn-rules--cap-81273fd8), [BR-TAS-06](fn-rules--cap-81273fd8), [BR-TAS-18](fn-rules--cap-81273fd8), [BR-TAS-20](fn-rules--cap-81273fd8), [BR-TAS-24](fn-rules--cap-81273fd8), [BR-TAS-25](fn-rules--cap-81273fd8), [BR-TAS-39](fn-rules--cap-81273fd8), [BR-TAS-50](fn-rules--cap-81273fd8), [BR-TAS-54](fn-rules--cap-81273fd8) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714)

## Test Scenarios

- [Test Scenarios: Owner task and strategic goal planning](fn-tests--cap-81273fd8) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60)

## Traceability

| Item | Code |
|---|---|
| S1 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
| S2 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| S3 | — [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) [tasks/schemas.py:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L18-L18) |
| S4 | `lock_owned_goal_links` [goals/public.py:436-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L436-L447) |
| S5 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) |
| S6 | `create_task_in_uow` [tasks/public.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L438-L438) |
| S7 | `create_task_in_uow` [tasks/public.py:443-443](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L443-L443) |
| S8 | `reconcile_task_milestone` [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| S9 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) |
| S10 | `reconcile_task_milestone` [goals/public.py:535-537](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L535-L537) |
| E1 | `TaskCreate.due_fields_are_exclusive` [tasks/schemas.py:37-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L37-L38) |
| E2 | `lock_owned_goal_links` [goals/public.py:449-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L449-L450) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E3 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E4 | `require_active_goal_link` [goals/public.py:420-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L420-L421) [tasks/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L56) |
| E5 | `reconcile_task_milestone` [goals/public.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L529-L534) |
| UC-TAS-02 | `createTask` [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) |
