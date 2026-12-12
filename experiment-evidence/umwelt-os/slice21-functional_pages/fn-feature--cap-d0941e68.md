# Account and preferences management

## What It Is For

The Account and preferences management feature lets signed-in users look after their own account in one place. Users can manage their preferences, change their password, and link a Google account to their profile. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

```mermaid
flowchart LR
  u1["Save user preferences"]
  a1("User not determined")
  u2["View / search"]
  a1 --> u1
  a1 --> u2
```

[account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

## Who Uses It

- Signed-in user
- User

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-OTH-01 | Save user preferences | Allow a user to save their preferences from the User settings screen. | User (not determined) submits User settings | [Open](fn-uc--UC-OTH-01) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-OTH-02 | account deletion intro | account deletion intro | User (not determined) starts "account deletion intro" on the screen | below [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-OTH-02: account deletion intro

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-02 | not stated | User (not determined) | User (not determined) starts "account deletion intro" on the screen | inferred [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as GET /api/v1/exports/json
  a1->>s1: account deletion intro
  s1->>x1: GET /api/v1/exports/json
  s1-->>a1: result
```

[account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Main Flow

1. User (not determined) starts "account deletion intro" on the screen. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
2. The system calls GET /api/v1/exports/json. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Test Scenarios

- [Test Scenarios: Account and preferences management](fn-tests--cap-d0941e68) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) | — |

### User settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>User settings</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Changes are previewed until saved.</div><div style="font-size:12px;opacity:.7">Used in your dashboard greeting. Leave empty to hide it.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:50%"></span><span>Theme</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Time zone</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Display name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Display name must be at most 80</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Language</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Save user preferences</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Discard draft and reload</span></div></div></div>

[account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) [account/preferences-dialog.tsx:168-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L168-L196)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Theme | radio | — | — |
| Time zone | select | — | — |
| Display name | text | BR-GEN-08 | — |
| Language | select | — | — |
| Save user preferences | button (primary) | — | [UC-OTH-01](fn-uc--UC-OTH-01) |
| Cancel | button | Enabled when save is not in progress | — |
| Retry | button | Enabled when `not (reloadPending \|\| retrying)` | — |
| Discard draft and reload | button | — | — |

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-1 | Which business capability do the labels of cap-d0941e68 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-OTH-01 | `usePreferencesSave` [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-OTH-02 | — [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |
