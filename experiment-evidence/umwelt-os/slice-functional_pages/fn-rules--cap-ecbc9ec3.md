# Business Rules: Account

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ACC-01 | Processing stops when no latest version of the record is available. [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ACC-01 | `guard:createReloadActions.discardAndReload:!latest`, `guard:createReloadActions.retryLoad:!latest` [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667) |
