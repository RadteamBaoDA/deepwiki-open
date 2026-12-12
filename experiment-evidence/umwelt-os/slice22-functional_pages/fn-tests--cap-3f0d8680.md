# Test Scenarios: Goal and task planning management

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-GOA-04: Delete goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-04-01 | delete goal: main flow [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | the postconditions hold | — |
| TS-UC-GOA-04-02 | Exception E1: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Goal not found; no data changed | — |
| TS-UC-GOA-04-03 | Exception E2: guard [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) | Goal revision is stale; no deletion was replayed; no data changed | — |

## UC-GOA-05: Delete task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-05-01 | delete task: main flow [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | the postconditions hold | — |
| TS-UC-GOA-05-02 | Exception E1: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task not found; no data changed | — |
| TS-UC-GOA-05-03 | Exception E2: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Goal link is missing or foreign; no data changed | — |
| TS-UC-GOA-05-04 | Exception E3: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task revision is stale; no deletion was replayed; no data changed | — |
| TS-UC-GOA-05-05 | Exception E4: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task revision is stale; no deletion was replayed; no data changed | — |
| TS-UC-GOA-05-06 | Exception E5: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task revision is stale; no deletion was replayed. | — |

## UC-GOA-06: Update goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-06-01 | update goal: main flow [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | the postconditions hold | — |
| TS-UC-GOA-06-02 | Exception E1: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | goal patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-06-03 | Exception E2: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-06-04 | Exception E3: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | title cannot be cleared; no data changed | — |
| TS-UC-GOA-06-05 | Exception E4: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | status cannot be cleared; no data changed | — |
| TS-UC-GOA-06-06 | Exception E5: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | manual_progress cannot be cleared; no data changed | — |
| TS-UC-GOA-06-07 | Exception E6: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | entity_ids must contain unique IDs; no data changed | — |
| TS-UC-GOA-06-08 | Exception E7: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may contain at most 100 milestone and entity references; no data changed | — |
| TS-UC-GOA-06-09 | Exception E8: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Goal not found; no data changed | — |
| TS-UC-GOA-06-10 | Exception E9: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | This goal changed elsewhere. Your draft is retained; review current fields before retrying; no data changed | — |
| TS-UC-GOA-06-11 | Exception E10: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Historical task links must also be present in the milestone list; no data changed | — |
| TS-UC-GOA-06-12 | Exception E11: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | Milestone task links must identify live tasks or existing tombstone history for this goal; no data changed | — |
| TS-UC-GOA-06-13 | Exception E12: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | A goal may contain at most 100 milestone, task, and entity references; no data changed | — |
| TS-UC-GOA-06-14 | Exception E13: guard [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-07: Mark task state on task list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-07-01 | Mark (title) (state) (Task list): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-GOA-07-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying; no data changed | — |
| TS-UC-GOA-07-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task update failed. Refresh the task and review its current revision before retrying. | — |

## UC-GOA-08: Update a task from the task form

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-08-01 | update task (Task form): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-GOA-08-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | task patch must contain at least one mutation field; no data changed | — |
| TS-UC-GOA-08-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | instant timestamps must include a timezone offset; no data changed | — |
| TS-UC-GOA-08-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | title cannot be cleared; no data changed | — |
| TS-UC-GOA-08-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | status cannot be cleared; no data changed | — |
| TS-UC-GOA-08-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-GOA-08-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | entity_ids must contain at most 100 unique IDs; no data changed | — |
| TS-UC-GOA-08-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task not found; no data changed | — |
| TS-UC-GOA-08-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Goal link is missing or foreign; no data changed | — |
| TS-UC-GOA-08-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | This task changed elsewhere. Your draft is retained; review the current task before retrying; no data changed | — |
| TS-UC-GOA-08-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | This task changed elsewhere. Your draft is retained; review the current task before retrying; no data changed | — |
| TS-UC-GOA-08-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | goal_id must identify an active goal owned by this account; no data changed | — |
| TS-UC-GOA-08-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-GOA-08-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | completed_at is only valid for a done task; no data changed | — |
| TS-UC-GOA-08-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | This task changed elsewhere. Your draft is retained; review the current task before retrying. | — |

## UC-GOA-02: Create owner goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-02-01 | create goal: main flow [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | the postconditions hold | — |
| TS-UC-GOA-02-02 | Exception E1: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | Milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-02-03 | Exception E2: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A goal may contain at most 100 milestone and entity references; no data changed | — |
| TS-UC-GOA-02-04 | Exception E3: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | entity_ids must contain unique IDs; no data changed | — |
| TS-UC-GOA-02-05 | Exception E4: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | A new goal cannot link tasks before it exists; no data changed | — |
| TS-UC-GOA-02-06 | Exception E5: guard [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) | entity_ids must identify current canonical entities; no data changed | — |

## UC-GOA-01: Accept an AI-proposed plan for a goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-01-01 | accept plan Goal: main flow [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | the postconditions hold | — |
| TS-UC-GOA-01-02 | Exception E1: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | proposal due_at must include a timezone offset; no data changed | — |
| TS-UC-GOA-01-03 | Exception E2: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Proposal milestone IDs must be unique; no data changed | — |
| TS-UC-GOA-01-04 | Exception E3: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | proposal due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-GOA-01-05 | Exception E4: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | proposal entity_ids must contain at most 100 unique IDs; no data changed | — |
| TS-UC-GOA-01-06 | Exception E5: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A proposal may contain at most 100 milestone and task references; no data changed | — |
| TS-UC-GOA-01-07 | Exception E6: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A proposal may reference at most 100 unique entities; no data changed | — |
| TS-UC-GOA-01-08 | Exception E7: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal not found; no data changed | — |
| TS-UC-GOA-01-09 | Exception E8: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible; no data changed | — |
| TS-UC-GOA-01-10 | Exception E9: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible; no data changed | — |
| TS-UC-GOA-01-11 | Exception E10: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible; no data changed | — |
| TS-UC-GOA-01-12 | Exception E11: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible; no data changed | — |
| TS-UC-GOA-01-13 | Exception E12: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A goal may retain at most 1000 accepted proposal manifests; no data changed | — |
| TS-UC-GOA-01-14 | Exception E13: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A goal may contain at most 100 milestone, task, and entity references; no data changed | — |
| TS-UC-GOA-01-15 | Exception E14: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | milestone task_index must refer to a task in this proposal; no data changed | — |
| TS-UC-GOA-01-16 | Exception E15: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible; no data changed | — |
| TS-UC-GOA-01-17 | Exception E16: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-GOA-01-18 | Exception E18: guard (only when `idempotency_key is not None`) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Invalid task materialization idempotency scope; no data changed | — |
| TS-UC-GOA-01-19 | Exception E19: guard (only when `idempotency_key is not None`) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | The request could not be completed; no data changed | — |

## UC-GOA-03: Create task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-03-01 | create task: main flow [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | the postconditions hold | — |
| TS-UC-GOA-03-02 | Exception E1: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-GOA-03-03 | Exception E2: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | due_at must include a timezone offset; no data changed | — |
| TS-UC-GOA-03-04 | Exception E3: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | entity_ids must contain at most 100 unique IDs; no data changed | — |
| TS-UC-GOA-03-05 | Exception E4: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Goal link is missing or foreign; no data changed | — |
| TS-UC-GOA-03-06 | Exception E5: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-GOA-03-07 | Exception E6: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | goal_id must identify an active goal owned by this account; no data changed | — |

## UC-GOA-11: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-11-01 | View/Search Goal: main flow [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) | the postconditions hold | — |

## UC-GOA-09: View/Search Goal

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-09-01 | View/Search Goal: main flow [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) | the postconditions hold | — |

## UC-GOA-10: View/Search Task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOA-10-01 | View/Search Task: main flow [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) | the postconditions hold | — |

