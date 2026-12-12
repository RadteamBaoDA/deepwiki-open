# Business Rules: Owner task management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-TAS-01 | expectedrevision must be at most 9007199254740991. [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) | validation | api |  |
| BR-TAS-02 | expectedrevision must be at least 1. [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) | validation | api |  |
| BR-TAS-03 | limit must be at most 100. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) | validation | api |  |
| BR-TAS-04 | limit must be at least 1. [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) | validation | api |  |
| BR-TAS-05 | q must be at most 300 characters. [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) | validation | api |  |
| BR-TAS-06 | Time zone must be at most 64 characters. [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78) | validation | api |  |
| BR-TAS-07 | A task operation that raises a task conflict error is treated as a conflict outcome. [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) | validation | — |  |
| BR-TAS-08 | A task operation that raises a task missing error is treated as a missing task outcome. [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) | validation | — |  |
| BR-TAS-09 | A task operation that raises a value error is treated as an invalid input outcome. [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) | validation | — |  |
| BR-TAS-10 | A validation error raised while building a task filter causes the request to be rejected. [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-TAS-01 | `delete_task.expected_revision.max` [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) |
| BR-TAS-02 | `GoalUpdate.expected_revision:min`, `delete_task.expected_revision.min`, `rule.validation:expected_revision.min@30`, `rule.validation:expected_revision:min` [goals/schemas.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L76-L76) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [tasks/tools.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L30-L30) [goals/tools.py:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L23-L23) |
| BR-TAS-03 | `list_tasks.limit.max` [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) |
| BR-TAS-04 | `list_tasks.limit.min` [tasks/routes.py:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L79-L79) |
| BR-TAS-05 | `TaskFilter.q:max_length`, `list_tasks.q` [tasks/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L157-L157) [tasks/routes.py:77-77](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L77-L77) |
| BR-TAS-06 | `TaskFilter.timezone:max_length`, `list_tasks.timezone` [tasks/schemas.py:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L158-L158) [tasks/routes.py:78-78](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L78-L78) |
| BR-TAS-07 | `_call.TaskConflict` [tasks/routes.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L48-L55) |
| BR-TAS-08 | `_call.TaskMissing` [tasks/routes.py:43-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L43-L47) |
| BR-TAS-09 | `_call.ValueError` [tasks/routes.py:56-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L56-L60) |
| BR-TAS-10 | `list_tasks.ValidationError` [tasks/routes.py:99-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L99-L107) |
