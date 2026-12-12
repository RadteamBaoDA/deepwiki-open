# Account deletion and recovery

## What It Is For

The Account deletion and recovery feature lets a signed-in user delete their own account from the account screen. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) Before accepting, the user can preview the deletion, and the preview is rejected if the account deletion check finds one or more blockers. [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

```mermaid
flowchart LR
  u1["Preview account deletion"]
  a1("Signed-in user")
  u2["Read account deletion progress"]
  a2("Visitor")
  u3["GET /api/v1/auth/google/callback Google…"]
  e1[("SESSION_COOKIE")]
  e2[("AuthSession , Owner")]
  e3[("GoogleIdentity")]
  u4["Process queued account deletion requests"]
  a3("Timer")
  e4[("AccountDeletionOperation")]
  e5[("Owner")]
  e6[("AuthSession , GoogleIdentity , Owner")]
  e7[("GoogleIdentity , Owner")]
  u5["Accept account deletion"]
  a4("User with account write access")
  e8[("AuthSession")]
  a1 --> u1
  a2 --> u2
  a1 --> u3
  u3 -->|"D"| e1
  u3 -.->|"R"| e2
  u3 -->|"U"| e3
  a3 --> u4
  u4 -->|"U/D"| e4
  u4 -.->|"R"| e5
  u4 -->|"U"| e6
  u4 -.->|"R"| e7
  a4 --> u5
  u5 -->|"C"| e4
  u5 -->|"D"| e8
  u5 -.->|"R"| e2
```

[auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Who Uses It

- Signed-in user
- Timer

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-ACC-04 | Preview account deletion | Signed-in user calls GET /api/v1/auth/account/deletion-preview. | GET /api/v1/auth/account/deletion-preview | [Open](fn-uc--UC-ACC-04) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-02 | Read account deletion progress |  | GET /api/v1/auth/account/deletion-status | [Open](fn-uc--UC-ACC-02) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-03 | GET /api/v1/auth/google/callback Google Sign-In Link |  | GET /api/v1/auth/google/callback | [Open](fn-uc--UC-ACC-03) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-ACC-05 | Process queued account deletion requests | The system deletes Account Deletion Request. | every thirty seconds | [Open](fn-uc--UC-ACC-05) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-01 | Accept account deletion | The system creates Account Deletion Request. | User with account write access chooses "Delete my account" on Account deletion section | [Open](fn-uc--UC-ACC-01) [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

## Screens

| Screen | Route |
|---|---|
| Account deletion section  | — |

### Account deletion section

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Account deletion section</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Delete my account</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">••••••</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Type DELETE to confirm</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete my account</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span></div></div></div>

[account/account-deletion.tsx:98-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L98-L106) [account/account-deletion.tsx:109-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L109-L117)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | — | — |
| Type DELETE to confirm | text | — | — |
| Delete my account | button (primary) | `ready` | [UC-ACC-01](fn-uc--UC-ACC-01) |
| Retry | button | — | — |

## Data

```mermaid
erDiagram
  e1["AccountDeletionOperation"] {
    UUID id
    str receipt_hash
    int account_id
    UUID workspace_id
    str status "state"
    str phase "state"
    dictstr cursor
    str error_code
  }
  e2["AuthSession"] {
    str token_hash
    int owner_id
    str csrf_hash
    datetime created_at
    datetime reauthenticated_at
    datetime expires_at
    datetime last_seen_at
  }
  e3["GoogleIdentity"] {
    int owner_id
    str issuer
    str subject
    str email
  }
  e4["Owner"] {
    int id
    str password_hash
    str email
    str account_state "state"
    UUID default_workspace_id
    datetime email_verified_at
    str email_verification_source
    datetime created_at
  }
  e2 }o--|| e4 : "owner"
  %% {
  e3 }o--|| e4 : "owner"
  %% {
```

[auth/deletion_models.py:14-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_models.py#L14-L46) [auth/models.py:65-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L65-L82)

## Rules

The business rules of this feature are listed in [Business Rules: Account deletion and recovery](fn-rules--cap-b5c9ffed): 34 validation, 8 state, 1 calculation, 2 integrity [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026).

## Traceability

| Use case | Code |
|---|---|
| UC-ACC-04 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-ACC-05 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-01 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
