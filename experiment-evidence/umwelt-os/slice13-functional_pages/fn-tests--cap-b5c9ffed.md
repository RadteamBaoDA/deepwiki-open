# Test Scenarios: Account deletion and management

> Coverage is estimated from test names.

## UC-ACC-04: Preview account deletion effects

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-04-01 | GET /api/v1/auth/account/deletion-preview: main flow [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) | the postconditions hold | — |

## UC-ACC-02: Check account deletion progress

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-02-01 | GET /api/v1/auth/account/deletion-status: main flow [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | the postconditions hold | — |
| TS-UC-ACC-02-02 | Exception E1: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | ; no data changed | — |
| TS-UC-ACC-02-03 | Exception E2: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | invariant violated: token must not be None; no data changed | — |

## UC-ACC-03: GET /api/v1/auth/google/callback Google sign-in link

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-03-01 | GET /api/v1/auth/google/callback: main flow [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | the postconditions hold | — |
| TS-UC-ACC-03-02 | Exception E1: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication is temporarily unavailable; no data changed | — |
| TS-UC-ACC-03-03 | Exception E2: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Invalid email identifier; no data changed | — |
| TS-UC-ACC-03-04 | Exception E3: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Invalid email identifier; no data changed | — |
| TS-UC-ACC-03-05 | Exception E4: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication state changed; retry the request; no data changed | — |
| TS-UC-ACC-03-06 | Exception E5: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication required; no data changed | — |
| TS-UC-ACC-03-07 | Exception E6: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Reauthentication required; no data changed | — |
| TS-UC-ACC-03-08 | Exception E7: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | CSRF protection is not configured | — |
| TS-UC-ACC-03-09 | Boundary values of Userinfo sub [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Userinfo sub

| Value | Result |
|---|---|
| 255 | accepted [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| 256 | rejected [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

## UC-ACC-05: Process scheduled account deletions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-05-01 | every thirty seconds: main flow [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | the postconditions hold | — |
| TS-UC-ACC-05-02 | Exception E1: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | invariant violated: operation.account_id and operation.workspace_id must not be None | — |
| TS-UC-ACC-05-03 | Exception E2: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account erasure scope is not authorized | — |
| TS-UC-ACC-05-04 | Exception E3: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account erasure scope is not authorized | — |
| TS-UC-ACC-05-05 | Exception E4: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account deletion lock connection changed | — |
| TS-UC-ACC-05-06 | Exception E5: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account deletion checkpoint changed during cleanup | — |
| TS-UC-ACC-05-07 | Exception E6: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | invariant violated: owner must not be None | — |
| TS-UC-ACC-05-08 | status is failed [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | action rejected, no data changed | — |
| TS-UC-ACC-05-09 | status is succeeded [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | action rejected, no data changed | — |

## UC-ACC-01: Accept account deletion request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-01-01 | accept account deletion Account deletion request: main flow [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | the postconditions hold | — |
| TS-UC-ACC-01-02 | Exception E1: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-03 | Exception E2: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Too many attempts. Wait a minute before trying again.; no data changed | — |
| TS-UC-ACC-01-04 | Exception E3: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication state changed; retry the request; no data changed | — |
| TS-UC-ACC-01-05 | Exception E4: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-06 | Exception E5: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-07 | Exception E6: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-08 | Exception E7: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Invalid email identifier; no data changed | — |
| TS-UC-ACC-01-09 | Exception E8: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Invalid email identifier; no data changed | — |
| TS-UC-ACC-01-10 | Exception E9: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF token is invalid; no data changed | — |
| TS-UC-ACC-01-11 | Exception E10: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF protection is not configured; no data changed | — |
| TS-UC-ACC-01-12 | Exception E11: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | The current password is incorrect.; no data changed | — |
| TS-UC-ACC-01-13 | Exception E12: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-14 | Exception E13: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-15 | Exception E14: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Deletion status unavailable | — |

