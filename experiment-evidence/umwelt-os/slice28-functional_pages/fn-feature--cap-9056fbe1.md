# Owner bootstrap and authentication

## What It Is For

The check reports setup status, so the visitor's client can decide what to show next. [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) The first owner account is created by a user who submits a password, an optional display name, and a valid setup token, and the request must pass origin and security checks. [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

```mermaid
flowchart LR
  u1["Check owner setup status"]
  a1("External client")
  u2["Set up the first owner account"]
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
| UC-OWN-02 | Check owner setup status | The client calls GET /api/v1/auth/setup-status. | GET /api/v1/auth/setup-status | [Open](fn-uc--UC-OWN-02) [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| UC-OWN-01 | Set up the first owner account | The user creates the first owner account by submitting a validated password and optional display… | POST /api/v1/auth/setup | [Open](fn-uc--UC-OWN-01) [auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| UC-OWN-03 | Change Account Owner password | Let the user replace the Account Owner's password after the current password is verified and the… | User with account write access chooses "Change password" on Change password dialog | [Open](fn-uc--UC-OWN-03) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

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
