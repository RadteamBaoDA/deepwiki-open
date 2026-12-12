# AuthSession

## What It Is For



```mermaid
flowchart LR
  u1["DELETE /api/v1/auth/sessions/ session_id"]
  a1("User with account write access")
  e1[("AuthSession")]
  u2["GET /api/v1/auth/google/status"]
  a2("Signed-in user")
  e2[("Owner")]
  u3["GET /api/v1/auth/session"]
  u4["POST /api/v1/auth/google/start"]
  u5["POST /api/v1/auth/google/unlink"]
  e3[("AuthSession , Owner")]
  e4[("identity")]
  u6["POST /api/v1/auth/login"]
  a3("Visitor")
  e5[("Owner")]
  u7["POST /api/v1/auth/logout"]
  u8["POST /api/v1/auth/reauthenticate"]
  u9["POST /api/v1/auth/sessions/revoke-others"]
  u10["use change password AuthSession"]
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

[core/auth/routes.py:1256-1257]() [core/auth/routes.py:617-618]()

## Who Uses It

- User with account write access
- Signed-in user
- Visitor [core/auth/routes.py:1256-1257]() [core/auth/routes.py:617-618]()

## Use Cases

| Id | Use case | Trigger | Page |
|---|---|---|---|
| UC-AUT-09 | DELETE /api/v1/auth/sessions/{session_id} | DELETE /api/v1/auth/sessions/{session_id} | [Open](fn-uc--UC-AUT-09) [core/auth/routes.py:1256-1257]() |
| UC-AUT-03 | GET /api/v1/auth/google/status | GET /api/v1/auth/google/status | [Open](fn-uc--UC-AUT-03) [core/auth/routes.py:617-618]() |
| UC-AUT-01 | GET /api/v1/auth/session | GET /api/v1/auth/session | [Open](fn-uc--UC-AUT-01) [core/auth/routes.py:1153-1154]() |
| UC-AUT-02 | POST /api/v1/auth/google/start | POST /api/v1/auth/google/start | [Open](fn-uc--UC-AUT-02) [core/auth/routes.py:698-699]() |
| UC-AUT-04 | POST /api/v1/auth/google/unlink | POST /api/v1/auth/google/unlink | [Open](fn-uc--UC-AUT-04) [core/auth/routes.py:1133-1134]() |
| UC-AUT-05 | POST /api/v1/auth/login | POST /api/v1/auth/login | [Open](fn-uc--UC-AUT-05) [core/auth/routes.py:294-295]() |
| UC-AUT-06 | POST /api/v1/auth/logout | POST /api/v1/auth/logout | [Open](fn-uc--UC-AUT-06) [core/auth/routes.py:1186-1187]() |
| UC-AUT-07 | POST /api/v1/auth/reauthenticate | POST /api/v1/auth/reauthenticate | [Open](fn-uc--UC-AUT-07) [core/auth/routes.py:630-631]() |
| UC-AUT-08 | POST /api/v1/auth/sessions/revoke-others | POST /api/v1/auth/sessions/revoke-others | [Open](fn-uc--UC-AUT-08) [core/auth/routes.py:1237-1238]() |
| UC-AUT-10 | use change password AuthSession | User with account write access chooses "Change password" on Change password dialog | [Open](fn-uc--UC-AUT-10) [apps/web/src/modules/account/change-password-dialog.tsx:39-39]() |

## Screens

| Screen | Route |
|---|---|
| Change password dialog [apps/web/src/modules/account/change-password-dialog.tsx:78-155]() | — |

### Change password dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Change password dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Other signed-in sessions will be signed out. This session stays signed in.</div><div style="font-size:12px;opacity:.7">Use at least 12 characters.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">New password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Confirm new password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Change password</span></div></div></div>

[apps/web/src/modules/account/change-password-dialog.tsx:78-155]() [apps/web/src/modules/account/change-password-dialog.tsx:100-106]()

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

[core/auth/models.py:65-82]() [core/auth/models.py:19-62]()

## Rules

The business rules of this feature are listed in [Business Rules: AuthSession](fn-rules--cap-fc749882): 36 validation, 1 calculation [core/auth/schemas.py:63-63]() [core/auth/google_schemas.py:8-8]().

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-fc749882 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-AUT-09 | `revoke_session` [core/auth/routes.py:1256-1257]() |
| UC-AUT-03 | `google_status` [core/auth/routes.py:617-618]() |
| UC-AUT-01 | `auth_session` [core/auth/routes.py:1153-1154]() |
| UC-AUT-02 | `google_start` [core/auth/routes.py:698-699]() |
| UC-AUT-04 | `google_unlink` [core/auth/routes.py:1133-1134]() |
| UC-AUT-05 | `login` [core/auth/routes.py:294-295]() |
| UC-AUT-06 | `logout` [core/auth/routes.py:1186-1187]() |
| UC-AUT-07 | `reauthenticate` [core/auth/routes.py:630-631]() |
| UC-AUT-08 | `revoke_other_sessions` [core/auth/routes.py:1237-1238]() |
| UC-AUT-10 | `useChangePassword` [apps/web/src/modules/account/change-password-dialog.tsx:39-39]() |
