# UC-GOA-02: Delete goal

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-GOA-02 | The system deletes Goal. | User with workspace write access | User with workspace write access chooses "Delete goal" on Goal detail | inferred [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |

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
  break goal missing
  s1-->>u1: goal missing
  end
  break goal conflict
  s1-->>u1: goal conflict
  end
  break rejected
  s1-->>u1: Goal revision is stale no deletion was…
  end
  Note over s1: 1 more exceptions: see table
```

[goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Preconditions

- Requires workspace write. [goals/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py#L148-L148)

## Main Flow

1. A user with workspace write access chooses to delete the goal on the Goal detail screen. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)
2. The system checks that the goal still exists in the workspace and rejects the request if it does not. [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401)
3. The system checks that the goal's current revision matches the expected revision and rejects the request if they differ. [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814)
4. The system checks that the goal's revision has not reached the maximum revision limit and rejects the request if it has. [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820)
5. The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when no matching goal row is found [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) | goal missing |  | [BR-GEN-91](fn-rules--cap-gen) |
| E2 | Rejected when the goal's current revision differs from the expected revision supplied (code stale_revision) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) | goal conflict |  | [BR-GOA-13](fn-rules--cap-3f0d8680) |
| E3 | Rejected when the goal's revision counter has reached the maximum safe limit (code revision_exhausted) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) | goal conflict |  | [BR-GOA-14](fn-rules--cap-3f0d8680) |
| E4 | Rejected with "A linked task revision counter is exhausted" when any linked task has a revision counter at the maximum revision limit [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) | A linked task revision counter is exhausted | Goal revision is stale; no deletion was replayed. [goals/goal-detail.tsx:490-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx#L490-L490) [en-us/taskGoal.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/taskGoal.json#L1-L1) | [BR-GOA-10](fn-rules--cap-3f0d8680) |


## Postconditions

- The system deletes the goal. [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829)

## Business Rules

[BR-GEN-91](fn-rules--cap-gen), [BR-GOA-10](fn-rules--cap-3f0d8680), [BR-GOA-13](fn-rules--cap-3f0d8680), [BR-GOA-14](fn-rules--cap-3f0d8680) [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991)

## Test Scenarios

- [Test Scenarios: Owner goal and task management](fn-tests--cap-3f0d8680) [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69)

## Traceability

| Item | Code |
|---|---|
| S1 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
| S2 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| S3 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| S4 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| S5 | `delete_goal` [goals/public.py:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L829-L829) |
| E1 | `_lock_goal` [goals/public.py:400-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L400-L401) |
| E2 | `delete_goal` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| E3 | `delete_goal` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) |
| E4 | `detach_goal_tasks` [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) |
| UC-GOA-02 | `deleteGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) |
