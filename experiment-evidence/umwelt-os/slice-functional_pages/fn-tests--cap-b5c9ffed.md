# Test Scenarios: Account authentication and account deletion

> Coverage is estimated from test names.

## UC-ACCO-02: Preview account deletion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACCO-02-01 | UC-ACCO-02: main flow [core/auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) | the postconditions hold | no matching test found |

## UC-ACCO-01: Read account deletion status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACCO-01-01 | UC-ACCO-01: main flow [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | the postconditions hold | no matching test found |
| TS-UC-ACCO-01-02 | Exception E1: guard [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | deletion_receipt_unavailable; no data changed | no matching test found |
| TS-UC-ACCO-01-03 | Exception E2: guard [core/auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) | invariant violated: token must not be None; no data changed | no matching test found |

## UC-ACCO-03: Process account deletion requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-ACCO-03-01 | UC-ACCO-03: main flow [core/auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) | the postconditions hold | no matching test found |

