# Test Scenarios: Authentication and Account Management

> Coverage is estimated from test names.

## UC-VXX-02: Request CSRF token

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-02-01 | UC-VXX-02: main flow [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | the postconditions hold | no matching test found |
| TS-UC-VXX-02-02 | Exception E1: guard [core/auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) | CSRF protection is not configured; no data changed | no matching test found |

## UC-VXX-03: GET /api/v1/auth/google/callback

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-03-01 | UC-VXX-03: main flow [core/auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | the postconditions hold | no matching test found |

## UC-VXX-01: Check current sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-01-01 | UC-VXX-01: main flow [core/auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | the postconditions hold | no matching test found |

## UC-VXX-05: List sign-in sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-05-01 | UC-VXX-05: main flow [core/auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) | the postconditions hold | no matching test found |

## UC-VXX-08: Check first-run owner setup status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-08-01 | UC-VXX-08: main flow [core/auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | the postconditions hold | no matching test found |

## UC-VXX-04: Unlink Google account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-04-01 | UC-VXX-04: main flow [core/auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | the postconditions hold | no matching test found |

## UC-VXX-06: POST /api/v1/auth/login

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-06-01 | UC-VXX-06: main flow [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | the postconditions hold | no matching test found |
| TS-UC-VXX-06-02 | Exception E1: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Origin is not allowed; no data changed | no matching test found |
| TS-UC-VXX-06-03 | Exception E2: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-VXX-06-04 | Exception E3: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-VXX-06-05 | Exception E4: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-VXX-06-06 | Exception E5: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-VXX-06-07 | Exception E6: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-VXX-06-08 | Exception E7: guard [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-VXX-06-09 | Exception E8: validation [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-VXX-06-10 | Boundary values of password [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of password

| Value | Result |
|---|---|
| 0 | rejected [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 1 | accepted [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 128 | accepted [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 129 | rejected [core/auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |

## UC-VXX-07: End user sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-VXX-07-01 | UC-VXX-07: main flow [core/auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | the postconditions hold | no matching test found |

