# Account authentication and session management

## What It Is For

The account authentication and session management feature lets users see the sessions tied to their account. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) External clients can also retrieve the list of sessions associated with an account, which supports oversight by connected systems. [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) The feature can issue a CSRF token to an external client so that the client's later form submissions can be verified. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) Fetching this security token helps protect form submissions from forged requests before they are accepted. Together, these capabilities give business readers a clear view of how session visibility and form protection serve both users and connected clients. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

## Who Uses It

- External client
- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-AUTH-01 | [Issue a CSRF token to an external client](fn-uc--UC-AUTH-01) | command | External client [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | [List account sessions](fn-uc--UC-AUTH-02) | command | External client [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
