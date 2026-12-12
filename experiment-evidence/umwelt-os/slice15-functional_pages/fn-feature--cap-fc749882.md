# Account and Session Management

## What It Is For

- Users sign in with their login credentials, which creates a new login session for them. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) - Users sign out of their current session when they are finished. [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187)

```mermaid
flowchart LR
  u1["Revoke one other login session"]
  a1("User with account write access")
  e1[("AuthSession")]
  u2["Check Google sign-in link status"]
  a2("Signed-in user")
  e2[("Owner")]
  u3["Check current signed-in session"]
  u4["POST /api/v1/auth/google/start Login Se…"]
  u5["Unlink Google sign-in link"]
  e3[("AuthSession , Owner")]
  e4[("identity")]
  u6["Sign in user with login credentials"]
  a3("Visitor")
  e5[("Owner")]
  u7["Sign out the current user session"]
  u8["Reauthenticate account with password"]
  u9["Revoke other login sessions"]
  u10["Change account password"]
  e6[("AuthSession")]
  a1 --> u1
  u1 -->|"D"| e1
  a2 --> u2
  u2 -->|"U"| e1
  u2 -.->|"R"| e2
  a2 --> u3
  u3 -->|"U"| e1
  u3 -.->|"R"| e2
  a2 --> u4
  u4 -->|"U"| e1
  u4 -.->|"R"| e2
  a1 --> u5
  u5 -.->|"R"| e3
  u5 -->|"D"| e4
  a3 --> u6
  u6 -->|"C"| e1
  u6 -.->|"R"| e5
  a1 --> u7
  u7 -->|"D"| e1
  u7 -.->|"R"| e2
  a1 --> u8
  u8 -.->|"R"| e2
  a1 --> u9
  u9 -->|"D"| e1
  a1 --> u10
  u10 -.->|"R"| e2
  u10 -->|"U"| e6
```

[auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

## Who Uses It

- Signed-in user
- User

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUT-09 | Revoke one other login session | The system deletes Login Session. | DELETE /api/v1/auth/sessions/{session id} | [Open](fn-uc--UC-AUT-09) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | Check Google sign-in link status | The system updates Login Session. | GET /api/v1/auth/google/status | [Open](fn-uc--UC-AUT-03) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | Check current signed-in session | The system updates Login Session. | GET /api/v1/auth/session | [Open](fn-uc--UC-AUT-01) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | POST /api/v1/auth/google/start Login Session | The system updates Login Session. | POST /api/v1/auth/google/start | [Open](fn-uc--UC-AUT-02) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | Unlink Google sign-in link | The system deletes identity. | POST /api/v1/auth/google/unlink | [Open](fn-uc--UC-AUT-04) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-05 | Sign in user with login credentials | The system creates Login Session. | POST /api/v1/auth/login | [Open](fn-uc--UC-AUT-05) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-06 | Sign out the current user session | The system deletes Login Session. | POST /api/v1/auth/logout | [Open](fn-uc--UC-AUT-06) [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-07 | Reauthenticate account with password | The system checks that the request does not break this rule: _PASSWORD_INCORRECT. | POST /api/v1/auth/reauthenticate | [Open](fn-uc--UC-AUT-07) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-08 | Revoke other login sessions | The system deletes Login Session. | POST /api/v1/auth/sessions/revoke-others | [Open](fn-uc--UC-AUT-08) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-10 | Change account password | The system creates/deletes Login Session. | User with account write access chooses "Change password" on Change password dialog | [Open](fn-uc--UC-AUT-10) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

## Screens

| Screen | Route |
|---|---|
| Change password dialog [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |

### Change password dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Change password dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Other signed-in sessions will be signed out. This session stays signed in.</div><div style="font-size:12px;opacity:.7">Use at least 12 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">New password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm new password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Change password</span></div></div></div>

[account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) [account/change-password-dialog.tsx:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L100-L106)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | — | — |
| New password | password | — | — |
| Confirm new password | password | — | — |
| Change password | button (primary) | `!ready \|\| change.isPending` | [UC-AUT-10](fn-uc--UC-AUT-10) |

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
  e2["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e1 }o--|| e2 : "owner"
  %% {
```

[auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82) [auth/models.py:19-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L19-L62)

## Rules

The business rules of this feature are listed in [Business Rules: Account and Session Management](fn-rules--cap-fc749882): 35 validation, 1 calculation [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8).

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-09 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | `google_status` [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | `google_unlink` [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-05 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-06 | `logout` [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-07 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-08 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-10 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
