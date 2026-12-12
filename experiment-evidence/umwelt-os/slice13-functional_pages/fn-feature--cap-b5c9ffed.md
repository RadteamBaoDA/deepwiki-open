# Account deletion and management

## What It Is For

The account deletion feature lets signed-in users permanently remove their own account from the account settings section. Before committing, a user can preview the effects of deleting the account, so they can see what will be affected. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) Accepting the deletion creates an account deletion request that the system records. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) Once a request is accepted, the system deletes the account's data as a scheduled task. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) If the account has one or more deletion blockers, the request is rejected until those blockers are cleared. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) Users can follow the progress of a deletion through a status report. If the erasure of account data is interrupted, a recurring background job resumes it, so the deletion can finish without manual action. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) A further safeguard refuses the request when the processing lock has changed since it was taken. [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103)

```mermaid
flowchart LR
  u1["Preview account deletion effects"]
  a1("Signed-in user")
  u2["Check account deletion progress"]
  a2("Visitor")
  u3["GET /api/v1/auth/google/callback Google…"]
  e1[("SESSION_COOKIE")]
  e2[("AuthSession , Owner")]
  e3[("GoogleIdentity")]
  u4["Process scheduled account deletions"]
  a3("Timer")
  e4[("AccountDeletionOperation")]
  e5[("Owner")]
  e6[("AuthSession , GoogleIdentity , Owner")]
  e7[("GoogleIdentity , Owner")]
  u5["Accept account deletion request"]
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
| UC-ACC-04 | Preview account deletion effects | Signed-in user calls GET /api/v1/auth/account/deletion-preview. | GET /api/v1/auth/account/deletion-preview | [Open](fn-uc--UC-ACC-04) [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-02 | Check account deletion progress |  | GET /api/v1/auth/account/deletion-status | [Open](fn-uc--UC-ACC-02) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-03 | GET /api/v1/auth/google/callback Google sign-in link |  | GET /api/v1/auth/google/callback | [Open](fn-uc--UC-ACC-03) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-ACC-05 | Process scheduled account deletions | The system deletes Account deletion request. | every thirty seconds | [Open](fn-uc--UC-ACC-05) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-01 | Accept account deletion request | The system creates Account deletion request. | User with account write access chooses "Delete my account" on Account deletion section | [Open](fn-uc--UC-ACC-01) [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

## Screens

| Screen | Route |
|---|---|
| Account deletion section  | — |

### Account deletion section

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Account deletion section</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Delete my account</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Current password</div><input disabled placeholder="••••••" style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Current password must be at most 128 characters long</div><div style="font-size:11px;opacity:.7">Reauthenticate password must be between 1 and 128 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Type DELETE to confirm</div><input disabled style="width:100%;box-sizing:border-box"><div style="font-size:11px;opacity:.7">Type DELETE to confirm must pass its custom check</div></div><div style="margin-top:12px"><button disabled style="margin-right:6px;padding:4px 10px;font-weight:700;border:2px solid currentColor;">Delete my account</button><button disabled style="margin-right:6px;padding:4px 10px;">Retry</button></div></div></div>

[account/account-deletion.tsx:98-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L98-L106) [account/account-deletion.tsx:109-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L109-L117)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Current password | password | BR-GEN-19, BR-AUT-06, BR-OWN-03, BR-AUT-07 +3 | — |
| Type DELETE to confirm | text | BR-GEN-03 | — |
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

The business rules of this feature are listed in [Business Rules: Account deletion and management](fn-rules--cap-b5c9ffed): 34 validation, 8 state, 1 calculation, 2 integrity [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026).

## Traceability

| Use case | Code |
|---|---|
| UC-ACC-04 | `preview_account_deletion` [auth/deletion_routes.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L58-L59) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| UC-ACC-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| UC-ACC-05 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| UC-ACC-01 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
