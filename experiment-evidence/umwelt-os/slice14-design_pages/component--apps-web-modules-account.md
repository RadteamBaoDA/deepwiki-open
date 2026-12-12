# Web Account Settings Feature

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

This component delivers the signed-in user's account UI. It covers preferences, password change, Google account linking, account deletion and deletion status, the user menu, and appearance settings. Its main preferences surface is the preferences dialog, which handles theme, locale, timezone, display name, and accent.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

In the repository, the component lives under `apps/web/src/modules/account`, one of the per-feature UI modules in the web app. Its client-side deletion API, `apps/web/src/modules/account/deletion-api.ts`, is the account deletion client that submits password-confirmed deletion requests and reads deletion status. Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105), [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)

## Responsibilities

- Provides the preferences dialog for theme, locale, timezone, display name, and accent. It manages draft state, saving, reloading, and conflict handling.
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747) [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105)

- Lets a signed-in user change their password through `ChangePasswordDialog` and the `useChangePassword` hook, which tracks the current, new, and confirm fields and derives validation flags.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155) [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75)

- Shows Google link status and lets the user link or unlink a Google account after password re-authentication. The link flow redirects to the authorization URL returned by the server.
  Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Runs the account deletion section. It previews blockers, requires the password and the typed `DELETE` confirmation, and submits through `acceptAccountDeletion`.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

- Renders the deletion status page, which polls the deletion receipt and maps server values to fixed translation keys.
  Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115) [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

- Provides the header user menu with settings, account, password, and sign-out actions.
  Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

- Provides appearance controls: `AppearanceControl` for theme and language preview before sign-in, `SkinPicker` for the per-device skin, and `AccentPicker` for accent swatches.
  Sources: [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79) [apps/web/src/modules/account/skin-picker.tsx:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L1-L63) [apps/web/src/modules/account/accent-picker.tsx:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L1-L52)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests and reads deletion status. The main exports are `readAccountDeletionStatus` and `acceptAccountDeletion`. If the submit response is ambiguous or the request fails, the module falls back to the status receipt to determine the outcome.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

The `acceptAccountDeletion` path is the part of this file that depends on the status receipt. The file's type or constant definitions at lines 17-21 support the request and status shapes used by the functions below them.

Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`, so the picker's appearance follows the shared theme. This file defines no named symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules should import from this index rather than from individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies


`AccountDeletionIntro` sends `GET /api/v1/exports/json` from the account deletion screen.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

`acceptAccountDeletion` sends `POST /api/v1/auth/account/deletion` to accept an account deletion request.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

`useChangePassword` sends `POST /api/v1/auth/password` from the `ChangePasswordDialog` screen.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

`usePreferencesSave` sends `PUT /api/v1/settings/preferences` from the `PreferencesDialog` screen.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

| Consumer | Method | Path | Screen |
|---|---|---|---|
| `AccountDeletionIntro` | GET | /api/v1/exports/json | Account deletion |
| `acceptAccountDeletion` | POST | /api/v1/auth/account/deletion | Account deletion |
| `useChangePassword` | POST | /api/v1/auth/password | `ChangePasswordDialog` |
| `usePreferencesSave` | PUT | /api/v1/settings/preferences | `PreferencesDialog` |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52), [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40), [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39), [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` keeps no persistent data of its own. It reads everything it needs from the `GoogleLinkVm` view-model passed in as `vm`. The view-model supplies the `status` query result, the `link` and `unlink` mutations, the `password` value with its `setPassword` setter, and the `error` and `providerError` values.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The Google link state comes from `status.data`. The controls render only when `status.isSuccess` is true and `status.data.configured` is set. Within that block, `status.data.linked` selects which branch shows: the unlink button or the link button. The component does not store a linked flag locally. The password field is bound to `password` through `setPassword`, so the value lives in the view-model, not in the component.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Changes happen through the `link.mutate()` and `unlink.mutate()` calls. While a mutation is pending, `link.isPending` or `unlink.isPending` switches the button label and disables the button. Each button is also disabled while `password` is empty. A failure is shown from `error`: an `ApiError` with code `password_incorrect` maps to the `password.incorrect` message, and any other failure goes through `apiFailureKey(error)`, falling back to `change.failed`. A `providerError` shows the `linkFailed` message separately. The source excerpt does not show how the status query is refreshed after a successful mutation.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The web account settings feature rejects bad input and bad state in a few places. Some checks block an action with a visible validation rule. Others end a function early without surfacing an error.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

- `PreferencesForm` limits `display_name` to a maximum of 80 characters.
- `useChangePassword` requires the `next` password to be at least 12 characters. The rule is applied in two places.
- `ChangePasswordDialog` rejects a `confirm` value that does not match and reports `password.mismatch`.
- `AccountDeletionDialog` limits `password` to a maximum length of 128 characters.
- `useAccountDeletionController` requires the `confirmation` field to equal `DELETE` before deletion can proceed.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L73), [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127), [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102), [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

`readAccountDeletionStatus` throws when the HTTP response is not OK, so a failed status request stops the caller instead of passing an invalid result forward.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`createReloadActions.discardAndReload` and `createReloadActions.retryLoad` each have a guard on `!latest`. When the guard matches, the function returns immediately. No error is reported to the user.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644), [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`AccountDeletionStatusDetails` handles failed status queries in the UI. A 404 from the status query shows the `noReceipt` message. Any other failure shows the `status.unavailable` alert. The retry button is hidden once the deletion status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
