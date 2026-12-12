# Web account module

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

The web account module provides the account UI in the web app for signed-in users and visitors. It lives in `apps/web/src/modules/account/`, one of the module folders under `apps/web/src/modules/`. Its preferences dialog edits theme, locale, timezone, display name, and accent. It saves through `PreferencesForm` with a revision check, and a 409 response shows a conflict message.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105); [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245); [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431)

The module also covers account deletion and Google account linking. Its deletion client API, `apps/web/src/modules/account/deletion-api.ts`, submits password-confirmed deletion requests and reads deletion status through `readAccountDeletionStatus` and `acceptAccountDeletion`. The Google link controls are rendered through `GoogleLinkControls`.
Sources: [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)

## Responsibilities

- Provides the preferences dialog, which edits theme, locale, timezone, display name, and accent, and saves through `PreferencesForm` with a revision check (a 409 response shows a conflict message).
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105); [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245); [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431)

- Lets a signed-in user change a password through `ChangePasswordDialog` and `useChangePassword`, which validate the new password and confirmation before submitting.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75); [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

- Shows the Google link state and lets the user link or unlink a Google account after password re-authentication, through `GoogleLink`.
Sources: [apps/web/src/modules/account/google-link.tsx:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L27); [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

- Provides the account deletion section, where `useAccountDeletionController` loads a blocker preview and submits only after the password is entered and `DELETE` is typed.
Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

- Renders the deletion status page, which polls the deletion receipt and maps server values to fixed translation keys.
Sources: [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45); [apps/web/src/modules/account/deletion-status.tsx:50-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L50-L63)

- Renders the header user menu for the signed-in owner, with links or actions for settings, account, password, and sign-out, and computes avatar initials with `initialsOf`.
Sources: [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136)

- Provides appearance controls: `AppearanceControl` for visitors before sign-in, `SkinPicker` for the per-device skin, and `AccentPicker` for accent swatches.
Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79); [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63); [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Key Files and Symbols

The deletion client API in `apps/web/src/modules/account/deletion-api.ts` is the most important file in this part of the account module. It submits password-confirmed account deletion requests and reads deletion status. When the submit response is ambiguous or the request fails, it falls back to the status receipt. The main exported symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

The stylesheet `apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`. It defines no named symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

The barrel file `apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules should import from this index rather than from individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

| Symbol | Method | Path | Caller |
|---|---|---|---|
| `AccountDeletionIntro` | GET | `/api/v1/exports/json` | Account deletion screen |
| `acceptAccountDeletion` | POST | `/api/v1/auth/account/deletion` | Deletion API wrapper |
| `useChangePassword` | POST | `/api/v1/auth/password` | `ChangePasswordDialog` |
| `usePreferencesSave` | PUT | `/api/v1/settings/preferences` | `PreferencesDialog` |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` takes a single view-model prop, `vm: GoogleLinkVm`, and reads everything it needs from it: `status`, `link`, `unlink`, `password`, `setPassword`, `providerError`, `error`, and `t`. The component keeps no state of its own in this excerpt. The Google link status comes from `status`, which is rendered only when `status.isSuccess` and `status.data.configured` are both true. `status.data.linked` then chooses between the linked and unlinked text and between the unlink and link buttons.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The password confirmation is held in the view model as `password`, with `setPassword` called from the input's `onChange`. Both the link and unlink buttons are disabled while `password` is empty, so the user must enter a value before either action can run. Each action is triggered through a mutation: `unlink.mutate()` or `link.mutate()`. The `isPending` flag on each mutation switches the button labels and disables the button while the request is in flight.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Failures are stored as view-model values rather than local component state. `providerError` controls a `role="alert"` message for failed linking, and `error` drives a second alert. The message for `error` is chosen at render time: an `ApiError` with code `password_incorrect` maps to the `password.incorrect` key, and other errors go through `apiFailureKey(error)` with `change.failed` as the fallback. Once the view model's `error` or `providerError` is cleared, the alert disappears on the next render.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The account deletion confirmation uses a custom validation in `useAccountDeletionController`. The `confirmation` field must match the value `DELETE` before the erasure request can proceed.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

`AccountDeletionDialog` caps the `password` field at 128 characters.

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

`PreferencesForm` caps `display_name` at 80 characters.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

`useChangePassword` requires the `next` password to be at least 12 characters. The same minimum length check appears at two lines in the hook.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` applies a custom check to `confirm` and reports the message key `password.mismatch` when the confirmation does not match.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`readAccountDeletionStatus` throws when the HTTP response is not OK (`response.ok` is false). The throw stops the status request and passes the failure to the caller.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`AccountDeletionStatusDetails` displays the failure state from the status query. When the query fails, it shows the `noReceipt` message for an `ApiError` with status 404, and the `status.unavailable` message for any other failure. The retry button is hidden once the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

In `createReloadActions`, the `discardAndReload` and `retryLoad` guards check `!latest`. When `latest` is falsy, each guard performs an early `return`. The guards exit without reporting an error, so the reload is simply skipped.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)
