# Web Account Feature

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [apps/web/src/modules/account/preferences-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx)
- [apps/web/src/modules/account/change-password-dialog.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx)
- [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)
- [apps/web/src/modules/account/account-deletion.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx)
- [apps/web/src/modules/account/google-link.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx)
- [apps/web/src/modules/account/user-menu.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx)
- [apps/web/src/modules/account/deletion-status.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx)
- [apps/web/src/modules/account/appearance-control.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx)
- [apps/web/src/modules/account/skin-picker.css](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css)
- [apps/web/src/modules/account/skin-picker.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx)
- [apps/web/src/modules/account/accent-picker.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx)
- [apps/web/src/modules/account/index.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts)
</details>

## Purpose and Scope

This component is the web account-management feature. It gives a signed-in user screens for editing preferences, changing the password, deleting the account and checking deletion status, linking a Google account, using the header avatar menu, and choosing appearance and skin options. It sits in the web app's `apps/web/src/modules/account/` module, one of the modular feature packages on the web side. Its controls call backend HTTP endpoints, which are handled outside this module.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105); [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75); [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196); [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115); [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143); [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136); [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79)

The account-deletion client that submits password-confirmed deletion requests and reads deletion status lives in `apps/web/src/modules/account/deletion-api.ts`. For the wider system, see [Architecture](architecture) and [Overview](overview).

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

## Responsibilities

- Provides the preferences dialog, which edits theme, locale, timezone, display name, and accent through a draft with save, reload, and conflict handling. Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105); [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245)
- Changes the signed-in user's password through a modal dialog and a hook that tracks the current, new, and confirm fields, and derives validation flags and a failure key. Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75)
- Runs password-confirmed account deletion, gated by a blocker preview and a typed `DELETE` confirmation, and keeps the password out of persistent storage. Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)
- Shows account deletion progress by polling the deletion receipt and mapping unknown server values to fixed translation keys. Sources: [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)
- Links or unlinks a Google account after password re-authentication, and redirects to the authorization URL the server returns. Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)
- Renders the header avatar menu, which shows initials and provides actions for settings, account, password, and sign-out. Sources: [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136)
- Offers a pre-sign-in appearance control for theme and language preview, and a per-device skin picker that applies and persists the chosen skin immediately, outside the preferences draft. Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79); [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests and reads deletion status. The key symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.
Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

When the submit response is ambiguous or the request fails, the same file falls back to the status receipt, so the UI can still show the outcome of a deletion attempt. The fallback logic is in `acceptAccountDeletion` and the status path that reads through `readAccountDeletionStatus`.
Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`. This file has no named key symbols.
Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index and not from the individual files.
Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

This component calls four backend HTTP endpoints.

| Symbol | Method | Path | Caller |
|---|---|---|---|
| `AccountDeletionIntro` | GET | /api/v1/exports/json | account deletion intro |
| `acceptAccountDeletion` | POST | /api/v1/auth/account/deletion | deletion API module |
| `useChangePassword` | POST | /api/v1/auth/password | `ChangePasswordDialog` |
| `usePreferencesSave` | PUT | /api/v1/settings/preferences | `PreferencesDialog` |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

The password change and preferences calls are made from their dialogs. `useChangePassword` is used by `ChangePasswordDialog`, and `usePreferencesSave` is used by `PreferencesDialog`. The deletion flow is split between the intro view, which calls `AccountDeletionIntro`, and the API module, where `acceptAccountDeletion` sends the POST that accepts the deletion.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` keeps no persistent data of its own. It takes a `GoogleLinkVm` and reads everything it displays from that object: `status`, `providerError`, `error`, and `password`. Its only write path is through the callbacks the view model provides (`setPassword`, `link.mutate()`, `unlink.mutate()`).

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The link state comes from `status`. The controls render only when `status.isSuccess` is true and `status.data.configured` is set. Inside that branch, `status.data.linked` chooses the status text (`linked` or `unlinked`) and decides which one action button appears: unlink when the account is linked, link otherwise.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The password is a transient input. Each change to the `google-password` field calls `setPassword` with the new value, and the value is read back from `password`. Both the link and unlink buttons are disabled while `password` is empty, so the entered password gates each action. The snippet does not show whether the password is cleared afterwards.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Changes happen only when a button is clicked. The buttons call `link.mutate()` or `unlink.mutate()`, and each mutation's `isPending` flag switches the label to the in-progress text (`linking` or `unlinking`) and disables the button while the request runs. Failures are shown from two sources: `providerError` renders the `linkFailed` alert, and `error` renders an alert whose text depends on the failure. An `ApiError` with code `password_incorrect` maps to `password.incorrect`. Any other error goes through `apiFailureKey(error)`, falling back to `change.failed`. The snippet does not show how `status` is refreshed after a successful mutation.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The preferences dialog rejects stale state before it reloads. In `createReloadActions.discardAndReload`, a `!latest` condition returns an error instead of continuing.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644)

The same `!latest` guard in `createReloadActions.retryLoad` also returns an error, so a retry does not apply a result that is no longer current.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` throws when `response.ok` is false, so a failed status request surfaces as an exception rather than as a silent empty result.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

In `useAccountDeletionController`, the `confirmation` field is checked with a custom rule that requires the value `DELETE`. Account deletion does not proceed without this exact text.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

The `password` field in `AccountDeletionDialog` has a maximum length of 128 characters.

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

In `PreferencesForm`, the `display_name` field has a maximum length of 80 characters.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

In `useChangePassword`, the `next` password must be at least 12 characters long. This rule is checked at two lines of the hook.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71], [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` checks that `confirm` matches the new password. A mismatch is reported with the message key `password.mismatch`.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`AccountDeletionStatusDetails` handles status query failures. When the query fails, it shows a `role="alert"` message. A 404 response shows `noReceipt`, and any other error shows `status.unavailable`. The retry button is disabled while a fetch is in progress and is hidden once the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
