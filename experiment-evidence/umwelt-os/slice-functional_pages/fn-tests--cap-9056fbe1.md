# Test Scenarios: Owner authentication and account management

> Coverage is estimated from test names.

## UC-OWN-03: GET /api/v1/auth/google/status google identity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-03-01 | UC-OWN-03: main flow [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | the postconditions hold | no matching test found |
| TS-UC-OWN-03-02 | Exception E1: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-03-03 | Exception E2: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-03-04 | Exception E3: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-03-05 | Exception E4: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | ; no data changed | no matching test found |
| TS-UC-OWN-03-06 | Exception E5: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | ; no data changed | no matching test found |
| TS-UC-OWN-03-07 | Exception E6: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-OWN-03-08 | Exception E7: guard [core/auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | no matching test found |

## UC-OWN-02: POST /api/v1/auth/google/start Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-02-01 | UC-OWN-02: main flow [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | the postconditions hold | no matching test found |
| TS-UC-OWN-02-02 | Exception E1: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Google sign-in is not configured; no data changed | no matching test found |
| TS-UC-OWN-02-03 | Exception E2: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-OWN-02-04 | Exception E3: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-OWN-02-05 | Exception E4: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-OWN-02-06 | Exception E5: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-OWN-02-07 | Exception E6: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Origin is not allowed; no data changed | no matching test found |
| TS-UC-OWN-02-08 | Exception E7: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-09 | Exception E8: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-10 | Exception E9: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-11 | Exception E10: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-OWN-02-12 | Exception E11: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-OWN-02-13 | Exception E12: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-OWN-02-14 | Exception E13: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-15 | Exception E14: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-OWN-02-16 | Exception E15: guard [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-02-17 | Boundary values of invitationtoken [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of invitationtoken

| Value | Result |
|---|---|
| 39 | rejected [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 40 | accepted [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 256 | accepted [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 257 | rejected [core/auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |

## UC-OWN-04: POST /api/v1/auth/reauthenticate Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-04-01 | UC-OWN-04: main flow [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | the postconditions hold | no matching test found |
| TS-UC-OWN-04-02 | Exception E1: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-OWN-04-03 | Exception E2: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-04-04 | Exception E3: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Authentication state changed; retry the request; no data changed | no matching test found |
| TS-UC-OWN-04-05 | Exception E4: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Authentication required; no data changed | no matching test found |
| TS-UC-OWN-04-06 | Exception E5: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-OWN-04-07 | Exception E6: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-OWN-04-08 | Exception E7: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-OWN-04-09 | Exception E8: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-OWN-04-10 | Exception E9: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-OWN-04-11 | Exception E10: guard [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-OWN-04-12 | Exception E11: validation [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-OWN-04-13 | Boundary values of password [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of password

| Value | Result |
|---|---|
| 0 | rejected [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 1 | accepted [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 128 | accepted [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 129 | rejected [core/auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

## UC-OWN-01: POST /api/v1/auth/setup Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-01-01 | UC-OWN-01: main flow [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | the postconditions hold | no matching test found |
| TS-UC-OWN-01-02 | Exception E1: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Owner setup is not configured; no data changed | no matching test found |
| TS-UC-OWN-01-03 | Exception E2: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | ; no data changed | no matching test found |
| TS-UC-OWN-01-04 | Exception E3: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | ; no data changed | no matching test found |
| TS-UC-OWN-01-05 | Exception E4: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-OWN-01-06 | Exception E5: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-OWN-01-07 | Exception E6: guard [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | A real password hash is required; no data changed | no matching test found |
| TS-UC-OWN-01-08 | Exception E7: validation [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-OWN-01-09 | Boundary values of password [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of password

| Value | Result |
|---|---|
| 0 | rejected [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 1 | accepted [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 128 | accepted [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| 129 | rejected [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

