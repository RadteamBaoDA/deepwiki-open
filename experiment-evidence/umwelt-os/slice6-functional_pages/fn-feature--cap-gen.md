# General functions

## What It Is For

The General functions feature covers core account handling in the personal productivity web app, including sign-in, account settings, and account deletion. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/deletion_schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_schemas.py#L20-L20) Account emails must be valid email addresses before the app accepts them. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) When a user enters a new password, the app checks that the two entries match before saving. [account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127) Current passwords must be between 1 and 1024 characters, which applies to sensitive actions that require re-entering a password. [auth/deletion_schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_schemas.py#L20-L20) Account deletion requires a typed confirmation, which helps prevent accidental deletion. [account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) Descriptions for goals or tasks are limited to 10,000 characters. [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19) [tasks/task-form.tsx:58-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-form.tsx#L58-L58) Some submitted content must match a required format before the app accepts it. [goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) The supplied records are validation rules only, so they do not describe the goal and task screens, external events, or the deletion preview in detail. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [tasks/schemas.py:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L19-L19)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: General functions](fn-rules--cap-gen) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127).

## Traceability

| Use case | Code |
|---|---|
