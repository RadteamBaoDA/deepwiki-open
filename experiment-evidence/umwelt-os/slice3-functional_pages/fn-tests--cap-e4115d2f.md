# Test Scenarios: Authentication and account access management

> Coverage is estimated from test names.

## UC-AUTH-01: Issue CSRF token

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-01-01 | GET /api/v1/auth/csrf: main flow [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | the postconditions hold | no matching test found |
| TS-UC-AUTH-01-02 | Exception E1: guard [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | CSRF protection is not configured; no data changed | no matching test found |

## UC-AUTH-02: Handle Google sign-in callback

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-02-01 | GET /api/v1/auth/google/callback: main flow [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | the postconditions hold | no matching test found |
| TS-UC-AUTH-02-02 | Exception E1: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication is temporarily unavailable; no data changed | no matching test found |
| TS-UC-AUTH-02-03 | Exception E2: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | ; no data changed | no matching test found |
| TS-UC-AUTH-02-04 | Exception E3: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | ; no data changed | no matching test found |
| TS-UC-AUTH-02-05 | Exception E4: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | ; no data changed | no matching test found |
| TS-UC-AUTH-02-06 | Exception E5: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUTH-02-07 | Exception E6: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | ; no data changed | no matching test found |
| TS-UC-AUTH-02-08 | Exception E7: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | ; no data changed | no matching test found |
| TS-UC-AUTH-02-09 | Boundary values of sub [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of sub

| Value | Result |
|---|---|
| 255 | accepted [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| 256 | rejected [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

## UC-AUTH-03: List user sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-03-01 | GET /api/v1/auth/sessions: main flow [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | no matching test found |

