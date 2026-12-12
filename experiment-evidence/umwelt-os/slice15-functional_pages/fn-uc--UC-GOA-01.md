# UC-GOA-01: Create goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-01 | The system creates Goal. | User with workspace write access | User with workspace write access starts "Create goal" on the screen | inferred [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  participant d1 as Data Goal
  a1->>s1: Create goal
  s1->>s1: checks ids
  s1->>s1: validates the request
  s1->>s1: checks payload milestones
  s1->>d1: creates
  s1-->>a1: result
  break rejected
  s1-->>a1: Milestone IDs must be unique
  end
  break rejected
  s1-->>a1: A new goal cannot link tasks before it…
  end
  break rejected
  s1-->>a1: A goal may contain at most 100 mileston…
  end
  break rejected
  s1-->>a1: entity_ids must identify current canoni…
  end
```

[goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

## Preconditions

- Requires workspace write. [goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90)

## Main Flow

1. A user with workspace write access starts creating a goal. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)
2. The system checks that the request does not break this rule: Milestone IDs must be unique. [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49)
3. The system checks the incoming create request. [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37)
4. The system checks that no milestone links to a task, because a new goal cannot link tasks before it exists. [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)
5. The system checks that the request does not break this rule: A goal may contain at most 100 milestone and entity references. [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)
6. The system stores the new goal. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)
7. The system calculates the progress of the new goal. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) | Milestone IDs must be unique |  | [BR-GOA-17](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "A new goal cannot link tasks before it exists" when any milestone in the goal payload already has a linked task [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)  | 422: A new goal cannot link tasks before it exists |  | [BR-GOA-09](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "A goal may contain at most 100 milestone and entity references" when the new goal would hold more than 100 milestone and entity references combined [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)  | 422: A goal may contain at most 100 milestone and entity references |  | [BR-GOA-16](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "entity_ids must identify current canonical entities" (condition: entities.get_entity_refs raises LookupError) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities |  | [BR-GEN-55](fn-rules--cap-gen) |


## Postconditions

- The system stores the new goal. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)

## Business Rules

[BR-GEN-55](fn-rules--cap-gen), [BR-GOA-03](fn-rules--cap-3f0d8680), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-GOA-06](fn-rules--cap-3f0d8680), [BR-GOA-08](fn-rules--cap-3f0d8680), [BR-GOA-09](fn-rules--cap-3f0d8680), [BR-GOA-16](fn-rules--cap-3f0d8680), [BR-GOA-17](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680) [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365) [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

## Traceability

| Item | Code |
|---|---|
| S1 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| S2 | `GoalCreate.unique_milestones` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| S3 | — [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| S4 | `create_goal` [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) |
| S5 | `create_goal` [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) |
| S6 | `create_goal` [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) |
| S7 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `GoalCreate.unique_milestones` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| E2 | `create_goal` [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)  |
| E3 | `create_goal` [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551)  |
| E4 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| UC-GOA-01 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
