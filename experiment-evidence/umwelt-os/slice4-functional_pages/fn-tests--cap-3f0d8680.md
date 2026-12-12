# Test Scenarios: Strategic goal and owner task management

> Coverage is estimated from test names.

## UC-GOA-03: Delete goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-03-01 | delete goal: main flow [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | the postconditions hold | — |
| TS-UC-GOA-03-02 | Exception E1: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | ; no data changed | — |
| TS-UC-GOA-03-03 | Exception E2: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | stale_revision; no data changed | — |
| TS-UC-GOA-03-04 | Exception E3: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | revision_exhausted; no data changed | — |

## UC-GOA-04: Edit goal details

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-04-01 | update goal: main flow [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | the postconditions hold | — |
| TS-UC-GOA-04-02 | Exception E1: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | goal patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-04-03 | Exception E2: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | ; no data changed | — |
| TS-UC-GOA-04-04 | Exception E3: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | stale_revision; no data changed | — |
| TS-UC-GOA-04-05 | Exception E4: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | revision_exhausted; no data changed | — |
| TS-UC-GOA-04-06 | Exception E5: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | title cannot be cleared; no data changed | — |
| TS-UC-GOA-04-07 | Exception E6: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | status cannot be cleared; no data changed | — |
| TS-UC-GOA-04-08 | Exception E7: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may link at most 100 unique milestone tasks; no data changed | — |
| TS-UC-GOA-04-09 | Exception E8: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Historical task links must also be present in the milestone list; no data changed | — |
| TS-UC-GOA-04-10 | Exception E9: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Milestone task links must identify live tasks or existing tombstone history for this goal; no data changed | — |
| TS-UC-GOA-04-11 | Exception E10: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Linked task lookup requires at most 100 unique IDs; no data changed | — |
| TS-UC-GOA-04-12 | Exception E11: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may contain at most 100 milestone, task, and entity references; no data changed | — |
| TS-UC-GOA-04-13 | Exception E12: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-01: Create owner goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-01-01 | create goal: main flow [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | the postconditions hold | — |
| TS-UC-GOA-01-02 | Exception E1: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-01-03 | Exception E2: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A new goal cannot link tasks before it exists; no data changed | — |
| TS-UC-GOA-01-04 | Exception E3: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A goal may contain at most 100 milestone and entity references; no data changed | — |
| TS-UC-GOA-01-05 | Exception E4: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-02: Create owner task from submitted task form

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-02-01 | create task Goal: main flow [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | the postconditions hold | — |
| TS-UC-GOA-02-02 | Exception E1: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-GOA-02-03 | Exception E2: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | ; no data changed | — |
| TS-UC-GOA-02-04 | Exception E3: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | ; no data changed | — |
| TS-UC-GOA-02-05 | Exception E4: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | ; no data changed | — |
| TS-UC-GOA-02-06 | Exception E5: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-GOA-02-07 | Exception E6: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | goal_id must identify an active goal owned by this account; no data changed | — |
| TS-UC-GOA-02-08 | Exception E7: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Invalid task materialization idempotency scope; no data changed | — |
| TS-UC-GOA-02-09 | Exception E8: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Server-generated accepted task ID is already occupied; no data changed | — |
| TS-UC-GOA-02-10 | Exception E9: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Task progress reconciliation is bounded to two goals | — |
| TS-UC-GOA-02-11 | Exception E10: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Linked task lookup requires at most 100 unique IDs | — |
| TS-UC-GOA-02-12 | Exception E11: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Goal revision counter has reached the maximum safe integer limit | — |

## UC-GOA-06: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-06-01 | View/Search Goal: main flow [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) | the postconditions hold | — |

## UC-GOA-05: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-05-01 | View/Search Goal: main flow [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) | the postconditions hold | — |

