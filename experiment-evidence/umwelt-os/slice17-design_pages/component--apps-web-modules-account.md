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

This component is the account UI of the web app. It gives signed-in users screens to manage their preferences, change their password, link a Google account, delete their account, and check the deletion status page. The page also covers appearance and skin selection and the header user menu.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

In the repository, the feature lives in the `account` folder under `apps/web/src/modules/`. The `goals` and `tasks` folders sit beside it in this run. The deletion client in `deletion-api.ts` is one part of the feature. It submits password-confirmed deletion requests and reads deletion status from the backend.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

## Responsibilities

- Provides the account preferences dialog, where users edit theme, locale, timezone, display name, and accent. It handles draft state, saving, reloading, and conflict reporting (`PreferencesDialog`, `usePreferencesSave`).
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

- Lets a signed-in user change their password through a modal that tracks the current, new, and confirm fields and derives validation flags (`ChangePasswordDialog`, `useChangePassword`).
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155)

- Shows the Google sign-in link state and lets the user link or unlink a Google account after password re-authentication. The link flow redirects to the authorization URL returned by the server (`GoogleLink`, `useGoogleLinkController`).
  Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Provides the account deletion section, which previews blockers, requires the password and a typed `DELETE` confirmation, and submits the deletion (`AccountDeletionSection`, `useAccountDeletionController`, `acceptAccountDeletion`).
  Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

- Renders the deletion status page, which polls the restricted deletion receipt and shows translated progress and failure states (`AccountDeletionStatus`, `useAccountDeletionStatusController`).
  Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115)

- Provides appearance controls: a pre-sign-in theme and language preview (`AppearanceControl`), a per-device skin selector (`SkinPicker`), and an accent swatch picker (`AccentPicker`).
  Sources: [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79) [apps/web/src/modules/account/skin-picker.tsx:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L1-L63) [apps/web/src/modules/account/accent-picker.tsx:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L1-L52)

- Renders the header user menu for the signed-in owner, with avatar initials from `initialsOf` and actions for settings, account, password, and sign-out (`UserMenu`).
  Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests and reads deletion status. When the submit response is ambiguous or the request fails, it falls back to the status receipt. The main symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.
Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

The status-receipt fallback is implemented in the lines that define `readAccountDeletionStatus` and `acceptAccountDeletion`, which handle the submit path and the status read.
Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import from this index rather than from individual files.
Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`. This file exports no named symbols.
Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

## Interfaces and Dependencies


`AccountDeletionIntro` reads the JSON export through `GET /api/v1/exports/json` before the user accepts account deletion.
Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

`acceptAccountDeletion` sends `POST /api/v1/auth/account/deletion` to submit the confirmed deletion request.
Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

`useChangePassword` sends `POST /api/v1/auth/password` for the `ChangePasswordDialog` screen.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

`usePreferencesSave` sends `PUT /api/v1/settings/preferences` for the `PreferencesDialog` screen.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` keeps no persistent state of its own. It reads everything from a view model, `vm`, that the caller supplies. The view model provides the link status (`status`, with `data.configured` and `data.linked`), the `password` input value and its `setPassword` setter, the `link` and `unlink` mutations, and the `providerError` and `error` values. The controls render only when the status query has succeeded and Google sign-in is configured.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Data changes flow through the mutations and the password field. Typing into the password input calls `setPassword`, and the link and unlink buttons stay disabled until a password is entered and no mutation is pending. Calling `link.mutate()` or `unlink.mutate()` starts the change, and the pending flags switch the button labels to their in-progress text. When a mutation fails, `error` is shown as an alert. An `ApiError` with code `password_incorrect` maps to the `password.incorrect` message, and other failures use `apiFailureKey(error)` or fall back to `change.failed`. The linked state shown to the user comes from `status.data.linked`, so it changes only when the status data is refreshed.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

Validations and guards in this feature reject bad input or state. Each one is listed below with its source.

Account deletion requires the exact text `DELETE` in the confirmation field. The `confirmation` target in `useAccountDeletionController` uses a custom check. Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

The password field in `AccountDeletionDialog` accepts at most 128 characters (`max_length`). Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

The `next` value in `useChangePassword` must be at least 12 characters (`min_length`). Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` runs a custom check on `confirm` and reports the message `password.mismatch` when it differs from the new password. Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`PreferencesForm` limits `display_name` to 80 characters. Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

`readAccountDeletionStatus` throws when `response.ok` is false, so a failed status request does not return data. Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`AccountDeletionStatusDetails` shows an alert when the status query fails. An `ApiError` with status 404 shows the `noReceipt` text. Any other failure shows `status.unavailable`. The retry button is hidden once the status is `succeeded`. Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

`createReloadActions.discardAndReload` and `createReloadActions.retryLoad` in `preferences-dialog.tsx` return early when `latest` is false. The caller receives no failure signal. Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)
