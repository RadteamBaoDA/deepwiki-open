# User authentication and session management

## What It Is For

The feature issues security tokens to callers and lets signed-in users review their own sessions. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) Visitors who are not yet signed in can request a security token. [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287)

```mermaid
flowchart LR
  u1["GET /api/v1/auth/csrf"]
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
| UC-AUTH-01 | GET /api/v1/auth/csrf | Visitor calls GET /api/v1/auth/csrf. | GET /api/v1/auth/csrf | [Open](fn-uc--UC-AUTH-01) [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | GET /api/v1/auth/sessions | Signed-in user calls GET /api/v1/auth/sessions. | GET /api/v1/auth/sessions | [Open](fn-uc--UC-AUTH-02) [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-e4115d2f describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUTH-01 | `csrf` [auth/routes.py:286-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L286-L287) |
| UC-AUTH-02 | `list_sessions` [auth/routes.py:1208-1209](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1208-L1209) |
