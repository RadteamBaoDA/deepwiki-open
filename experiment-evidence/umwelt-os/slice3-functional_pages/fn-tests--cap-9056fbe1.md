# Test Scenarios: Owner authentication and account access management

> Coverage is estimated from test names.

## UC-OWN-02: Check Google sign-in availability

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-02-01 | GET /api/v1/auth/google/status: main flow [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | the postconditions hold | no matching test found |
| TS-UC-OWN-02-02 | Exception E1: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-03 | Exception E2: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-04 | Exception E3: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-05 | Exception E4: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | ; no data changed | no matching test found |
| TS-UC-OWN-02-06 | Exception E5: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | ; no data changed | no matching test found |
| TS-UC-OWN-02-07 | Exception E6: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-OWN-02-08 | Exception E7: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |

## UC-OWN-03: Check sign-in setup status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-03-01 | GET /api/v1/auth/setup-status: main flow [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | the postconditions hold | no matching test found |

## UC-OWN-01: Set up owner account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-01-01 | POST /api/v1/auth/setup: main flow [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | the postconditions hold | no matching test found |
| TS-UC-OWN-01-02 | Exception E1: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Owner setup is not configured; no data changed | no matching test found |
| TS-UC-OWN-01-03 | Exception E2: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Origin is not allowed; no data changed | no matching test found |
| TS-UC-OWN-01-04 | Exception E3: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Setup token is invalid; no data changed | no matching test found |
| TS-UC-OWN-01-05 | Exception E4: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-OWN-01-06 | Exception E5: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | ; no data changed | no matching test found |
| TS-UC-OWN-01-07 | Exception E6: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | ; no data changed | no matching test found |
| TS-UC-OWN-01-08 | Exception E7: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-OWN-01-09 | Exception E8: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-OWN-01-10 | Exception E9: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | A real password hash is required; no data changed | no matching test found |
| TS-UC-OWN-01-11 | Exception E10: validation [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-OWN-01-12 | Boundary values of Current password [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of Current password

| Value | Result |
|---|---|
| 0 | rejected [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 1 | accepted [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 128 | accepted [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 129 | rejected [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

