# Test Scenarios: Owner task and goal management

> Coverage is estimated from test names.

## UC-TAS-03: Delete task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-03-01 | delete task: main flow [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | the postconditions hold | — |
| TS-UC-TAS-03-02 | Exception E1: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | ; no data changed | — |
| TS-UC-TAS-03-03 | Exception E2: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | A task mutation may link at most two distinct goals; no data changed | — |
| TS-UC-TAS-03-04 | Exception E3: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Goal link is missing or foreign; no data changed | — |
| TS-UC-TAS-03-05 | Exception E4: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | ; no data changed | — |
| TS-UC-TAS-03-06 | Exception E5: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | ; no data changed | — |
| TS-UC-TAS-03-07 | Exception E6: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task revision counter has reached the maximum safe integer limit; no data changed | — |
| TS-UC-TAS-03-08 | Exception E7: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Task progress reconciliation is bounded to two goals | — |
| TS-UC-TAS-03-09 | Exception E8: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Linked task lookup requires at most 100 unique IDs | — |
| TS-UC-TAS-03-10 | Exception E9: guard [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | Goal revision counter has reached the maximum safe integer limit | — |

## UC-TAS-04: Mark task state

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-04-01 | Mark {title} {state} (Task list): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-TAS-04-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | task patch must contain at least one mutation field; no data changed | — |
| TS-UC-TAS-04-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | — |
| TS-UC-TAS-04-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A task mutation may link at most two distinct goals; no data changed | — |
| TS-UC-TAS-04-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Goal link is missing or foreign; no data changed | — |
| TS-UC-TAS-04-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | — |
| TS-UC-TAS-04-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task link changed during update; no data changed | — |
| TS-UC-TAS-04-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Expected revision {expected_revision} but task is at {task.revision}; no data changed | — |
| TS-UC-TAS-04-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task revision counter has reached the maximum safe integer limit; no data changed | — |
| TS-UC-TAS-04-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-TAS-04-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | goal_id must identify an active goal owned by this account; no data changed | — |
| TS-UC-TAS-04-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-TAS-04-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | title cannot be cleared; no data changed | — |
| TS-UC-TAS-04-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | completed_at is only valid for a done task; no data changed | — |
| TS-UC-TAS-04-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task progress reconciliation is bounded to two goals | — |
| TS-UC-TAS-04-16 | Exception E15: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Linked task lookup requires at most 100 unique IDs | — |

## UC-TAS-05: Update a task from the task form

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-05-01 | update task (Task form): main flow [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | the postconditions hold | — |
| TS-UC-TAS-05-02 | Exception E1: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | task patch must contain at least one mutation field; no data changed | — |
| TS-UC-TAS-05-03 | Exception E2: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | — |
| TS-UC-TAS-05-04 | Exception E3: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | A task mutation may link at most two distinct goals; no data changed | — |
| TS-UC-TAS-05-05 | Exception E4: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Goal link is missing or foreign; no data changed | — |
| TS-UC-TAS-05-06 | Exception E5: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | ; no data changed | — |
| TS-UC-TAS-05-07 | Exception E6: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task link changed during update; no data changed | — |
| TS-UC-TAS-05-08 | Exception E7: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Expected revision {expected_revision} but task is at {task.revision}; no data changed | — |
| TS-UC-TAS-05-09 | Exception E8: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task revision counter has reached the maximum safe integer limit; no data changed | — |
| TS-UC-TAS-05-10 | Exception E9: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-TAS-05-11 | Exception E10: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | goal_id must identify an active goal owned by this account; no data changed | — |
| TS-UC-TAS-05-12 | Exception E11: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-TAS-05-13 | Exception E12: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | title cannot be cleared; no data changed | — |
| TS-UC-TAS-05-14 | Exception E13: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | completed_at is only valid for a done task; no data changed | — |
| TS-UC-TAS-05-15 | Exception E14: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Task progress reconciliation is bounded to two goals | — |
| TS-UC-TAS-05-16 | Exception E15: guard [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) | Linked task lookup requires at most 100 unique IDs | — |

## UC-TAS-01: Accept proposed plan as tasks

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-01-01 | accept plan Task: main flow [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | the postconditions hold | — |
| TS-UC-TAS-01-02 | Exception E1: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | proposal due_at must include a timezone offset; no data changed | — |
| TS-UC-TAS-01-03 | Exception E2: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | ; no data changed | — |
| TS-UC-TAS-01-04 | Exception E3: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | proposal_id was already accepted with different content; no data changed | — |
| TS-UC-TAS-01-05 | Exception E4: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Accepted task manifest exceeds 100 entries; no data changed | — |
| TS-UC-TAS-01-06 | Exception E5: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Plan proposals can only be accepted by an active goal; no data changed | — |
| TS-UC-TAS-01-07 | Exception E6: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Expected revision {proposal.expected_revision} but goal is at {goal.revision}; no data changed | — |
| TS-UC-TAS-01-08 | Exception E7: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Goal revision counter has reached the maximum safe integer limit; no data changed | — |
| TS-UC-TAS-01-09 | Exception E8: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A goal may retain at most 1000 accepted proposal manifests; no data changed | — |
| TS-UC-TAS-01-10 | Exception E9: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A goal may contain at most 100 milestone, task, and entity references; no data changed | — |
| TS-UC-TAS-01-11 | Exception E10: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | milestone task_index must refer to a task in this proposal; no data changed | — |
| TS-UC-TAS-01-12 | Exception E11: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | Proposal milestone ID is already present on this goal; no data changed | — |
| TS-UC-TAS-01-13 | Exception E12: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | A proposal may reference at most 100 unique entities; no data changed | — |
| TS-UC-TAS-01-14 | Exception E13: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-TAS-01-15 | Exception E14: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-TAS-01-16 | Exception E15: guard [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | goal_id must identify an active goal owned by this account; no data changed | — |

## UC-TAS-02: Create task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-02-01 | create task: main flow [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | the postconditions hold | — |
| TS-UC-TAS-02-02 | Exception E1: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | due_date and due_at are mutually exclusive; no data changed | — |
| TS-UC-TAS-02-03 | Exception E2: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | A task mutation may link at most two distinct goals; no data changed | — |
| TS-UC-TAS-02-04 | Exception E3: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Goal link is missing or foreign; no data changed | — |
| TS-UC-TAS-02-05 | Exception E4: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | entity_ids must identify current canonical entities; no data changed | — |
| TS-UC-TAS-02-06 | Exception E5: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | goal_id must identify an active goal owned by this account; no data changed | — |
| TS-UC-TAS-02-07 | Exception E6: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Task progress reconciliation is bounded to two goals | — |
| TS-UC-TAS-02-08 | Exception E7: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Linked task lookup requires at most 100 unique IDs | — |
| TS-UC-TAS-02-09 | Exception E8: guard [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Goal revision counter has reached the maximum safe integer limit | — |
| TS-UC-TAS-02-10 | Exception E9: guard (only when `idempotency_key is not None`) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Invalid task materialization idempotency scope; no data changed | — |
| TS-UC-TAS-02-11 | Exception E10: guard (only when `idempotency_key is not None`) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) | Server-generated accepted task ID is already occupied; no data changed | — |

## UC-TAS-06: View/Search Task

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-TAS-06-01 | View/Search Task: main flow [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) | the postconditions hold | — |

