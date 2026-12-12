# Test Scenarios: Account authentication and session management

> Coverage is estimated from test names.

## UC-AUTH-01: GET /api/v1/auth/csrf

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-01-01 | GET /api/v1/auth/csrf: main flow [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | the postconditions hold | — |
| TS-UC-AUTH-01-02 | Exception E1: guard [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | CSRF protection is not configured; no data changed | — |

## UC-AUTH-02: Check current sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-02-01 | GET /api/v1/auth/sessions: main flow [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | — |

