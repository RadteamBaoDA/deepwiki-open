# Test Scenarios: Account authentication and lifecycle management

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-GOO-01: GET /api/v1/auth/google/callback Google Sign-In Link

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOO-01-01 | GET /api/v1/auth/google/callback: main flow [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | the postconditions hold | — |
| TS-UC-GOO-01-02 | Exception E1: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication is temporarily unavailable; no data changed | — |
| TS-UC-GOO-01-03 | Exception E2: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Redirect to /login?google=error or /knowledge/documents?google=error; no data changed | — |
| TS-UC-GOO-01-04 | Boundary values of Userinfo sub [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Userinfo sub

| Value | Result |
|---|---|
| 255 | accepted [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| 256 | rejected [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

## UC-GOO-02: Unlink Google sign-in from account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-GOO-02-01 | POST /api/v1/auth/google/unlink: main flow [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | the postconditions hold | — |
| TS-UC-GOO-02-02 | Exception E1: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication state changed; retry the request; no data changed | — |
| TS-UC-GOO-02-03 | Exception E2: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-GOO-02-04 | Exception E3: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-GOO-02-05 | Exception E4: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Authentication required; no data changed | — |
| TS-UC-GOO-02-06 | Exception E5: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF token is invalid; no data changed | — |
| TS-UC-GOO-02-07 | Exception E6: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | CSRF protection is not configured; no data changed | — |
| TS-UC-GOO-02-08 | Exception E7: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Reauthentication required; no data changed | — |
| TS-UC-GOO-02-09 | Exception E8: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Google account is not linked; no data changed | — |
| TS-UC-GOO-02-10 | Exception E9: guard [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) | Cannot remove the last sign-in method; no data changed | — |

