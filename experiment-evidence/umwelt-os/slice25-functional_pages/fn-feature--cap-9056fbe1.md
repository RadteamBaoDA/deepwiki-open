# Owner bootstrap and authentication

## What It Is For

The owner bootstrap and authentication feature creates the first owner account and controls how people sign in to protect it. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) During first-run setup, the initial owner account is created with a password and an optional display name, and no session is issued at that point. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

```mermaid
flowchart LR
  u1["Check owner account setup status"]
  a1("External client")
  u2["Set up first owner account"]
  a2("Visitor")
  e1[("Owner")]
  u3["Change Account Owner password"]
  a3("User with account write access")
  e2[("AuthSession")]
  a1 --> u1
  a2 --> u2
  u2 -->|"C"| e1
  a3 --> u3
  u3 -->|"R/U"| e2
  u3 -->|"U"| e1
```

[auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Who Uses It

- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OWN-02 | Check owner account setup status | External client calls GET /api/v1/auth/setup-status. | GET /api/v1/auth/setup-status | [Open](fn-uc--UC-OWN-02) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | Set up first owner account | Create the initial owner account with a password and optional display name during first-run setup… | POST /api/v1/auth/setup | [Open](fn-uc--UC-OWN-01) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| UC-OWN-03 | Change Account Owner password | User with account write access change password (Account Owner) | User with account write access chooses "Change password" on Change password dialog | [Open](fn-uc--UC-OWN-03) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

## Field Limits

| Field | Limit | Rule |
|---|---|---|
| Change password new password | at least 12 characters | [BR-OWN-03](fn-rules--cap-9056fbe1) [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) |
| next | at least 12 characters | [BR-OWN-04](fn-rules--cap-9056fbe1) [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) |
| Setup display name | at most 200 characters | [BR-OWN-02](fn-rules--cap-9056fbe1) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) |
| Setup password | at most 128 characters | [BR-OWN-05](fn-rules--cap-9056fbe1) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| Setup password | at least 12 characters | [BR-OWN-06](fn-rules--cap-9056fbe1) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |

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

The business rules of this feature are listed in [Business Rules: Owner bootstrap and authentication](fn-rules--cap-9056fbe1): 12 validation [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36).

## Traceability

| Use case | Code |
|---|---|
| UC-OWN-02 | `setup_status` [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | `create_owner` [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| UC-OWN-03 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
