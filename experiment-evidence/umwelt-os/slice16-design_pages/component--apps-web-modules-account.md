# Web Account Feature Module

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

The Web Account Feature Module provides the account-management UI for signed-in users. It covers preferences, password change, Google account linking, account deletion and its status page, the user menu, and appearance settings. The preferences dialog, for example, edits theme, locale, timezone, display name, and accent, and manages draft state, saving, reloading, and conflict handling (`PreferencesDialog`, `usePreferencesSave`).
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

The module sits in the web app under `apps/web/src/modules/account/`, one of the feature modules that the web app is organized into. It is the client side of the account capability. Account deletion is password-confirmed and requires the user to type `DELETE` in the `confirmation` field, which the `useAccountDeletionController` hook checks before a request is sent. Server-side account and authentication logic is handled by the backend core/auth and domain modules, not by this component.
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

## Responsibilities

- Provides the preferences dialog, which edits theme, locale, timezone, display name, and accent, and manages draft state, saving, reloading, and conflict handling (`PreferencesDialog`, `usePreferencesSave`).
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

- Provides the password change dialog and its hook, which collect the current and new passwords, validate them, and submit the change (`ChangePasswordDialog`, `useChangePassword`).
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155)

- Shows the Google sign-in link state and lets the user link or unlink a Google account after password re-authentication (`GoogleLink`, `useGoogleLinkController`).
  Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Provides the account deletion section, which previews deletion blockers, requires the password and a typed `DELETE` confirmation, and offers a data export link (`AccountDeletionSection`, `useAccountDeletionController`). The password and receipt are not kept in persistent storage.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

- Provides the deletion status page, which polls the restricted deletion receipt and shows translated progress and failure states. Unknown server values map to fixed translation keys (`AccountDeletionStatus`, `useAccountDeletionStatusController`).
  Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115)

- Provides the header user menu for the signed-in owner, with settings, account, password, and sign-out actions, and computes avatar initials (`UserMenu`, `initialsOf`).
  Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

- Provides appearance controls: a pre-sign-in theme and language preview (`AppearanceControl`), a per-device skin picker that applies changes immediately (`SkinPicker`), and an accent swatch picker (`AccentPicker`).
  Sources: [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79), [apps/web/src/modules/account/skin-picker.tsx:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L1-L63), [apps/web/src/modules/account/accent-picker.tsx:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L1-L52)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the main file for account deletion on the client. It submits password-confirmed deletion requests and reads deletion status. Its key symbols are `acceptAccountDeletion`, which submits the request, and `readAccountDeletionStatus`, which reads the status. When the submit response is ambiguous or fails, the module falls back to the status receipt.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable inherited from the global stylesheet. It defines no named symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index and not from the individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies


`AccountDeletionIntro` sends a GET request to `/api/v1/exports/json` from the account-deletion view.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

`acceptAccountDeletion` sends a POST request to `/api/v1/auth/account/deletion` to accept the deletion from account settings.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

`useChangePassword` sends a POST request to `/api/v1/auth/password`. It is used by the `ChangePasswordDialog` screen.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

`usePreferencesSave` sends a PUT request to `/api/v1/settings/preferences`. It is used by the `PreferencesDialog` screen.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` keeps no store of its own. It reads everything from the `GoogleLinkVm` passed in as `vm`. Server-side link state comes from `status`, a query result. The component renders its controls only when `status.isSuccess` and `status.data.configured` are both true, and it reads `status.data.linked` to choose between the "linked" and "unlinked" text and between the unlink and link buttons.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The confirmation password is local input state. `password` and `setPassword` come from the view model and drive the `PasswordInput` through `value={password}` and `onChange`, which calls `setPassword(event.target.value)`. Both the link and unlink buttons are disabled while `password` is empty, so this value gates every change the user can request.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Changes go through two mutations, `link.mutate()` and `unlink.mutate()`. Their `isPending` flags switch the button labels to the in-progress text and disable the buttons while a request is running. The component does not write the result itself. It displays the outcome through `error`, which is shown as an alert and translated with `password.incorrect` for `password_incorrect` API errors, with `apiFailureKey(error)` as a fallback, and with `change.failed` as the last fallback. It also displays `providerError` as the `linkFailed` alert.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

Account deletion requires the user to type `DELETE` in the `confirmation` field. The `useAccountDeletionController` hook applies a custom check to that field, so the request is rejected unless the value matches.
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

The `AccountDeletionDialog` limits the `password` field to a maximum of 128 characters, which rejects longer input before submission.
Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

The `PreferencesForm` limits `display_name` to a maximum of 80 characters.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

The `useChangePassword` hook enforces a minimum length of 12 characters on the `next` password field.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71)

The same minimum-length check on `next` is repeated at a second point in `useChangePassword`.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

The `ChangePasswordDialog` runs a custom check on the `confirm` field and rejects the form with the message key `password.mismatch` when it differs from the new password.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

The `readAccountDeletionStatus` function checks `response.ok` and throws when the response is not successful, so callers receive a failure instead of stale or empty status data.
Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

The `createReloadActions.discardAndReload` guard returns early when `!latest` is true. It does not surface a failure to the user.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644)

The `createReloadActions.retryLoad` guard also returns early when `!latest` is true.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`AccountDeletionStatusDetails` shows an alert when the status query fails. A 404 response displays the `noReceipt` message, and any other failure displays `status.unavailable`. The retry button is hidden once the status is `succeeded` and is disabled while a fetch is in progress.
Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
