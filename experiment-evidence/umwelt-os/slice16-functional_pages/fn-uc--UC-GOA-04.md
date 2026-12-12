# UC-GOA-04: Delete goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-04 | A workspace member with write access permanently removes a goal from the workspace once the goal is found, its revision matches the expected revision, and its revision limit has not been reached. | User with workspace write access | User with workspace write access chooses "Delete goal" on Goal detail | inferred [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Goal detail
  participant s1 as System
  participant d1 as Data Goal
  a1->>u1: Delete goal
  u1->>s1: Delete goal
  s1->>s1: checks row
  s1->>s1: checks goal revision, expected revision
  s1->>s1: checks goal revision, max revision
  s1->>d1: deletes
  s1-->>u1: result
  break rejected
  s1-->>u1: Goal not found
  end
  break goal conflict
  s1-->>u1: Goal revision is stale no deletion was…
  end
```

[goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Preconditions

- Requires workspace write. [goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148)

## Main Flow

1. The user with workspace write access chooses Delete goal on the Goal detail screen. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
2. The system checks whether the goal exists and rejects the request with the message Goal not found if it does not. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
3. The system checks whether the goal's revision matches the expected revision and rejects the request with the state stale_revision if it does not. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
4. The system checks whether the goal's revision has reached the maximum revision limit and rejects the request with the state revision_exhausted if it has. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)
5. The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the goal is not found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  | 404: Goal not found |  | [BR-GOA-77](fn-rules--cap-3f0d8680) |
| E2 | If the goal's revision does not match the expected revision, the request fails as a goal conflict. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)  | 409: goal conflict | Goal revision is stale; no deletion was replayed. [goals/goal-detail.tsx:490-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L490-L490) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-46](fn-rules--cap-3f0d8680), [BR-GOA-48](fn-rules--cap-3f0d8680) |

### Consistency checks on stored data

| # | When | Result | Rule |
|---|---|---|---|
| C1 | Rejected with "A linked task revision counter is exhausted" (HTTP 409) when any task linked to the goal has an exhausted revision counter [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)  | A linked task revision counter is exhausted | [BR-GOA-40](fn-rules--cap-3f0d8680) |


## Postconditions

- The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Business Rules

[BR-GOA-40](fn-rules--cap-3f0d8680), [BR-GOA-46](fn-rules--cap-3f0d8680), [BR-GOA-48](fn-rules--cap-3f0d8680), [BR-GOA-77](fn-rules--cap-3f0d8680) [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)

## Test Scenarios

- [Test Scenarios: Goal and task planning](fn-tests--cap-3f0d8680) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| S2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| S3 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| S4 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| S5 | `delete_goal` [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| E1 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)  |
| E2 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)  [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| C1 | `detach_goal_tasks` [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)   |
| UC-GOA-04 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
