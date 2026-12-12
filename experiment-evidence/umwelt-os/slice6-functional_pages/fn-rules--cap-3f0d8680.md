# Business Rules: Goal and task management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-GOA-01 | Milestones must be at most 100 [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) | validation | db, ui |  |
| BR-GOA-02 | Milestones may contain at most 100 items [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) | validation | api |  |
| BR-GOA-03 | Progress (0–100) has a value limit [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) | validation | api, db, ui | Inconsistency |
| BR-GOA-04 | Milestone title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) | validation | api |  |
| BR-GOA-05 | Milestone title must be between 1 and 500 characters long [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) | validation | api |  |
| BR-GOA-06 | Rejected with "title cannot be cleared" [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) | validation | — |  |
| BR-GOA-07 | Rejected with "A new goal cannot link tasks before it exists" when any milestone in the payload has a linked task [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) | validation | — |  |
| BR-GOA-08 | Rejected with "goal patch must contain at least one mutation field" [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) | validation | — |  |
| BR-GOA-09 | Rejected when no matching goal is found [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) | validation | — |  |
| BR-GOA-10 | Rejected when the goal's current revision differs from the expected revision (code stale_revision) [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) | validation | — |  |
| BR-GOA-11 | Rejected when the goal's revision is greater than or equal to the maximum allowed revision (code revision_exhausted) [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) | validation | — |  |
| BR-GOA-12 | Rejected with "A goal may contain at most 100 milestone, task, and entity references" when the combined count of current milestones, linked task identifiers, and current entities is greater than 100 [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) | validation | — |  |
| BR-GOA-13 | Rejected with "A goal may contain at most 100 milestone and entity references" when the number of milestones plus the number of entity identifiers in the payload is greater than 100 [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) | validation | — |  |
| BR-GOA-14 | Rejected with "Milestone IDs must be unique" when the submitted IDs contain duplicates [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) | validation | — |  |
| BR-GOA-15 | Rejected with "A goal may link at most 100 unique milestone tasks" when the task IDs number more than 100 or contain duplicates [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) | validation | — |  |
| BR-GOA-16 | Rejected with "Historical task links must also be present in the milestone list" when the allowed deleted task IDs are not all contained in the goal's task IDs [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) | validation | — |  |
| BR-GOA-17 | Rejected when the expected revision supplied does not match the current revision of the goal (code stale_revision) [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) | validation | — |  |
| BR-GOA-18 | Rejected with "Milestone task links must identify live tasks or existing tombstone history for this goal" when the tasks retrieved do not match the task IDs listed, or any retrieved task has been deleted and is not in the permitted-deleted list [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) | validation | — |  |
| BR-GOA-19 | Rejected with "status cannot be cleared" when the fields include a status update but the supplied status value is empty [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) | state | — |  |
| BR-GOA-20 | Accepted proposals must be at most 1000 [goals/models.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L66-L66) | integrity | db |  |

## Traceability

| Rule | Code |
|---|---|
| BR-GOA-01 | `milestones (max)` [goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) |
| BR-GOA-02 | `GoalCreate.milestones (max_length)` [goals/schemas.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L40-L40) |
| BR-GOA-03 | `GoalCreate.progress (range)`, `progress (range)` [goals/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L37-L37) [goals/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L47-L47) [goals/goal-form.tsx:220-222](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L220-L222) [goals/tools.py:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L52-L52) |
| BR-GOA-04 | `GoalCreate.title (max_length)` [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| BR-GOA-05 | `GoalCreate.title (min_length)` [goals/schemas.py:33-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L33-L33) |
| BR-GOA-06 | `goal_update_title_clear`, `title_cannot_be_cleared` [goals/public.py:669-670](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L669-L670) [tasks/public.py:626-627](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L626-L627) |
| BR-GOA-07 | `new_goal_task_link_guard` [goals/public.py:548-549](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L548-L549) |
| BR-GOA-08 | `GoalUpdate.patch_has_mutation:no_op` [goals/schemas.py:82-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L82-L83) |
| BR-GOA-09 | `get_goal_missing` [goals/public.py:737-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L737-L738) |
| BR-GOA-10 | `delete_goal_revision_mismatch` [goals/public.py:809-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L809-L814) |
| BR-GOA-11 | `delete_goal_revision_exhausted`, `goal_update_revision_exhausted` [goals/public.py:815-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L815-L820) [goals/public.py:662-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L662-L667) |
| BR-GOA-12 | `goal_reference_limit` [goals/public.py:690-691](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L690-L691) |
| BR-GOA-13 | `new_goal_reference_limit_guard` [goals/public.py:550-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L550-L551) |
| BR-GOA-14 | `GoalCreate.unique_milestones:guard` [goals/schemas.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L48-L49) |
| BR-GOA-15 | `validate_linked_tasks.id_limit_unique` [tasks/public.py:942-943](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L942-L943) |
| BR-GOA-16 | `validate_linked_tasks.tombstones_in_list` [tasks/public.py:944-945](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L944-L945) |
| BR-GOA-17 | `goal_update_revision_mismatch` [goals/public.py:656-661](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L656-L661) |
| BR-GOA-18 | `validate_linked_tasks.live_or_tombstone_links` [tasks/public.py:960-965](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L960-L965) |
| BR-GOA-19 | `goal_update_status_clear` [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672) |
| BR-GOA-20 | `accepted_proposals (max)` [goals/models.py:66-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L66-L66) |
