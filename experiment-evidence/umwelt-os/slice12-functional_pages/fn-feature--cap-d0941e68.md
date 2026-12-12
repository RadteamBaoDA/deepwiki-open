# Account and preference management

## What It Is For

The account and preference management feature lets users manage their own account settings in one place. Users can edit their profile and preference settings, change their password, and link a Google account. Preference changes appear in a dialog that previews them until the user saves. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) Saving preferences is a defined use case in which the system stores the user's updated choices. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) Users can also review options for data retention, data export, account deletion, and their privacy choices. Account deletion can be started from this feature, and its progress can be tracked. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) The account deletion process includes a separate introductory use case. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

## Who Uses It

- User

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-OTH-01 | [Save user preferences](fn-uc--UC-OTH-01) | command | User (not determined) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-OTH-02 | account deletion intro | query | User (not determined) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |

### UC-OTH-02: account deletion intro

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-OTH-02 [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Goal: not stated [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Actors: User (not determined) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Trigger: User (not determined) starts "account deletion intro" on the screen [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
- Confidence: inferred [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Main Flow

1. User (not determined) starts "account deletion intro" on the screen. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)
2. The system calls GET /api/v1/exports/json. [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

#### Test Scenarios

- [Test Scenarios: Account and preference management](fn-tests--cap-d0941e68) [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)



## Screens

| Screen | Route |
|---|---|
| User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) | — |

## Traceability

| Use case | Code |
|---|---|
| UC-OTH-01 | `usePreferencesSave` [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
| UC-OTH-02 | — [account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) |
