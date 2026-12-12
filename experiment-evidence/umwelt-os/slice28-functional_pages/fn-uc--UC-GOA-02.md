# UC-GOA-02: Create goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-02 | Allow the user to create a new owner goal with valid milestones, linked entities, and calculated progress. | User with workspace write access | User with workspace write access starts "Create goal" on the screen | inferred [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  participant d1 as Data Goal
  a1->>s1: Create goal
  s1->>s1: checks ids
  s1->>s1: checks
  s1->>s1: checks
  s1->>d1: creates
  s1-->>a1: result
  break Milestone IDs must be unique
  s1-->>a1: Milestone IDs must be unique
  end
  break A goal may contain at most 100 milestone and entity…
  s1-->>a1: A goal may contain at most 100 milestone and entity…
  end
  break entity_ids must contain unique IDs
  s1-->>a1: entity_ids must contain unique IDs
  end
  break A new goal cannot link tasks before it exists
  s1-->>a1: A new goal cannot link tasks before it exists
  end
  Note over s1: 1 more exceptions: see table
```

[goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

## Preconditions

- Requires workspace write. [goals/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L90-L90)

## Main Flow

1. A user with workspace write access starts the create goal action. [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)
2. The system checks that the request does not break this rule: BR-GOA-57: Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates. [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49)
3. The system checks that the request does not break this rule: BR-GOA-55: Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestones, distinct linked tasks and entity references together total more than 100. [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136)
4. The system checks that the request does not break this rule: BR-GOA-54: Rejected with "A goal may contain at most 100 milestone and entity references" when the submitted milestones plus entity IDs total more than 100. [goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56)
5. The system checks the create goal request. [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37)
6. The system saves the new goal. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)
7. The system calculates the goal's progress. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) | 422: "Request validation failed" (detail: "Milestone IDs must be unique") | — | [BR-GOA-57](fn-rules--cap-3f0d8680) |
| E2 | Rejected with "A goal may contain at most 100 milestone and entity references" when the submitted milestones plus entity IDs total more than 100 [goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) | 422: "Request validation failed" (detail: "A goal may contain at most 100 milestone and entity references") | — | [BR-GOA-54](fn-rules--cap-3f0d8680) |
| E3 | Rejected with "entity_ids must contain unique IDs" when the goal's entity IDs contain duplicates [goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58) | 422: "Request validation failed" (detail: "entity_ids must contain unique IDs") | — | [BR-GOA-61](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "A new goal cannot link tasks before it exists" (HTTP 422) when any milestone in the request is already linked to a task [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)  | 422: A new goal cannot link tasks before it exists | — | [BR-GOA-36](fn-rules--cap-3f0d8680) |
| E5 | Rejected with "entity_ids must identify current canonical entities" (HTTP 422) when `entities.get_entity_refs(session, list(entity_ids), for_write=True, scope=scope, multi_workspace_enabled=multi_workspace_enabled) raises LookupError` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  | 422: entity_ids must identify current canonical entities | — | [BR-GOA-39](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the goal's milestones, distinct linked tasks and entity references together total more than 100 [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) | A goal may contain at most 100 milestone, task, and entity references | [BR-GOA-55](fn-rules--cap-3f0d8680) |


## Postconditions

- The system saves the new goal. [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581)

## Business Rules

[BR-GOA-101](fn-rules--cap-3f0d8680), [BR-GOA-17](fn-rules--cap-3f0d8680), [BR-GOA-19](fn-rules--cap-3f0d8680), [BR-GOA-24](fn-rules--cap-3f0d8680), [BR-GOA-27](fn-rules--cap-3f0d8680), [BR-GOA-36](fn-rules--cap-3f0d8680), [BR-GOA-39](fn-rules--cap-3f0d8680), [BR-GOA-54](fn-rules--cap-3f0d8680), [BR-GOA-55](fn-rules--cap-3f0d8680), [BR-GOA-57](fn-rules--cap-3f0d8680), [BR-GOA-61](fn-rules--cap-3f0d8680) [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40)

## Test Scenarios

- [Test Scenarios: Goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44)

## Traceability

| Item | Code |
|---|---|
| S1 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
| S2 | `GoalCreate.unique_milestones` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| S3 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| S4 | `GoalCreate.references_fit_goal_bound` [goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) |
| S5 | — [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| S6 | `create_goal` [goals/public.py:564-581](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L564-L581) |
| S7 | `_calculate_progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| E1 | `GoalCreate.unique_milestones` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| E2 | `GoalCreate.references_fit_goal_bound` [goals/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L55-L56) |
| E3 | `GoalCreate.references_fit_goal_bound` [goals/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L57-L58) |
| E4 | `create_goal` [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549)  |
| E5 | `validate_entity_references_for_write` [tasks/public.py:364-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L364-L365)  |
| C1 | `GoalRead.references_fit_goal_bound` [goals/schemas.py:134-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L134-L136) |
| UC-GOA-02 | `createGoal` [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) |
