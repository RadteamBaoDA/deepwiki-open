# Account authentication and session management

## What It Is For

Visitors can sign in with a login identifier and password, or with Google. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) Password sign-in creates a login session only after origin checks, request-forgery protection, attempt limits, and credential checks all pass. [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295)

```mermaid
flowchart LR
  u1["Revoke another session of the caller s account"]
  a1("User with account write access")
  e1[("AuthSession")]
  u2["Check Google sign-in status"]
  a2("Signed-in user")
  e2[("Owner")]
  u3["GET /api/v1/auth/session Login Session"]
  u4["Start Google sign-in flow"]
  u5["POST /api/v1/auth/login Login Session"]
  a3("Visitor")
  u6["Sign out of the current login session"]
  u7["Reauthenticate account owner with password"]
  u8["Revoke other login sessions"]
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
  a3 --> u5
  u5 -->|"C"| e1
  u5 -.->|"R"| e2
  a1 --> u6
  u6 -->|"D"| e1
  u6 -.->|"R"| e2
  a1 --> u7
  u7 -->|"U"| e1
  u7 -.->|"R"| e2
  a1 --> u8
  u8 -->|"D"| e1
```

[auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618)

## Who Uses It

- Signed-in user
- User
- Visitor

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-AUT-08 | Revoke another session of the caller's account | The system deletes Login Session. | `DELETE /api/v1/auth/sessions/{session_id}` | [Open](fn-uc--UC-AUT-08) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | Check Google sign-in status | Confirm that the user's session is valid before reporting their Google sign-in status. | GET /api/v1/auth/google/status | [Open](fn-uc--UC-AUT-03) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | GET /api/v1/auth/session Login Session | The system updates Login Session. | GET /api/v1/auth/session | [Open](fn-uc--UC-AUT-01) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | Start Google sign-in flow | Let the user begin a Google sign-in or invitation flow after the system checks configuration… | POST /api/v1/auth/google/start | [Open](fn-uc--UC-AUT-02) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | POST /api/v1/auth/login Login Session | Let the user sign in with email and password and start a Login Session only after origin, CSRF… | POST /api/v1/auth/login | [Open](fn-uc--UC-AUT-04) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-05 | Sign out of the current login session | The system deletes Login Session. | POST /api/v1/auth/logout | [Open](fn-uc--UC-AUT-05) [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-06 | Reauthenticate account owner with password | Confirm the signed-in owner's identity with their password so that sensitive actions can proceed. | POST /api/v1/auth/reauthenticate | [Open](fn-uc--UC-AUT-06) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-07 | Revoke other login sessions | The system deletes Login Session. | POST /api/v1/auth/sessions/revoke-others | [Open](fn-uc--UC-AUT-07) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |

## Screens

| Screen | Route |
|---|---|
| Change password dialog [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |

### Change password dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Change password dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Other signed-in sessions will be signed out. This session stays signed in.</div><div style="font-size:12px;opacity:.7">Use at least 12 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">New password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm new password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div><div style="font-size:11px;opacity:.7">The passwords do not match.</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Change password</span></div></div></div>

[account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) [account/change-password-dialog.tsx:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L100-L106)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | — | — |
| New password | password | — | — |
| Confirm new password | password | BR-GEN-02 | — |
| Change password | button (primary) | Disabled when not ready or change is in progress | [UC-OWN-03](fn-uc--UC-OWN-03) |

## Field Limits

| Field | Limit | Rule |
|---|---|---|
| Google start invitation token | at most 256 characters | [BR-AUT-02](fn-rules--cap-fc749882) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| Google start invitation token | at least 40 characters | [BR-AUT-03](fn-rules--cap-fc749882) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) |
| Login identifier | at most 320 characters | [BR-AUT-01](fn-rules--cap-fc749882) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) |
| Login password | at least 1 character | [BR-AUT-05](fn-rules--cap-fc749882) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| Reauthenticate password | at most 128 characters | [BR-AUT-04](fn-rules--cap-fc749882) [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |
| Reauthenticate password | at least 1 character | [BR-AUT-06](fn-rules--cap-fc749882) [auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) |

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

The business rules of this feature are listed in [Business Rules: Account authentication and session management](fn-rules--cap-fc749882): 27 validation, 1 calculation [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8).

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-08 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | `google_status` [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | `auth_session` [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | `google_start` [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | `login` [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-05 | `logout` [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-06 | `reauthenticate` [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-07 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
