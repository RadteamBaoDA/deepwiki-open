# Identity, session and account security management

## What It Is For

This feature lets people sign in to their account with either a password or a Google account. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) They can also sign out of the session they are using, which ends that session. [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) To reduce risk, users can revoke one other session on their account or revoke all other sessions at once. [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) Before sensitive actions, a signed-in user confirms their current password, which records recent authentication for that session. [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) Users can change their account password from their account settings, and this change also creates or removes sign-in sessions. Users can link a Google account to their sign-in and unlink it later, and unlinking removes that Google sign-in from the owner account. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) The system also checks the status of a Google sign-in link so users can see whether it is connected. [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) Input rules set limits on account data: login identifiers can be up to 320 characters, login passwords must have at least one character, new passwords must be at least 12 characters, and reauthentication passwords must be between 1 and 128 characters. [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) Google sign-in start tokens must be between 40 and 256 characters. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8)

```mermaid
flowchart LR
  u1["Revoke another session of the signed-in…"]
  a1("User with account write access")
  e1[("AuthSession")]
  u2["Check Google sign-in link status"]
  a2("Signed-in user")
  e2[("Owner")]
  u3["Check the current sign-in session"]
  u4["POST /api/v1/auth/google/start Sign-in…"]
  u5["Unlink Google sign-in from owner account"]
  e3[("AuthSession , Owner")]
  e4[("identity")]
  u6["Sign in with email and password"]
  a3("Visitor")
  e5[("Owner")]
  u7["Sign out of the current session"]
  u8["Reauthenticate account owner with passw…"]
  u9["Revoke other sign-in sessions"]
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
| UC-AUT-09 | Revoke another session of the signed-in account | The system deletes Sign-in Session. | DELETE /api/v1/auth/sessions/{session id} | [Open](fn-uc--UC-AUT-09) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| UC-AUT-03 | Check Google sign-in link status | The system updates Sign-in Session. | GET /api/v1/auth/google/status | [Open](fn-uc--UC-AUT-03) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) |
| UC-AUT-01 | Check the current sign-in session | The system updates Sign-in Session. | GET /api/v1/auth/session | [Open](fn-uc--UC-AUT-01) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| UC-AUT-02 | POST /api/v1/auth/google/start Sign-in Session | The system updates Sign-in Session. | POST /api/v1/auth/google/start | [Open](fn-uc--UC-AUT-02) [auth/routes.py:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L698-L699) |
| UC-AUT-04 | Unlink Google sign-in from owner account | The system deletes identity. | POST /api/v1/auth/google/unlink | [Open](fn-uc--UC-AUT-04) [auth/routes.py:1133-1134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1133-L1134) |
| UC-AUT-05 | Sign in with email and password | The system creates Sign-in Session. | POST /api/v1/auth/login | [Open](fn-uc--UC-AUT-05) [auth/routes.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L294-L295) |
| UC-AUT-06 | Sign out of the current session | The system deletes Sign-in Session. | POST /api/v1/auth/logout | [Open](fn-uc--UC-AUT-06) [auth/routes.py:1186-1187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1186-L1187) |
| UC-AUT-07 | Reauthenticate account owner with password |  | POST /api/v1/auth/reauthenticate | [Open](fn-uc--UC-AUT-07) [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| UC-AUT-08 | Revoke other sign-in sessions | The system deletes Sign-in Session. | POST /api/v1/auth/sessions/revoke-others | [Open](fn-uc--UC-AUT-08) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| UC-AUT-10 | Change account password | The system creates/deletes Sign-in Session. | User with account write access chooses "Change password" on Change password dialog | [Open](fn-uc--UC-AUT-10) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

## Screens

| Screen | Route |
|---|---|
| Change password dialog [account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) | — |

### Change password dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Change password dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Other signed-in sessions will be signed out. This session stays signed in.</div><div style="font-size:12px;opacity:.7">Use at least 12 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><input disabled placeholder="••••••" style="width:100%;box-sizing:border-box"></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">New password</div><input disabled placeholder="••••••" style="width:100%;box-sizing:border-box"></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm new password</div><input disabled placeholder="••••••" style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Password.mismatch</div></div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Change password</button></div></div></div>

[account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155) [account/change-password-dialog.tsx:100-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L100-L106)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | — | — |
| New password | password | — | — |
| Confirm new password | password | BR-GEN-02 | — |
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

The business rules of this feature are listed in [Business Rules: Identity, session and account security management](fn-rules--cap-fc749882): 35 validation, 1 calculation [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8).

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
