# Web Account Module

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

The Web Account Module is the account-management UI in the web app, located in `apps/web/src/modules/account`. It gives signed-in users one place to manage their account. The module covers preferences, password change, Google account linking, account deletion with its status page, the header user menu, and per-device appearance controls. The preferences dialog, for example, is implemented as `PreferencesDialog` in `preferences-dialog.tsx`.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

Within the repository, the module is the web UI counterpart of the account features in the modular layered architecture. It consumes the server's account and auth APIs through client API layers. `deletion-api.ts` is one such layer: it submits password-confirmed deletion requests and reads deletion status. The deletion screen, `AccountDeletionIntro`, also calls `/api/v1/exports/json`. For the wider system design, see [Architecture](architecture) and [Key Flows](key_flows).
Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

## Responsibilities

- Provides the preferences dialog for theme, locale, timezone, display name, and accent, including draft state, saving, reloading, and conflict handling (`PreferencesDialog`).
  Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

- Lets a signed-in user change their password through a modal dialog and the `useChangePassword` hook, which validates the new password and derives the failure message key.
  Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155)

- Shows the Google link state and lets the user link or unlink a Google account after password re-authentication (`GoogleLink`).
  Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Runs the account deletion flow: previews blockers, then accepts deletion only after the password is entered and `DELETE` is typed (`AccountDeletionSection`, `useAccountDeletionController`).
  Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

- Renders the deletion status page, which polls the restricted receipt and maps server values to fixed translation keys (`AccountDeletionStatus`).
  Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115)

- Renders the header avatar menu (`UserMenu`) and the per-device appearance controls: skin, accent, and the pre-sign-in appearance dialog (`SkinPicker`, `AccentPicker`, `AppearanceControl`).
  Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136), [apps/web/src/modules/account/skin-picker.tsx:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L1-L63), [apps/web/src/modules/account/accent-picker.tsx:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L1-L52), [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests and reads deletion status. When the submit response is ambiguous or the request fails, it falls back to the status receipt. The key symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

`AccountDeletionIntro` in the account deletion screen sends a GET request to `/api/v1/exports/json`.
Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

`acceptAccountDeletion` sends a POST request to `/api/v1/auth/account/deletion` to accept an account deletion.
Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

`useChangePassword` sends a POST request to `/api/v1/auth/password` from the `ChangePasswordDialog` screen.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

`usePreferencesSave` sends a PUT request to `/api/v1/settings/preferences` from the `PreferencesDialog` screen.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` does not own any persistent data. It receives a `GoogleLinkVm` view model and reads everything it renders from that object: the translation function `t`, `providerError`, the `status` query, the `link` and `unlink` mutations, `error`, and the `password` value with its `setPassword` setter. The component only maps these values to markup.

The server-side Google link state is held in `status`. The component renders from `status.data.configured` and `status.data.linked` and only after `status.isSuccess` is true. The linked or unlinked label, and whether the button offers "link" or "unlink", both come from this query result.

The password value is transient input state. It is bound to a `PasswordInput` through `value={password}` and updated with `setPassword(event.target.value)`. Both link and unlink buttons stay disabled until `password` is non-empty, and each button is also disabled while its own mutation is pending. Calling `link.mutate()` or `unlink.mutate()` triggers the change, and `isPending` drives the in-progress labels. Errors from those mutations are surfaced through `error`, which the component translates into a message.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The account module rejects bad input and invalid state through form validations, a deletion-status fetch check, and two reload guards. The reload guards exit quietly and do not raise an error.

`createReloadActions.discardAndReload` returns early when its `!latest` condition is true. The action stops without throwing or showing an error.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644), [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` checks `response.ok` and throws when the response is not OK. This is the one guard in this area that raises a failure to its caller.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`AccountDeletionStatusDetails` turns a failed status query into a visible alert. A 404 shows the `noReceipt` message, and any other failure shows the `status.unavailable` message. The retry button is hidden once the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

`useAccountDeletionController` validates the `confirmation` field with a custom rule that requires the value `DELETE`. The deletion flow cannot proceed without this exact text.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

`AccountDeletionDialog` limits the `password` field to a maximum length of 128 characters.

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

`useChangePassword` requires the `next` password to be at least 12 characters long. The same minimum is enforced at two checks in the hook.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71), [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` checks that the `confirm` field matches the new password. A mismatch is reported with the `password.mismatch` message.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`PreferencesForm` limits the `display_name` field to a maximum of 80 characters.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)
