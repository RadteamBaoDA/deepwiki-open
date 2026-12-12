# Authentication and account security

## What It Is For

The authentication and account security feature lets visitors sign in with their Google account, which starts a login session and stores a session cookie in their browser. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) Signing in with Google can also link a Google account to an existing account, so a user can add Google as a sign-in method. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

```mermaid
flowchart LR
  u1["GET /api/v1/auth/google/callback Google Sign-In Link"]
  a1("Signed-in user")
  e1[("AuthSession")]
  e2[("GoogleIdentity")]
  e3[("Owner")]
  u2["Unlink Google sign-in from account"]
  a2("User with account write access")
  e4[("identity")]
  a1 --> u1
  u1 -.->|"R"| e1
  u1 -->|"U"| e2
  u1 -->|"R/U"| e3
  a2 --> u2
  u2 -.->|"R"| e1
  u2 -->|"D"| e2
  u2 -.->|"R"| e3
  u2 -->|"D"| e4
```

[auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134)

## Who Uses It

- Signed-in user
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-GOO-01 | GET /api/v1/auth/google/callback Google Sign-In Link | Let the user sign in, or link a Google account, through the Google OAuth callback and establish a… | GET /api/v1/auth/google/callback | [Open](fn-uc--UC-GOO-01) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-GOO-02 | Unlink Google sign-in from account | A signed-in account owner removes the Google sign-in link from their account while keeping at least… | POST /api/v1/auth/google/unlink | [Open](fn-uc--UC-GOO-02) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |

## Field Limits

| Field | Limit | Rule |
|---|---|---|
| state | at most 256 characters | [BR-GOO-02](fn-rules--cap-0a5fe730) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005) |
| Userinfo sub | at most 255 characters | [BR-GOO-03](fn-rules--cap-0a5fe730) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |

## Data

```mermaid
erDiagram
  e1["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e2["GoogleIdentity"] {
    int owner_id
    str issuer
    str subject
    str email
  }
  e3["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e3 : "owner"
  %% {
  e2 }o--|| e3 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [auth/models.py:85-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L85-L100)

## Rules

The business rules of this feature are listed in [Business Rules: Authentication and account security](fn-rules--cap-0a5fe730): 18 validation, 1 state [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-2 | Which business capability do the labels of cap-0a5fe730 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-GOO-01 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-GOO-02 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
