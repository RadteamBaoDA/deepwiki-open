# Owner bootstrap and account authentication

## What It Is For

The owner account is the anchor for the whole bootstrap flow. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) During setup, the system creates the owner account from a display name and a password. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

```mermaid
flowchart LR
  u1["Check owner account setup status"]
  a1("External client")
  u2["Set up the owner account"]
  a2("Visitor")
  e1[("Owner")]
  a1 --> u1
  a2 --> u2
  u2 -->|"C"| e1
```

[auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Who Uses It

- Signed-in user
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OWN-02 | Check owner account setup status | External client calls GET /api/v1/auth/setup-status. | GET /api/v1/auth/setup-status | [Open](fn-uc--UC-OWN-02) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | Set up the owner account | The system creates Account Owner. | POST /api/v1/auth/setup | [Open](fn-uc--UC-OWN-01) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |

## Data

```mermaid
erDiagram
  e1["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
```

[auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## Rules

The business rules of this feature are listed in [Business Rules: Owner bootstrap and account authentication](fn-rules--cap-9056fbe1): 10 validation [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36).

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-02 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
