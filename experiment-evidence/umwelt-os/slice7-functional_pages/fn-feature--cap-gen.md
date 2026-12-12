# General functions

## What It Is For

The General functions feature sets the basic rules that keep account and content information valid in the web app. Account email addresses must be valid before they are accepted. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) Display names can be up to 80 characters long. [account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) When a user changes a password, the current password must be between 1 and 1024 characters long. [auth/deletion_schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_schemas.py#L20-L20) A password confirmation must match the new password. [account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127) Account deletion requires the user to type DELETE to confirm the request. [account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) Exports of goal and task content must carry a content digest in the required format. [goals/schemas.py:250-250](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py#L250-L250) [tasks/schemas.py:113-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/schemas.py#L113-L113) This summary covers only these listed rules and does not describe every capability in the feature. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: General functions](fn-rules--cap-gen) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127).

## Traceability

| Use case | Code |
|---|---|
