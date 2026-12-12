# Test Scenarios: Account deletion and data erasure

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-ACC-03: Preview account deletion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-03-01 | GET /api/v1/auth/account/deletion-preview: main flow [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) | the postconditions hold | — |

## UC-ACC-02: Check account deletion status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-02-01 | GET /api/v1/auth/account/deletion-status: main flow [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | the postconditions hold | — |
| TS-UC-ACC-02-02 | Exception E1: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | ; no data changed | — |
| TS-UC-ACC-02-03 | Exception E2: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | invariant violated: token must not be None; no data changed | — |

## UC-ACC-04: Run background account deletion sweeps

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-04-01 | every thirty seconds: main flow [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | the postconditions hold | — |
| TS-UC-ACC-04-02 | Exception E1: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | invariant violated: operation.account_id and operation.workspace_id must not be None | — |
| TS-UC-ACC-04-03 | Exception E2: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account erasure scope is not authorized | — |
| TS-UC-ACC-04-04 | Exception E3: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account erasure scope is not authorized | — |
| TS-UC-ACC-04-05 | Exception E4: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account deletion lock connection changed | — |
| TS-UC-ACC-04-06 | Exception E5: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | Account deletion checkpoint changed during cleanup | — |
| TS-UC-ACC-04-07 | Exception E6: guard [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | invariant violated: owner must not be None | — |
| TS-UC-ACC-04-08 | status is succeeded [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | action rejected, no data changed | — |

## UC-ACC-01: Delete account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-01-01 | accept account deletion Account Deletion Request: main flow [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | the postconditions hold | — |
| TS-UC-ACC-01-02 | Exception E1: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-03 | Exception E2: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Too many attempts. Wait a minute before trying again.; no data changed | — |
| TS-UC-ACC-01-04 | Exception E3: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication state changed; retry the request; no data changed | — |
| TS-UC-ACC-01-05 | Exception E4: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-06 | Exception E5: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-07 | Exception E6: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | — |
| TS-UC-ACC-01-08 | Exception E7: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF token is invalid; no data changed | — |
| TS-UC-ACC-01-09 | Exception E8: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF protection is not configured; no data changed | — |
| TS-UC-ACC-01-10 | Exception E9: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | The current password is incorrect.; no data changed | — |
| TS-UC-ACC-01-11 | Exception E10: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-12 | Exception E11: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | — |
| TS-UC-ACC-01-13 | Exception E12: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Deletion status unavailable | — |

