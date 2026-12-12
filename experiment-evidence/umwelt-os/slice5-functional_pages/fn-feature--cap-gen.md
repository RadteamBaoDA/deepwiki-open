# General functions

## What It Is For

Account email addresses must be valid email addresses. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) Content checksums must follow the required format. [goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) The current password field accepts between 1 and 1024 characters. [auth/deletion_schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_schemas.py#L20-L20) Descriptions are capped at 10,000 characters. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) Due dates must include a timezone offset so that deadlines are read correctly for each user. [tasks/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L31-L31) A due date without an offset is rejected with a specific error. [tasks/task-form.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L287-L287) [goals/proposal-review.tsx:307-307](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/proposal-review.tsx#L307-L307) A single request may reference at most 100 unique linked item IDs, which limits the size of bulk changes. [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40) These records cover input rules only, so the feature's wider scope is not confirmed by the available material. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [tasks/schemas.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L39-L40)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: General functions](fn-rules--cap-gen) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250).

## Traceability

| Use case | Code |
|---|---|
