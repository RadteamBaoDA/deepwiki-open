# Business Rules: Account authentication and owner bootstrap

## Rules

| Class | Rules |
|---|---|
| validation | 14 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-OWN-01 | Setup display name must pass its custom check [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) | validation | api |  |
| BR-OWN-02 | Setup display name must be at most 200 characters long [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) | validation | api |  |
| BR-OWN-03 | Change password new password must be at least 12 characters long [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) | validation | api |  |
| BR-OWN-04 | Next must be at least 12 characters long [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) | validation | ui |  |
| BR-OWN-05 | Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) | validation | api |  |
| BR-OWN-06 | Setup password must be between 12 and 128 characters long [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) | validation | api |  |
| BR-OWN-07 | Rejected with "Owner is already configured" when the database error is an owner conflict caused by a competing setup [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) | validation | — |  |
| BR-OWN-08 | Rejected with "Origin is not allowed" when the origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | validation | — |  |
| BR-OWN-09 | Rejected with "CSRF token is invalid" when the CSRF token is invalid [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | validation | — |  |
| BR-OWN-10 | Rejected with "Password is incorrect" when the submitted current password does not match the owner's password [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) | validation | — |  |
| BR-OWN-11 | Rejected with "Owner setup is not configured" when the configured setup token is empty [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | validation | — |  |
| BR-OWN-12 | Rejected with "A real password hash is required" when the password hash is empty [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | validation | — |  |
| BR-OWN-13 | Rejected with "Setup token is invalid" when the setup token is missing or does not match the configured setup token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | validation | — |  |
| BR-OWN-14 | Rejected with "New password must differ from the current password" when the new password matches the current password [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-OWN-01 | `SetupRequest.display_name (custom)` [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) |
| BR-OWN-02 | `SetupRequest.display_name (max_length)` [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) |
| BR-OWN-03 | `ChangePasswordRequest.newPassword (min_length)` [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) |
| BR-OWN-04 | `next (min_length)` [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) |
| BR-OWN-05 | `SetupRequest.password (max_length)` [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| BR-OWN-06 | `SetupRequest.password (min_length)` [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| BR-OWN-07 | `guard:core/auth/routes.py:279` [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) |
| BR-OWN-08 | `guard:create_owner:261` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| BR-OWN-09 | `guard:create_owner:266` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| BR-OWN-10 | `guard:core/auth/routes.py:670` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| BR-OWN-11 | `guard:create_owner:259` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| BR-OWN-12 | `guard:provision_bootstrap_account_in_uow:password-hash-missing` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| BR-OWN-13 | `guard:create_owner:263` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| BR-OWN-14 | `password_must_differ` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
