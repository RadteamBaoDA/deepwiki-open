# System Overview

## Purpose and Scope



```mermaid
flowchart TB
  a1("User with account write access")
  a2("Signed-in user")
  a3("Visitor")
  a4("User with workspace write access")
  a5("User with workspace observer read access")
  a6("Timer")
  a7("External client")
  a8("User not determined")
  subgraph sys1["System"]
    c1["AuthSession"]
    c2["Goal"]
    c3["Persistence model representing an actio…"]
    c4["AccountDeletionOperation"]
    c5["Auth"]
    c6["Owner"]
    c7["Account"]
  end
  a1 --> c1
  a2 --> c1
  a3 --> c1
  a4 --> c2
  a5 --> c2
  a4 --> c3
  a5 --> c3
  a2 --> c4
  a3 --> c4
  a6 --> c4
  a1 --> c4
  a3 --> c5
  a2 --> c5
  a7 --> c6
  a3 --> c6
  a8 --> c7
```

[apps/web/src/modules/account/change-password-dialog.tsx:39-39]() [core/auth/routes.py:1256-1257]()

## Features

| Capability | What it does | Use cases | Page |
|---|---|---|---|
| AuthSession |  [apps/web/src/modules/account/change-password-dialog.tsx:39-39]() [core/auth/routes.py:1256-1257]() | UC-AUT-09, UC-AUT-03, UC-AUT-01, UC-AUT-02, UC-AUT-04, UC-AUT-05 +4 | [Open](fn-feature--cap-fc749882) |
| Goal |  [apps/web/src/modules/goals/api.ts:69-69]() [apps/web/src/modules/goals/api.ts:13-13]() | UC-GOA-02, UC-GOA-03, UC-GOA-01, UC-GOA-05, UC-GOA-04 | [Open](fn-feature--cap-3f0d8680) |
| Persistence model representing an actionable owner task. |  [apps/web/src/modules/tasks/api.ts:85-85]() [apps/web/src/modules/tasks/api.ts:29-29]() | UC-TAS-03, UC-TAS-04, UC-TAS-05, UC-TAS-01, UC-TAS-02, UC-TAS-06 | [Open](fn-feature--cap-81273fd8) |
| AccountDeletionOperation |  [apps/web/src/modules/account/deletion-api.ts:32-40]() [core/auth/deletion_routes.py:58-59]() | UC-ACC-03, UC-ACC-02, UC-ACC-04, UC-ACC-01 | [Open](fn-feature--cap-b5c9ffed) |
| Auth |  [core/auth/routes.py:286-287]() [core/auth/routes.py:1031-1032]() | UC-AUTH-01, UC-AUTH-02, UC-AUTH-03 | [Open](fn-feature--cap-e4115d2f) |
| Owner |  [core/auth/routes.py:234-235]() [core/auth/routes.py:241-242]() | UC-OWN-02, UC-OWN-01 | [Open](fn-feature--cap-9056fbe1) |
| Account |  [apps/web/src/modules/account/account-deletion.tsx:52-52]() [apps/web/src/modules/account/preferences-dialog.tsx:408-408]() | UC-OTH-01, UC-OTH-02 | [Open](fn-feature--cap-d0941e68) |

## Roles and Permissions

| Role | UC-AUT-09 | UC-ACC-03 | UC-ACC-02 | UC-AUTH-01 | UC-AUTH-02 | UC-AUT-03 | UC-AUT-01 | UC-AUTH-03 | UC-OWN-02 | UC-AUT-02 | UC-AUT-04 | UC-AUT-05 | UC-AUT-06 | UC-AUT-07 | UC-AUT-08 | UC-OWN-01 | UC-ACC-04 | UC-GOA-02 | UC-TAS-03 | UC-GOA-03 | UC-TAS-04 | UC-TAS-05 | UC-ACC-01 | UC-AUT-10 | UC-GOA-01 | UC-TAS-01 | UC-TAS-02 | UC-OTH-01 | UC-GOA-05 | UC-OTH-02 | UC-GOA-04 | UC-TAS-06 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| administrator viewer [apps/web/src/modules/tasks/task-list.tsx:184-184]() | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| non-admin viewer [apps/web/src/modules/tasks/task-detail.tsx:357-357]() [apps/web/src/modules/tasks/task-detail.tsx:405-405]() | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| require_account [core/auth/deletion_routes.py:62-62]() | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| require_account_write [core/auth/deletion_routes.py:89-89]() | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| task write tools [modules/tasks/tools.py:162-162]() | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## Traceability

| Item | Code |
|---|---|
| AuthSession | `revoke_session`, `google_status`, `auth_session`, `google_start`, `google_unlink`, `login`, `logout`, `reauthenticate`, `revoke_other_sessions`, `useChangePassword` [apps/web/src/modules/account/change-password-dialog.tsx:39-39]() [core/auth/routes.py:1256-1257]() [core/auth/routes.py:617-618]() [core/auth/routes.py:1153-1154]() [core/auth/routes.py:698-699]() [core/auth/routes.py:1133-1134]() [core/auth/routes.py:294-295]() [core/auth/routes.py:1186-1187]() [core/auth/routes.py:630-631]() [core/auth/routes.py:1237-1238]() |
| Goal | `deleteGoal`, `updateGoal`, `createGoal` [apps/web/src/modules/goals/api.ts:69-69]() [apps/web/src/modules/goals/api.ts:13-13]() [apps/web/src/modules/goals/api.ts:56-56]() [apps/web/src/modules/goals/api.ts:44-44]() [apps/web/src/modules/tasks/api.ts:60-60]() [apps/web/src/modules/goals/goal-form.tsx:424-424]() |
| Persistence model representing an actionable owner task. | `deleteTask`, `updateTask`, `acceptPlan`, `createTask` [apps/web/src/modules/tasks/api.ts:85-85]() [apps/web/src/modules/tasks/api.ts:29-29]() [apps/web/src/modules/tasks/api.ts:34-34]() [apps/web/src/modules/tasks/api.ts:72-72]() [apps/web/src/modules/goals/api.ts:79-79]() |
| AccountDeletionOperation | `preview_account_deletion`, `account_deletion_status`, `recover_account_deletions`, `acceptAccountDeletion` [apps/web/src/modules/account/deletion-api.ts:32-40]() [core/auth/deletion_routes.py:58-59]() [core/auth/deletion_routes.py:136-137]() [core/auth/deletion_worker.py:167-167]() |
| Auth | `csrf`, `google_callback`, `list_sessions` [core/auth/routes.py:286-287]() [core/auth/routes.py:1031-1032]() [core/auth/routes.py:1208-1209]() |
| Owner | `setup_status`, `create_owner` [core/auth/routes.py:234-235]() [core/auth/routes.py:241-242]() |
| Account | `usePreferencesSave` [apps/web/src/modules/account/account-deletion.tsx:52-52]() [apps/web/src/modules/account/preferences-dialog.tsx:408-408]() |
