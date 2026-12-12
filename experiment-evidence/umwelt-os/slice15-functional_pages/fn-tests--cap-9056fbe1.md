# Test Scenarios: Owner bootstrap and account authentication

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-OWN-02: Check owner account setup status

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-02-01 | GET /api/v1/auth/setup-status: main flow [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | the postconditions hold | — |

## UC-OWN-01: Set up the owner account

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-01-01 | POST /api/v1/auth/setup: main flow [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | the postconditions hold | — |
| TS-UC-OWN-01-02 | Exception E1: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Owner setup is not configured; no data changed | — |
| TS-UC-OWN-01-03 | Exception E2: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-01-04 | Exception E3: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Setup token is invalid; no data changed | — |
| TS-UC-OWN-01-05 | Exception E4: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | CSRF token is invalid; no data changed | — |
| TS-UC-OWN-01-06 | Exception E5: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | CSRF protection is not configured; no data changed | — |
| TS-UC-OWN-01-07 | Exception E6: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Too many authentication attempts; no data changed | — |
| TS-UC-OWN-01-08 | Exception E7: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | A real password hash is required; no data changed | — |
| TS-UC-OWN-01-09 | Exception E8: guard [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Owner is already configured | — |
| TS-UC-OWN-01-10 | Exception E9: validation [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) | Password must contain 12 to 128 characters; no data changed | — |

