# Business Rules: Goal management with AI plan proposal review

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-GOA-01 | milestones must be at most 100. [modules/goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) | validation | db, ui | Inconsistency |
| BR-GOA-02 | The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) | validation | — |  |
| BR-GOA-03 | The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) | validation | — |  |
| BR-GOA-04 | The condition of this rule could not be worded in business terms. [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-GOA-01 | `goals.milestones.max`, `milestones`, `validation.milestones.max` [modules/goals/models.py:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L58-L58) [apps/web/src/modules/goals/goal-form.tsx:87-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L87-L87) [apps/web/src/modules/goals/goal-form.tsx:392-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L392-L392) |
| BR-GOA-02 | `_call.TaskConflict` Condition: `exc is TaskConflict` [modules/tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) |
| BR-GOA-03 | `_call.TaskMissing` Condition: `exc is TaskMissing` [modules/tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) |
| BR-GOA-04 | `_call.ValueError` Condition: `exc is ValueError` [modules/tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) |
