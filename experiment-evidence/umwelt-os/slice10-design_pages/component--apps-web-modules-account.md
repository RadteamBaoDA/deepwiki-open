# component--apps-web-modules-account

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

This component is the account-management UI for signed-in users in the web app. It covers preferences, password change, Google account linking, account deletion with its status page, the header user menu, and the appearance settings shown before sign-in. It is part of the account module under `apps/web/src/modules/account`, which is one of the modular parts of the web app. The shared system overview places account lifecycle and owner access control within the same domain as goal and task management.


For the wider system layout and the main user flows, see the architecture, flows, and overview pages.


## Responsibilities

- Lets signed-in users edit theme, locale, timezone, display name, and accent in the preferences dialog, with draft state, saving, reloading, and conflict handling.
- Lets signed-in users change their password through a modal dialog. Validation requires a new password of at least 12 characters that matches the confirmation.
- Shows the Google account link state and lets the user link or unlink a Google account after password re-authentication.
- Renders the account deletion section, which offers a data export link, a blocker preview, and submit gating on password entry and typed `DELETE` confirmation.
- Shows the account deletion status page, which polls the deletion receipt and maps unknown server values to fixed translation keys.
- Provides the header user menu, the pre-sign-in appearance dialog, and the per-device skin and accent pickers.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747), [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105), [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431), [apps/web/src/modules/account/preferences-dialog.tsx:605-669](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L605-L669), [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155), [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143), [apps/web/src/modules/account/account-deletion.tsx:43-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L43-L58), [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74), [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136), [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63), [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Key Files and Symbols

The deletion client in `apps/web/src/modules/account/deletion-api.ts` is the most important file for account deletion. It submits password-confirmed deletion requests and reads deletion status. If the submit response is ambiguous or fails, it falls back to the status receipt. The main exported functions are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

The stylesheet `apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`. This file defines no named symbols.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

The public entry point `apps/web/src/modules/account/index.ts` re-exports seven account UI components. Other modules import from this index only, so the module's internal file layout stays hidden from callers.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies


`AccountDeletionIntro` sends a GET request to `/api/v1/exports/json`, which lets the user export their data before deleting the account.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

`acceptAccountDeletion` sends a POST request to `/api/v1/auth/account/deletion` to confirm account deletion.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

`useChangePassword` sends a POST request to `/api/v1/auth/password` and is used by the `ChangePasswordDialog` screen.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

`usePreferencesSave` sends a PUT request to `/api/v1/settings/preferences` and is used by the `PreferencesDialog` screen.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

| Consumer | Method | Path | Used by |
|---|---|---|---|
| `AccountDeletionIntro` | GET | `/api/v1/exports/json` | Account deletion screen |
| `acceptAccountDeletion` | POST | `/api/v1/auth/account/deletion` | Account deletion flow |
| `useChangePassword` | POST | `/api/v1/auth/password` | `ChangePasswordDialog` |
| `usePreferencesSave` | PUT | `/api/v1/settings/preferences` | `PreferencesDialog` |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52) [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` does not own its data. It receives a `GoogleLinkVm` view-model and reads everything it renders from that object: `status`, `providerError`, `error`, `password`, and the `link` and `unlink` mutations. The server-side Google link status arrives through `status`, a query result. The component renders the linked or unlinked text, and shows the link or unlink button, only when `status.isSuccess` and `status.data.configured` are both true.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

The password confirmation is a controlled input. Its value comes from `password` in the view-model, and each change calls `setPassword` with the event's value. The `Link` and `Unlink` buttons stay disabled until `password` is non-empty, and each button is disabled while its own mutation is pending (`link.isPending` or `unlink.isPending`). The mutations are triggered by `link.mutate()` and `unlink.mutate()`. The component itself does not call them with a password argument, so the password is held only in the view-model's state for the form.

Failures are kept in the view-model as `error` and `providerError`, and they are displayed rather than stored. For `error`, the message key is chosen by an `ApiError` check on `password_incorrect`, with `apiFailureKey(error)` as the fallback and `change.failed` as the final default. Any change to the stored Google link happens through the mutations and the server, not in this component.

## Error Handling

The account module rejects bad input in its forms before submission. In `useAccountDeletionController`, the `confirmation` field must match the custom validation for the value `DELETE`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

`PreferencesForm` limits `display_name` to a maximum of 80 characters.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

`useChangePassword` requires the `next` password to be at least 12 characters long. The same minimum is checked on two lines of the hook.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71) [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)

`ChangePasswordDialog` rejects a `confirm` value that does not match the new password, using the message key `password.mismatch`.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

`AccountDeletionDialog` caps the `password` field at 128 characters.

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

`readAccountDeletionStatus` checks `response.ok`. When the response is not ok, it throws, so the caller sees the failure instead of stale or empty status data.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

The reload helpers `createReloadActions.discardAndReload` and `createReloadActions.retryLoad` each start with a `!latest` guard and then exit with a plain `return`. This guard returns without an error, so the reload simply stops and nothing is surfaced to the user.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644) [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

On the deletion status page, `AccountDeletionStatusDetails` shows an alert when the status query fails. It shows a "no receipt" message when the failure is an `ApiError` with status 404, and a generic unavailable message otherwise. A retry button stays visible until the status is `succeeded`.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
