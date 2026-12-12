# Test Scenarios: Authentication and session management

> Coverage is estimated from test names.

## UC-AUT-02: Revoke another sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-02-01 | UC-AUT-02: main flow [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | the postconditions hold | no matching test found |
| TS-UC-AUT-02-02 | Exception E1: guard [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found; no data changed | no matching test found |
| TS-UC-AUT-02-03 | Exception E2: guard [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Use logout to end the current session; no data changed | no matching test found |
| TS-UC-AUT-02-04 | Exception E3: guard [core/auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found | no matching test found |

## UC-AUT-01: Revoke other sign-in sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-01-01 | UC-AUT-01: main flow [core/auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) | the postconditions hold | no matching test found |

