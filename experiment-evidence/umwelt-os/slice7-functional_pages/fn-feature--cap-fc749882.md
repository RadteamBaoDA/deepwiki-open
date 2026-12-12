# Account authentication and session management

## What It Is For

This feature lets owners sign in to the web app with a password or a Google account, and it manages how long each signed-in session lasts. Signed-in owners can view their current session, end one of their other sessions, or end all other sessions at once. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) The system blocks an attempt to end another session if that session is invalid, is the current one, or does not exist. [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) Signing out ends the owner's current session after the system verifies the request. [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) Changing the account password ends all existing sessions and issues a new one. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) For sensitive actions, the owner must reauthenticate by confirming their password. Owners can check and change how their Google sign-in is linked from their account. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) An owner can remove the Google sign-in link, but only if at least one working sign-in method remains. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) Owners can also begin Google sign-in, but only when the request passes all required checks. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) External clients can confirm that their login session is still valid and receive a current request-forgery protection token. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) They can also check whether a signed-in owner's Google sign-in status is available, as long as the session is still valid. [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) - Login identifiers may be up to 320 characters. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) - Login passwords must have at least one character. [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) - New passwords must be at least 12 characters. [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) - Reauthentication passwords must be between 1 and 128 characters. [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) - Google start invitation tokens must be between 40 and 256 characters. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8)

## Who Uses It

- External client
- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUT-09 | [Revoke another login session](fn-uc--UC-AUT-09) | command | External client [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | [Check Google sign-in status](fn-uc--UC-AUT-03) | command | External client [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | [Return current login session status](fn-uc--UC-AUT-01) | command | External client [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | [Start Google sign-in](fn-uc--UC-AUT-02) | command | External client [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | [Unlink Google sign-in account](fn-uc--UC-AUT-04) | command | External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-05 | [Authenticate owner sign-in with password](fn-uc--UC-AUT-05) | command | External client [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-06 | [End owner login session](fn-uc--UC-AUT-06) | command | External client [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-07 | [Confirm owner password for reauthentication](fn-uc--UC-AUT-07) | command | External client [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-08 | [Revoke other login sessions](fn-uc--UC-AUT-08) | command | External client [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-10 | [Change account password](fn-uc--UC-AUT-10) | command | User (not determined) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

## Screens

| Screen | Route |
|---|---|
| Change password dialog [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |

## Data

- Login Session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- Owner [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- identity 

## Rules

The business rules of this feature are listed in [Business Rules: Account authentication and session management](fn-rules--cap-fc749882) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8).

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-09 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | `google_status` [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-05 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-06 | `logout` [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-07 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-08 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-10 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
