# Web Account Module (apps/web/modules/account)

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

This component provides the account-management UI for signed-in users in the web app. It covers editing preferences (theme, locale, timezone, display name, and accent) through `PreferencesDialog`, linking and unlinking a Google account through `GoogleLinkControls`, and account deletion and its status. It also covers the user menu.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431)

Within the repository, the code lives under `apps/web/src/modules/account`, one of the feature modules of the web frontend. The deletion client in `deletion-api.ts` exposes `acceptAccountDeletion`, which submits a password-confirmed deletion request, and `readAccountDeletionStatus`, which reads the current deletion status. The component calls four backend HTTP endpoints under `/api/v1`.
Sources: [apps/web/src/modules/account/deletion-api.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts)

The component's scope ends at the UI and its calls to the backend. Sign-in, sessions, and the core account lifecycle are handled outside this module.
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

## Responsibilities

- Provides the preferences dialog, where signed-in users edit theme, locale, timezone, display name, and accent. `PreferencesDialog` manages draft state, saving, reloading, and conflict handling.
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431)

- Provides the password change dialog. The `ChangePasswordDialog` component collects the current, new, and confirm passwords, and the `useChangePassword` hook submits the change and derives the validation flags.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75) [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

- Shows the Google account link state and lets the user link or unlink a Google account after password re-authentication. `GoogleLink` redirects to the authorization URL that the server returns.
  Sources: [apps/web/src/modules/account/google-link.tsx:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L27) [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

- Hosts the account deletion section. `AccountDeletionSection` shows the export link and a confirmation dialog. `useAccountDeletionController` loads the deletion preview, submits the deletion after the password and typed confirmation are entered, and blocks submission until the preview is ready.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135)

- Shows deletion progress on the status page. `AccountDeletionStatus` polls the restricted deletion receipt and maps unknown server values to fixed translation keys.
  Sources: [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45) [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

- Renders the header avatar menu through `UserMenu`, which links to settings, account, password, and sign-out actions. The `initialsOf` helper computes the avatar initials.
  Sources: [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136)

- Provides appearance controls. `AppearanceControl` is a pre-sign-in dialog for theme and language preview, and `SkinPicker` applies and persists the per-device skin outside the preferences draft. `AccentPicker` previews accent swatches and reports the choice to its parent.
  Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79) [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63) [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Key Files and Symbols

The deletion client lives in `apps/web/src/modules/account/deletion-api.ts`. It exposes two functions. `acceptAccountDeletion` submits a password-confirmed deletion request, and `readAccountDeletionStatus` reads the current deletion status. If the submit response is ambiguous or the request fails, the module falls back to the status receipt.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the per-device skin picker. It defines the skin option cards and the terminal preview. The styles use theme tokens and a fixed terminal swatch variable defined in `globals.css`. This file defines no symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import from this index rather than from the individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

This component calls four backend HTTP endpoints under `/api/v1`.

The `AccountDeletionIntro` component sends a `GET` request to `/api/v1/exports/json`. This is an outbound call from the account-deletion screen.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

The `acceptAccountDeletion` function sends a `POST` request to `/api/v1/auth/account/deletion`. It is the client-side call that submits an account deletion.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

The `useChangePassword` hook sends a `POST` request to `/api/v1/auth/password`. It is used by the `ChangePasswordDialog` screen.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

The `usePreferencesSave` hook sends a `PUT` request to `/api/v1/settings/preferences`. It is used by the `PreferencesDialog` screen.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` does not own any persistent data. It receives a `GoogleLinkVm` and renders from the fields destructured at the top of the function: `status`, `link`, `unlink`, `password`, `setPassword`, `providerError`, and `error`. The file does not show how the view model is created, so the source of the server data is outside this excerpt.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The link state comes from `status`, a query-style result. The controls render only when `status.isSuccess` and `status.data.configured` are both true. Inside that branch, `status.data.linked` selects which action is shown: `unlinkGoogle` when linked, and `linkGoogle` when not. The component reads this value and never writes it.

The password is held as view-model state. `password` is bound to the `PasswordInput` with `value={password}`, and each keystroke calls `setPassword(event.target.value)`. Both the link and unlink buttons are disabled while `password` is empty, so the password must be entered before either mutation can run.

State changes happen through the `link` and `unlink` mutations. Each button calls `.mutate()` with no arguments in this file, and its label and disabled state follow `isPending`: `linking` or `unlinking` while the request is running, and the normal label otherwise. `providerError` renders a `linkFailed` alert, and `error` renders a message after the password field. A `password_incorrect` error code from `ApiError` selects the `password.incorrect` message. Any other error falls back to `apiFailureKey(error)` or `change.failed`.

## Error Handling

The account UI rejects bad input with field-level constraints in its dialogs and hooks. The deletion confirmation in `useAccountDeletionController` only accepts the custom-validated value `DELETE` on the `confirmation` field.
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

`AccountDeletionDialog` limits the `password` field to a maximum length of 128 characters.
Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

`PreferencesForm` caps the `display_name` field at 80 characters.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

`useChangePassword` requires the `next` password to be at least 12 characters long. The check appears in two places in the hook.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71)
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` checks the `confirm` field against the new password and rejects a mismatch with the message key `password.mismatch`.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`createReloadActions.discardAndReload` and `createReloadActions.retryLoad` each guard on `!latest`. When the guard matches, both functions execute a plain `return`. The guard exits silently and does not raise an error, so a stale reload is simply skipped.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644)
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` checks `response.ok` and throws when the response is not OK. Callers therefore receive a thrown failure for a failed status request.
Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`AccountDeletionStatusDetails` shows failures to the user. When the query is in an error state, it renders a `role="alert"` message. A 404 response shows the `noReceipt` text, and any other failure shows `status.unavailable`. The retry button stays visible until the status is `succeeded`.
Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
