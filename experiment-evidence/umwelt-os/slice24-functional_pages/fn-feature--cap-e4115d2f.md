# Authentication and account lifecycle

## What It Is For

The authentication and account lifecycle feature supports how people log in and manage their sign-in sessions. A visitor can request a security token before signing in, which supports the login controls. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

```mermaid
flowchart LR
  u1["GET /api/v1/auth/csrf"]
  a1("Visitor")
  u2["View own sign-in sessions"]
  a2("Signed-in user")
  a1 --> u1
  a2 --> u2
```

[auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209)

## Who Uses It

- Signed-in user
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUTH-01 | GET /api/v1/auth/csrf | Visitor calls GET /api/v1/auth/csrf. | GET /api/v1/auth/csrf | [Open](fn-uc--UC-AUTH-01) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | View own sign-in sessions | Signed-in user calls GET /api/v1/auth/sessions. | GET /api/v1/auth/sessions | [Open](fn-uc--UC-AUTH-02) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
