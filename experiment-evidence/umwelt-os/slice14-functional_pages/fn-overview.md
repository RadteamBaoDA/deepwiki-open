# System Overview

## Purpose and Scope

This system lets people sign in, manage their account, and run their strategic goals and tasks in one web application. Users can sign in with a password or with Google sign-in, check their current session, and log out. Signed-in users can reauthenticate, revoke individual or all other sessions, and unlink Google sign-in from their account.

```mermaid
flowchart TB
  a1("Signed-in user")
  a2("User")
  a3("Timer")
  a4("Visitor")
  subgraph sys1["System"]
    c1["Authentication and session management"]
    c2["Goal and task management for owners"]
    c3["Account deletion and recovery"]
    c4["Task and goal management"]
    c5["Authentication and owner account bootst…"]
    c6["Account and preferences management"]
    c7["Account authentication and session mana…"]
    c8["General functions"]
  end
  a1 --> c1
  a2 --> c1
  a1 --> c2
  a2 --> c2
  a1 --> c3
  a3 --> c3
  a1 --> c4
  a2 --> c4
  a2 --> c5
  a4 --> c5
  a1 --> c6
  a1 --> c7
  a4 --> c7
```

[account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

## Features

| Capability | What it does | Use cases | Page |
|---|---|---|---|
| Authentication and session management | Users sign in with password or Google OAuth, check their current session, and log out. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | UC-AUT-09, UC-AUT-03, UC-AUT-01, UC-AUT-02, UC-AUT-04, UC-AUT-05 +4 | [Open](fn-feature--cap-fc749882) |
| Goal and task management for owners | Owners create, view, update and delete strategic goals and actionable tasks in the web app. [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) | UC-GOA-02, UC-GOA-03, UC-GOA-01, UC-GOA-05, UC-GOA-04 | [Open](fn-feature--cap-3f0d8680) |
| Account deletion and recovery | Signed-in users can preview and accept account deletion from the account screen. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) | UC-ACC-04, UC-ACC-02, UC-ACC-03, UC-ACC-05, UC-ACC-01 | [Open](fn-feature--cap-b5c9ffed) |
| Task and goal management | Owners manage actionable tasks, including listing, viewing, creating, editing, deleting, and completing them. [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) | UC-TAS-03, UC-TAS-04, UC-TAS-05, UC-TAS-01, UC-TAS-02, UC-TAS-06 | [Open](fn-feature--cap-81273fd8) |
| Authentication and owner account bootstrap | The core auth package provides authentication, sessions, owner bootstrap, Google OAuth, and password reauthentication. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | UC-OWN-02, UC-OWN-01 | [Open](fn-feature--cap-9056fbe1) |
| Account and preferences management | Lets signed-in users manage their account, including preferences, password changes, Google account linking, and account deletion and its status. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) | UC-OTH-01, UC-OTH-02 | [Open](fn-feature--cap-d0941e68) |
| Account authentication and session management | The capability provides authentication, session handling, and CSRF protection for the core auth package. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | UC-AUTH-01, UC-AUTH-02 | [Open](fn-feature--cap-e4115d2f) |
| General functions |   | — | [Open](fn-feature--cap-gen) |

## Roles and Permissions

| Role | UC-AUT-09 | UC-ACC-04 | UC-ACC-02 | UC-AUTH-01 | UC-ACC-03 | UC-AUT-03 | UC-AUT-01 | UC-AUTH-02 | UC-OWN-02 | UC-AUT-02 | UC-AUT-04 | UC-AUT-05 | UC-AUT-06 | UC-AUT-07 | UC-AUT-08 | UC-OWN-01 | UC-ACC-05 | UC-GOA-02 | UC-TAS-03 | UC-GOA-03 | UC-TAS-04 | UC-TAS-05 | UC-ACC-01 | UC-AUT-10 | UC-GOA-01 | UC-TAS-01 | UC-TAS-02 | UC-OTH-01 | UC-GOA-05 | UC-OTH-02 | UC-GOA-04 | UC-TAS-06 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| administrator viewer [tasks/task-list.tsx:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-list.tsx#L184-L184) | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| non-admin viewer [tasks/task-detail.tsx:357-357](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L357-L357) [tasks/task-detail.tsx:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/task-detail.tsx#L405-L405) | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| require account [auth/deletion_routes.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L62-L62) | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| require account write [auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89) | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| task write tools [tasks/tools.py:162-162](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/tools.py#L162-L162) | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## Traceability

| Item | Code |
|---|---|
| Authentication and session management | `revoke_session`, `google_status`, `auth_session`, `google_start`, `google_unlink`, `login`, `logout`, `reauthenticate`, `revoke_other_sessions`, `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| Goal and task management for owners | `deleteGoal`, `updateGoal`, `createGoal` [goals/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L69-L69) [tasks/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L85-L85) [goals/api.ts:13-13](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L13-L13) [tasks/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L34-L34) [goals/api.ts:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L56-L56) [tasks/api.ts:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L72-L72) [goals/api.ts:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L44-L44) [tasks/api.ts:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L60-L60) [goals/goal-form.tsx:424-424](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-form.tsx#L424-L424) |
| Account deletion and recovery | `preview_account_deletion`, `account_deletion_status`, `google_callback`, `recover_account_deletions`, `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| Task and goal management | `deleteTask`, `updateTask`, `acceptPlan`, `createTask` [tasks/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/tasks/api.ts#L29-L29) [goals/api.ts:79-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/api.ts#L79-L79) |
| Authentication and owner account bootstrap | `setup_status`, `create_owner` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| Account and preferences management | `usePreferencesSave` [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| Account authentication and session management | `csrf`, `list_sessions` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
| General functions | —  |
