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

The Web Account Module is the client-side UI for account management in the web app (`apps/web`). It gives signed-in owners one place to edit their profile preferences, change their password, start account deletion, check the status of an erasure request, link or unlink a Google account, and adjust appearance settings. The page title gives the module path as `apps/web/modules/account`, while the source files live under `apps/web/src/modules/account`. The module sits in the client layer of the modular architecture, and it works with server-side auth and account endpoints rather than implementing them itself.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

## Responsibilities

- Provides the preferences dialog, where users edit theme, locale, timezone, display name, and accent, with draft state, saving, reloading, and conflict handling.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

- Lets a signed-in user change their password in a modal, with client-side checks that the new password is at least 12 characters and matches its confirmation.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155)

- Renders the account deletion section, which offers a data export link, previews blockers, and enables submission only after the password is entered and "DELETE" is typed.
Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

- Shows the account deletion status page, which polls the deletion receipt and maps unrecognized server values to fixed translation keys.
Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115)

- Shows the Google link state and links or unlinks a Google account after password re-authentication, redirecting to the authorization URL returned by the server.
Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

- Renders the header user menu for the owner, showing initials, settings and account actions, and sign-out.
Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

- Provides appearance controls: a pre-sign-in theme and language preview dialog, an accent swatch picker, and a per-device skin picker that applies changes immediately.
Sources: [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79) [apps/web/src/modules/account/accent-picker.tsx:1-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L1-L52) [apps/web/src/modules/account/skin-picker.tsx:1-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L1-L63)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the main client-side API file for account deletion. It provides functions that submit password-confirmed deletion requests and read deletion status. The key symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74)

If the submit response is ambiguous or the request fails, the file falls back to the status receipt. This fallback logic is in the file's main body.

Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the per-device skin picker. It defines the skin option cards and the terminal preview, and it uses theme tokens and a fixed terminal swatch variable from `globals.css`.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index and not from the individual files.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

It consumes four HTTP endpoints from the server.

- `GET /api/v1/exports/json` is called from the account deletion screen, in `account-deletion.tsx`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

- `POST /api/v1/auth/account/deletion` is called by the deletion API client, in `deletion-api.ts`. This is the request that starts account deletion.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

- `POST /api/v1/auth/password` is called by the `ChangePasswordDialog` screen, in `change-password-dialog.tsx`.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

- `PUT /api/v1/settings/preferences` is called by the `PreferencesDialog` screen, in `preferences-dialog.tsx`.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

The `GoogleLinkControls` component keeps no persistent state of its own. It receives a `GoogleLinkVm` view model and destructures the values it needs: `t`, `providerError`, `status`, `link`, `unlink`, `error`, `password`, and `setPassword`. All stored data lives in that view model.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The server-side link state comes from `status`, which is a successful query result with `data.configured` and `data.linked`. The component renders its controls only when `status.isSuccess` and `status.data.configured` are both true. `status.data.linked` selects which action appears: an unlink button when the account is linked, or a link button when it is not.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Changes to the link state go through the `link` and `unlink` mutations, which are triggered by `link.mutate()` and `unlink.mutate()`. While a mutation is pending, `isPending` switches the button label to a progress string and disables the button. The view model updates the displayed link state after a mutation completes.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The password confirmation is client-side input state. The `password` value comes from the view model and is changed through `setPassword` on each input change. Both the link and unlink buttons stay disabled until `password` is non-empty, so a mutation cannot be sent without a password value. The `providerError` and `error` values are displayed as alert messages and are not stored by the component.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The web account module rejects bad input and invalid state in three places: the preferences dialog reload actions, the account deletion flow, and the password change dialog. Each check is a client-side guard or validation. The module does not show a separate server-side error path in this context.

The preferences dialog guards its reload actions. `createReloadActions.discardAndReload` returns an error when the `!latest` condition holds, and `createReloadActions.retryLoad` does the same. A stale reload request is therefore stopped before it runs.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

The deletion API throws when `readAccountDeletionStatus` receives a response that is not OK. The status view then turns the failure into a message. A 404 from `AccountDeletionStatusDetails` shows the no-receipt text, and any other error shows the unavailable text in an alert. The retry button is hidden once the status is `succeeded` and is disabled while a fetch is running.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)

Input validations are listed below.

| Field | Constraint | Value | Source |
|---|---|---|---|
| Deletion confirmation | custom check, must equal `DELETE` | `DELETE` | [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) |
| Deletion password | max length | 128 | [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) |
| Display name | max length | 80 | [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) |
| New password | min length | 12 | [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) |
| New password (ready state) | min length | 12 | [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) |
| Confirm password | must match, message `password.mismatch` | match | [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127) |

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73) [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)
