# Account authentication and session management

## What It Is For

This feature helps keep account access protected by requiring clients to obtain a protection token before they make protected requests. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) Any visitor can request this token before signing in, so the protection is in place from the first interaction with the system. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

```mermaid
flowchart LR
  u1["Issue CSRF protection token"]
  a1("Visitor")
  u2["GET /api/v1/auth/sessions"]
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
| UC-AUTH-01 | Issue CSRF protection token | Visitor calls GET /api/v1/auth/csrf. | GET /api/v1/auth/csrf | [Open](fn-uc--UC-AUTH-01) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | GET /api/v1/auth/sessions | Signed-in user calls GET /api/v1/auth/sessions. | GET /api/v1/auth/sessions | [Open](fn-uc--UC-AUTH-02) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
