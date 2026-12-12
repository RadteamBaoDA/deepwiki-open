# Business Rules: Owner goal and task management

## Rules

| Class | Rules |
|---|---|
| validation | 21 |
| state | 1 |
| calculation | 2 |
| integrity | 1 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-GOA-01 | New milestone must be at most 500 characters long [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) | validation | ui |  |
| BR-GOA-02 | Milestones must be at most 100 [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) | validation | db, ui |  |
| BR-GOA-03 | Goal milestones may contain at most 100 items [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) | validation | api |  |
| BR-GOA-04 | Progress (0–100) has a value limit [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) | validation | api, db, ui |  |
| BR-GOA-05 | Proposal tasks must pass its custom check [goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) | validation | ui |  |
| BR-GOA-06 | Goal title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) | validation | api |  |
| BR-GOA-07 | Milestone title must be at most 500 characters long [goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) | validation | ui |  |
| BR-GOA-08 | Goal title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) | validation | api |  |
| BR-GOA-09 | Rejected with "A new goal cannot link tasks before it exists" when any milestone in the payload already references a task [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) | validation | — |  |
| BR-GOA-10 | Rejected with "A linked task revision counter is exhausted" when any linked task has a revision counter at the maximum revision limit [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) | validation | — |  |
| BR-GOA-11 | Rejected with "goal patch must contain at least one mutation field" when the goal update contains no field other than the expected revision [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | validation | — |  |
| BR-GOA-12 | Rejected when the goal cannot be found within the authenticated owner's workspace [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) | validation | — |  |
| BR-GOA-13 | Rejected when the goal's current revision differs from the expected revision supplied (code stale_revision) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) | validation | — |  |
| BR-GOA-14 | Rejected when the goal's revision counter has reached the maximum safe limit (code revision_exhausted) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) | validation | — |  |
| BR-GOA-15 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the combined number of milestones, linked tasks and entity references on the goal exceeds 100 [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) | validation | — |  |
| BR-GOA-16 | Rejected with "A goal may contain at most 100 milestone and entity references" when the new goal's milestones and entity references together exceed 100 [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) | validation | — |  |
| BR-GOA-17 | Rejected with "Milestone IDs must be unique" when the goal's milestone IDs contain duplicates [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) | validation | — |  |
| BR-GOA-18 | Rejected with "A goal may link at most 100 unique milestone tasks" when the goal's milestone task links number more than 100 or repeat a task [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) | validation | — |  |
| BR-GOA-19 | Rejected with "Historical task links must also be present in the milestone list" when a retained historical task link is not present in the goal's milestone task list [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) | validation | — |  |
| BR-GOA-20 | Rejected when the expected revision in the payload differs from the goal's current revision (code stale_revision) [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) | validation | — |  |
| BR-GOA-21 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the task IDs do not match the live tasks identified for this goal, or any linked task is deleted and not among the allowed deleted task IDs [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) | validation | — |  |
| BR-GOA-22 | Rejected with "status cannot be cleared" when the status is included in the update as an empty value [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) | state | — |  |
| BR-GOA-23 | Goal progress is calculated from the goal's milestones [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) | calculation | — |  |
| BR-GOA-24 | Goal progress is the share of milestones marked completed, as a percentage rounded to 1 decimal place. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) | calculation | — |  |
| BR-GOA-25 | Accepted proposals must be at most 1000 [goals/models.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L66-L66) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-GOA-01 | `new.milestone (max_length)` [goals/goal-form.tsx:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L85-L85) |
| BR-GOA-02 | `milestones (max)` [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) |
| BR-GOA-03 | `GoalCreate.milestones (max_length)` [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) |
| BR-GOA-04 | `GoalCreate.progress (range)`, `progress (range)` [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) [goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) [goals/tools.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L52-L52) |
| BR-GOA-05 | `proposal.tasks (custom)` [goals/proposal-review.tsx:305-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L305-L306) |
| BR-GOA-06 | `GoalCreate.title (max_length)` [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| BR-GOA-07 | `milestone.title (max_length)` [goals/goal-form.tsx:55-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L55-L55) |
| BR-GOA-08 | `GoalCreate.title (min_length)` [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| BR-GOA-09 | `new_goal_task_link_guard` [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) |
| BR-GOA-10 | `rule.guard:revision_exhausted` [tasks/public.py:990-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L990-L991) |
| BR-GOA-11 | `GoalUpdate.patch_has_mutation:no_op` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| BR-GOA-12 | `get_goal_missing` [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) |
| BR-GOA-13 | `delete_goal_revision_mismatch` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| BR-GOA-14 | `delete_goal_revision_exhausted`, `goal_update_revision_exhausted` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| BR-GOA-15 | `goal_reference_limit` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) |
| BR-GOA-16 | `new_goal_reference_limit_guard` [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) |
| BR-GOA-17 | `GoalCreate.unique_milestones:guard`, `guard:modules/goals/schemas.py:105` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) [goals/schemas.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L105-L106) |
| BR-GOA-18 | `validate_linked_tasks.id_limit_unique` [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) |
| BR-GOA-19 | `validate_linked_tasks.tombstones_in_list` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) |
| BR-GOA-20 | `goal_update_revision_mismatch` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| BR-GOA-21 | `validate_linked_tasks.live_or_tombstone_links` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) |
| BR-GOA-22 | `goal_update_status_clear` [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) |
| BR-GOA-23 | `goal_progress_calculated`, `goal_progress_calculation` [goals/public.py:714-714](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L714-L714) [goals/public.py:525-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L525-L525) |
| BR-GOA-24 | `goal.progress` [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302) |
| BR-GOA-25 | `accepted_proposals (max)` [goals/models.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L66-L66) |
