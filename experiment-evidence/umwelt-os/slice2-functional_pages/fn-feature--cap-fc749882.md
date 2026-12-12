# AuthSession

## What It Is For

Users can sign in with a password or with Google, check that their current session is still valid, and log out. They can also end a specific session or revoke all other signed-in sessions, so they can close access from places they no longer use. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) A session cannot be ended from the revoke-by-identifier path while it is the current session, and the user is directed to log out instead. [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) Sensitive changes, such as changing a password or unlinking Google, require the user to confirm their identity again before they can proceed. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) A recent authentication is required, and the user is asked to reauthenticate if their last check is missing or more than 5 minutes old. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) Owners can remove a Google sign-in link while keeping another way to sign in, which prevents them from being locked out. [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) Google sign-in is rejected when the required Google settings are not in place. [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) External clients use the feature to confirm that a user's session is still valid, eligible, and protected against forged requests. [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) Starting Google sign-in or accepting an invitation is allowed only after input, security, and account checks pass. [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) Logging out for an external client follows the same rule, and it is permitted only after account and protection checks pass. [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) Sign-in fails with a single message when no matching account exists or the password is wrong, so the system does not reveal which of the two was incorrect. [auth/routes.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L372-L373) Requests that change data must include a valid protection token and come from an allowed origin. [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722)

## Who Uses It

- External client [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)
- User [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUT-08 | [Revoke another login session](fn-uc--UC-AUT-08) | command | External client [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-01 | [Check current user session](fn-uc--UC-AUT-01) | command | External client [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | [Start Google sign-in for an external client](fn-uc--UC-AUT-02) | command | External client [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-03 | [Unlink Google sign-in from account](fn-uc--UC-AUT-03) | command | External client [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-04 | [Authenticate user with password](fn-uc--UC-AUT-04) | command | External client [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-05 | [Log out user session](fn-uc--UC-AUT-05) | command | External client [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-06 | [Reauthenticate account owner](fn-uc--UC-AUT-06) | command | External client [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-07 | [Revoke other login sessions](fn-uc--UC-AUT-07) | command | External client [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-09 | [Change password](fn-uc--UC-AUT-09) | command | User (not determined) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

## Screens

| Screen | Route |
|---|---|
| screen:Password changed. Other sessions were signed out. [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |

## Data

- Login Session [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)
- Account Owner [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)
- identity 

## Rules

The business rules of this feature are listed in [Business Rules: AuthSession](fn-rules--cap-fc749882) [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-fc749882 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-08 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-03 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-04 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-05 | `logout` [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-06 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-07 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-09 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
