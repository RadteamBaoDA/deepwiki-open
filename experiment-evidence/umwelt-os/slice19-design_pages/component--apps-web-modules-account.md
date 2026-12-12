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

This component provides the account-related web UI for signed-in users. It covers editing preferences (theme, locale, timezone, accent, and display name), changing the password, linking and unlinking a Google account, requesting account deletion and viewing its status, the user menu, and appearance controls shown before sign-in. The `PreferencesDialog` handles draft state, saving, reloading, and conflict handling for preference edits.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:110-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L110-L155)

In the repository, the component sits in the `apps/web/src/modules/account/` folder. This run covers that folder within `apps/web/src/modules/`, alongside the goals and tasks folders.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:110-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L110-L155)

## Responsibilities

- Renders the preferences dialog, where users edit theme, locale, timezone, accent, and display name through `PreferencesDialog`. It handles draft state, saving, reloading, and conflict handling.
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:110-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L110-L155)

- Provides the password change dialog and its `useChangePassword` hook, which manage the current, new, and confirm fields and derive validation flags and a failure message key.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75) [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

- Shows the account deletion section, which previews blockers, requires the password and typed confirmation, and gates submission through `useAccountDeletionController`.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135)

- Submits the deletion request with `acceptAccountDeletion` and reads progress with `readAccountDeletionStatus`.
  Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

- Renders the deletion status page through `AccountDeletionStatus`, which polls a restricted deletion receipt and shows translated progress and failure states.
  Sources: [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45) [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

- Shows Google sign-in link state and lets the signed-in user link or unlink a Google account through `GoogleLink`, after password re-authentication.
  Sources: [apps/web/src/modules/account/google-link.tsx:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L27) [apps/web/src/modules/account/google-link.tsx:32-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L32-L50)

- Renders the header user menu through `UserMenu`, with links or actions for settings, account, password, and sign-out.
  Sources: [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136)

- Provides pre-sign-in appearance controls through `AppearanceControl`, and per-device skin and accent selection through `SkinPicker` and `AccentPicker`.
  Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79) [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63) [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` provides the client-side API functions for account deletion. It submits password-confirmed deletion requests and reads deletion status. When the submit response is ambiguous or fails, it falls back to the status receipt. The key symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74) [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21) [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` defines the styles for the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable from `globals.css`.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies


- `AccountDeletionIntro` sends `GET /api/v1/exports/json` to review what account deletion will remove before the user confirms it.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

- `acceptAccountDeletion` sends `POST /api/v1/auth/account/deletion` to confirm password-protected account deletion.
  Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

- `useChangePassword` sends `POST /api/v1/auth/password` from `ChangePasswordDialog`.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

- `usePreferencesSave` sends `PUT /api/v1/settings/preferences` from `PreferencesDialog`.
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` does not own any persistent data. It receives a `GoogleLinkVm` and reads the link state from `status`, a query result that exposes `isSuccess`, `data.configured`, and `data.linked`. The controls render only when the status query succeeds and reports Google sign-in as configured.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The component changes data through the view model's `link` and `unlink` mutations, which are triggered by the buttons. The password typed into the `google-password` field is held in the view model as `password` and written through `setPassword`. The buttons stay disabled while `password` is empty or while the matching mutation is pending (`link.isPending` or `unlink.isPending`). The button shown depends on `status.data.linked`: an unlink control when a Google identity is linked, and a link control otherwise.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Failures are kept in the view model and shown, not stored locally. The `error` value is displayed as a message. An `ApiError` with code `password_incorrect` maps to the `password.incorrect` message, and other failures use `apiFailureKey(error)` with a fallback of `change.failed`. The `providerError` value is shown separately as `linkFailed`. The source does not show how the view model refreshes `status` after a successful link or unlink, or where the server persists the Google link.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The account UI rejects bad input with field-level validation rules. The table lists each rule, the symbol that enforces it, and its constraint.

| Rule target | Symbol | Constraint |
|---|---|---|
| `confirmation` | `useAccountDeletionController` | Custom check that the value is `DELETE` |
| `display_name` | `PreferencesForm` | Maximum length of 80 |
| `password` | `AccountDeletionDialog` | Maximum length of 128 |
| `next` | `useChangePassword` | Minimum length of 12 (checked at two locations) |
| `confirm` | `ChangePasswordDialog` | Custom check; fails with the message `password.mismatch` |

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

The reload helpers in `createReloadActions` guard against stale state. `discardAndReload` and `retryLoad` each check whether the `latest` value is set.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` checks `response.ok`. When the response is not OK, the function throws, so the caller must handle the failure.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

When the deletion status query fails, `AccountDeletionStatusDetails` shows an alert in the page. A 404 response displays the `noReceipt` message, and any other failure displays `status.unavailable`. The retry button stays visible until the status is `succeeded`, and it is disabled while a fetch is in progress.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
