# Test Scenarios: Account authentication and session management

> Coverage is estimated from test names.

## UC-AUT-08: Revoke another login session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-08-01 | DELETE /api/v1/auth/sessions/{session id}: main flow [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | the postconditions hold | no matching test found |
| TS-UC-AUT-08-02 | Exception E1: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found; no data changed | no matching test found |
| TS-UC-AUT-08-03 | Exception E2: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Use logout to end the current session; no data changed | no matching test found |
| TS-UC-AUT-08-04 | Exception E3: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found | no matching test found |

## UC-AUT-01: Verify current account session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-01-01 | GET /api/v1/auth/session: main flow [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | the postconditions hold | no matching test found |
| TS-UC-AUT-01-02 | Exception E1: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-01-03 | Exception E2: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-01-04 | Exception E3: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-01-05 | Exception E4: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | ; no data changed | no matching test found |
| TS-UC-AUT-01-06 | Exception E5: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | ; no data changed | no matching test found |
| TS-UC-AUT-01-07 | Exception E6: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-01-08 | Exception E7: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-01-09 | Exception E8: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | ; no data changed | no matching test found |
| TS-UC-AUT-01-10 | Exception E9: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | ; no data changed | no matching test found |
| TS-UC-AUT-01-11 | Exception E10: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-01-12 | Exception E11: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | invariant violated: existing_token must not be None; no data changed | no matching test found |
| TS-UC-AUT-01-13 | Exception E12: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-01-14 | Exception E13: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-01-15 | Exception E14: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | ; no data changed | no matching test found |

## UC-AUT-02: Start Google sign-in

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-02-01 | POST /api/v1/auth/google/start: main flow [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | the postconditions hold | no matching test found |
| TS-UC-AUT-02-02 | Exception E1: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Google sign-in is not configured; no data changed | no matching test found |
| TS-UC-AUT-02-03 | Exception E2: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-02-04 | Exception E3: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-AUT-02-05 | Exception E4: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-AUT-02-06 | Exception E5: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-02-07 | Exception E6: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-AUT-02-08 | Exception E7: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Invitation acceptance is not enabled; no data changed | no matching test found |
| TS-UC-AUT-02-09 | Exception E8: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Invitation enrollment requires anonymous bearer proof; no data changed | no matching test found |
| TS-UC-AUT-02-10 | Exception E9: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Origin is not allowed; no data changed | no matching test found |
| TS-UC-AUT-02-11 | Exception E10: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-02-12 | Exception E11: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-02-13 | Exception E12: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-02-14 | Exception E13: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-AUT-02-15 | Exception E14: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | ; no data changed | no matching test found |
| TS-UC-AUT-02-16 | Exception E15: guard [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-02-17 | Boundary values of invitationtoken [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of invitationtoken

| Value | Result |
|---|---|
| 39 | rejected [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 40 | accepted [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 256 | accepted [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| 257 | rejected [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |

## UC-AUT-03: Unlink Google sign-in from account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-03-01 | POST /api/v1/auth/google/unlink: main flow [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | the postconditions hold | no matching test found |
| TS-UC-AUT-03-02 | Exception E1: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-03-03 | Exception E2: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | ; no data changed | no matching test found |
| TS-UC-AUT-03-04 | Exception E3: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | ; no data changed | no matching test found |
| TS-UC-AUT-03-05 | Exception E4: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-03-06 | Exception E5: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-03-07 | Exception E6: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | ; no data changed | no matching test found |
| TS-UC-AUT-03-08 | Exception E7: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | ; no data changed | no matching test found |
| TS-UC-AUT-03-09 | Exception E8: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-03-10 | Exception E9: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Reauthentication required; no data changed | no matching test found |
| TS-UC-AUT-03-11 | Exception E10: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Google account is not linked; no data changed | no matching test found |
| TS-UC-AUT-03-12 | Exception E11: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Cannot remove the last sign-in method; no data changed | no matching test found |

## UC-AUT-04: Log in account owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-04-01 | POST /api/v1/auth/login: main flow [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | the postconditions hold | no matching test found |
| TS-UC-AUT-04-02 | Exception E1: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-AUT-04-03 | Exception E2: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-AUT-04-04 | Exception E3: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-04-05 | Exception E4: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-AUT-04-06 | Exception E5: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-AUT-04-07 | Exception E6: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-04-08 | Exception E7: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Email or password is incorrect; no data changed | no matching test found |
| TS-UC-AUT-04-09 | Exception E8: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Email or password is incorrect; no data changed | no matching test found |
| TS-UC-AUT-04-10 | Exception E9: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-AUT-04-11 | Exception E10: guard [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | ; no data changed | no matching test found |
| TS-UC-AUT-04-12 | Exception E11: validation [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-AUT-04-13 | Boundary values of Current password [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of Current password

| Value | Result |
|---|---|
| 0 | rejected [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 1 | accepted [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 128 | accepted [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| 129 | rejected [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |

## UC-AUT-05: Log out of the current session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-05-01 | POST /api/v1/auth/logout: main flow [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | the postconditions hold | no matching test found |
| TS-UC-AUT-05-02 | Exception E1: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-05-03 | Exception E2: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | ; no data changed | no matching test found |
| TS-UC-AUT-05-04 | Exception E3: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | ; no data changed | no matching test found |
| TS-UC-AUT-05-05 | Exception E4: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-05-06 | Exception E5: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-05-07 | Exception E6: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | ; no data changed | no matching test found |
| TS-UC-AUT-05-08 | Exception E7: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | ; no data changed | no matching test found |
| TS-UC-AUT-05-09 | Exception E8: guard [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) | CSRF protection is not configured; no data changed | no matching test found |

## UC-AUT-06: Reauthenticate current account session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-06-01 | POST /api/v1/auth/reauthenticate: main flow [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | the postconditions hold | no matching test found |
| TS-UC-AUT-06-02 | Exception E1: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-AUT-06-03 | Exception E2: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-06-04 | Exception E3: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-AUT-06-05 | Exception E4: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-AUT-06-06 | Exception E5: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-06-07 | Exception E6: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-06-08 | Exception E7: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-AUT-06-09 | Exception E8: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | ; no data changed | no matching test found |
| TS-UC-AUT-06-10 | Exception E9: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-06-11 | Exception E10: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | _PASSWORD_INCORRECT; no data changed | no matching test found |
| TS-UC-AUT-06-12 | Exception E11: validation [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Password must contain 12 to 128 characters; no data changed | no matching test found |
| TS-UC-AUT-06-13 | Boundary values of Current password [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | values inside the bounds are accepted, values outside are rejected | no matching test found |

### Boundary values of Current password

| Value | Result |
|---|---|
| 0 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 1 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 128 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 129 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

## UC-AUT-07: Revoke other login sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-07-01 | POST /api/v1/auth/sessions/revoke-others: main flow [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) | the postconditions hold | no matching test found |

## UC-AUT-09: Change account password

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-09-01 | use change password Login Session: main flow [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | the postconditions hold | no matching test found |
| TS-UC-AUT-09-02 | Exception E1: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Too many authentication attempts; no data changed | no matching test found |
| TS-UC-AUT-09-03 | Exception E2: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Authentication required; no data changed | no matching test found |
| TS-UC-AUT-09-04 | Exception E3: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | no matching test found |
| TS-UC-AUT-09-05 | Exception E4: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | no matching test found |
| TS-UC-AUT-09-06 | Exception E5: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Invalid email identifier; no data changed | no matching test found |
| TS-UC-AUT-09-07 | Exception E6: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF token is invalid; no data changed | no matching test found |
| TS-UC-AUT-09-08 | Exception E7: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | no matching test found |
| TS-UC-AUT-09-09 | Exception E8: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | no matching test found |
| TS-UC-AUT-09-10 | Exception E9: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF protection is not configured; no data changed | no matching test found |
| TS-UC-AUT-09-11 | Exception E10: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | New password must differ from the current password; no data changed | no matching test found |

