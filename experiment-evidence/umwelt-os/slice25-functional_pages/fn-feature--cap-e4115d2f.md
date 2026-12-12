# Authentication and session management

## What It Is For

The authentication and session management feature issues security tokens that help protect sign-in requests from forgery. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) A visitor can request one of these tokens before attempting to sign in. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

```mermaid
flowchart LR
  u1["Issue CSRF token"]
  a1("Visitor")
  u2["Check signed-in session status"]
  a2("Signed-in user")
  a1 --> u1
  a2 --> u2
```

[auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

## Who Uses It

- Signed-in user
- User
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUTH-01 | Issue CSRF token | Visitor calls GET /api/v1/auth/csrf. | GET /api/v1/auth/csrf | [Open](fn-uc--UC-AUTH-01) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | Check signed-in session status | Signed-in user calls GET /api/v1/auth/sessions. | GET /api/v1/auth/sessions | [Open](fn-uc--UC-AUTH-02) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
