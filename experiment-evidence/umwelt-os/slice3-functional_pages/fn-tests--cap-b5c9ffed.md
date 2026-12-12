# Test Scenarios: Account deletion and erasure

> Coverage is estimated from test names.

## UC-ACC-03: Preview account deletion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-03-01 | GET /api/v1/auth/account/deletion-preview: main flow [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) | the postconditions hold | no matching test found |

## UC-ACC-02: Read account deletion progress

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-02-01 | GET /api/v1/auth/account/deletion-status: main flow [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | the postconditions hold | no matching test found |
| TS-UC-ACC-02-02 | Exception E1: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | deletion_receipt_unavailable; no data changed | no matching test found |
| TS-UC-ACC-02-03 | Exception E2: guard [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | invariant violated: token must not be None; no data changed | no matching test found |

## UC-ACC-04: Purge expired account deletion requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-04-01 | every thirty seconds: main flow [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | the postconditions hold | no matching test found |

## UC-ACC-01: Delete user account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACC-01-01 | accept account deletion Account Deletion Request: main flow [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | the postconditions hold | no matching test found |
| TS-UC-ACC-01-02 | Exception E1: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | deletion_preview_required; no data changed | no matching test found |
| TS-UC-ACC-01-03 | Exception E2: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-ACC-01-04 | Exception E3: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Authentication required; no data changed | no matching test found |
| TS-UC-ACC-01-05 | Exception E4: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | no matching test found |
| TS-UC-ACC-01-06 | Exception E5: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | no matching test found |
| TS-UC-ACC-01-07 | Exception E6: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-ACC-01-08 | Exception E7: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-ACC-01-09 | Exception E8: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | no matching test found |
| TS-UC-ACC-01-10 | Exception E9: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | no matching test found |
| TS-UC-ACC-01-11 | Exception E10: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-ACC-01-12 | Exception E11: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Password is incorrect; no data changed | no matching test found |
| TS-UC-ACC-01-13 | Exception E12: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | ; no data changed | no matching test found |
| TS-UC-ACC-01-14 | Exception E13: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | deletion_preview_required; no data changed | no matching test found |
| TS-UC-ACC-01-15 | Exception E14: guard [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | Deletion status unavailable | no matching test found |
| TS-UC-ACC-01-16 | Role administrator viewer without permission [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | action denied, no data changed | no matching test found |
| TS-UC-ACC-01-17 | Role non-admin viewer without permission [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | action denied, no data changed | no matching test found |
| TS-UC-ACC-01-18 | Role require account without permission [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | action denied, no data changed | no matching test found |
| TS-UC-ACC-01-19 | Role task write tools without permission [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | action denied, no data changed | no matching test found |

