# Web Account Management Module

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

This component provides the account-management UI for signed-in users, along with the pre-sign-in appearance control. It covers preferences, password change, Google account linking, account deletion and its status page, and the guards and validation related to these features. In the repository, it lives in the `apps/web/src/modules/account/` directory as a web feature module, which exposes its public entry point through `index.ts`.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105)

## Responsibilities

- Provides the preferences dialog (`PreferencesDialog`) for theme, locale, timezone, display name, and accent. It manages draft state, saving, reloading, and conflict handling.
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105)

- Provides the password change dialog (`ChangePasswordDialog`) and its hook (`useChangePassword`), which collect the current and new passwords and check the new password's length and confirmation.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75)

- Renders the account deletion section (`AccountDeletionSection`), which shows blocker previews, requires the password and typed confirmation, and submits deletion through `acceptAccountDeletion`.
  Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)

- Renders the deletion status page (`AccountDeletionStatus`), which polls `readAccountDeletionStatus` and shows translated progress and failure states.
  Sources: [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

- Shows the Google link state and lets the user link or unlink a Google account after password re-authentication (`GoogleLink`).
  Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Renders the header user menu (`UserMenu`) with initials from `initialsOf` and links or actions for settings, account, password, and sign-out.
  Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

- Provides the pre-sign-in appearance control (`AppearanceControl`), the per-device skin picker (`SkinPicker`), and the accent swatch picker (`AccentPicker`).
  Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests through `acceptAccountDeletion` and reads deletion progress through `readAccountDeletionStatus`. If the submit response is ambiguous or the request fails, it falls back to the status receipt.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`. This file defines no named symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import from this index rather than from the individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

| Consumer | Kind | Method and path | Caller |
|---|---|---|---|
| `AccountDeletionIntro` | HTTP consume | GET `/api/v1/exports/json` | Account deletion section (`account-deletion.tsx`) |
| `acceptAccountDeletion` | HTTP consume | POST `/api/v1/auth/account/deletion` | Deletion API module (`deletion-api.ts`) |
| `useChangePassword` | HTTP consume | POST `/api/v1/auth/password` | `ChangePasswordDialog` screen |
| `usePreferencesSave` | HTTP consume | PUT `/api/v1/settings/preferences` | `PreferencesDialog` screen |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` holds no persistent state of its own. It reads everything from the `GoogleLinkVm` passed in as `vm`, and it renders from that view model. The view model supplies the link status, the pending and error state of the link and unlink operations, and the password value that the user types.

Server-side link status comes from `status`, a query result. The component only renders the Google controls when `status.isSuccess` and `status.data.configured` are both true. It then reads `status.data.linked` to choose between the unlink and link buttons. Changes to the link state happen through the `link` and `unlink` mutations, which are triggered by `link.mutate()` and `unlink.mutate()`. While a mutation runs, its `isPending` flag swaps the button label and disables the control.

The password is client-side input state. `password` is bound to the `PasswordInput` value, and each change calls `setPassword` with the new value. Both the link and unlink buttons stay disabled until `password` is non-empty. Failures are stored as `error` and shown in an alert. A `password_incorrect` code from `ApiError` selects the `password.incorrect` message, and other failures use `apiFailureKey(error)` with `change.failed` as the fallback.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The account UI rejects bad input in the forms before any request is sent. The deletion confirmation in `useAccountDeletionController` only accepts the exact value `DELETE`, and the `AccountDeletionDialog` password field is capped at 128 characters.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

The password change flow in `useChangePassword` requires the `next` value to be at least 12 characters. `ChangePasswordDialog` also checks that `confirm` matches `next`, and reports a mismatch with the message key `password.mismatch`.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

In the preferences form, `PreferencesForm` limits `display_name` to 80 characters.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

| Rule | Location | Constraint | Outcome |
|---|---|---|---|
| `confirmation` in `useAccountDeletionController` | `account-deletion.tsx:158` | Must equal `DELETE` | Input rejected |
| `password` in `AccountDeletionDialog` | `account-deletion.tsx:102` | Max length 128 | Input rejected |
| `confirm` in `ChangePasswordDialog` | `change-password-dialog.tsx:127` | Must match, message `password.mismatch` | Input rejected |
| `display_name` in `PreferencesForm` | `preferences-dialog.tsx:258` | Max length 80 | Input rejected |

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [apps/web/src/modules/account/change-password-dialog.tsx:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L73) [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127) [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

Two guards in `createReloadActions` stop a reload when the `latest` value is missing.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` throws when `response.ok` is false, so a failed status request surfaces as an exception to its caller.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

In `AccountDeletionStatusDetails`, a failed status query shows an alert. A 404 response (`ApiError` with status 404) shows the `noReceipt` text. Any other failure shows `status.unavailable`. The retry button is hidden once the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
