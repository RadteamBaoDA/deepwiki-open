# Authentication and account management

## What It Is For

The authentication and account management feature includes a protection token that guards against cross-site request forgery, which is a common attack in which a malicious site tries to act for a logged-in user. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) Visitors obtain this token with a standard retrieval request to the feature's dedicated address. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

```mermaid
flowchart LR
  u1["Request a CSRF protection token"]
  a1("Visitor")
  u2["GET /api/v1/auth/sessions"]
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
| UC-AUTH-01 | Request a CSRF protection token | Visitor calls GET /api/v1/auth/csrf. | GET /api/v1/auth/csrf | [Open](fn-uc--UC-AUTH-01) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | GET /api/v1/auth/sessions | Signed-in user calls GET /api/v1/auth/sessions. | GET /api/v1/auth/sessions | [Open](fn-uc--UC-AUTH-02) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
