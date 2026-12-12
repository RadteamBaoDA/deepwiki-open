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

This component is the account UI for signed-in users and visitors in the web app. It covers profile preferences (theme, locale, timezone, display name, and accent), password change, Google account linking, account deletion, and the status page for deletion. The preferences dialog is built from `PreferencesDialog` and `PreferencesForm`, which let signed-in users edit those settings.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245)

The module lives under `apps/web/src/modules/account`, one of the feature modules in `apps/web`. Its client-side API for account deletion is in `deletion-api.ts`. Backend account and authentication services, such as those in `core/auth`, sit outside this module and are reached only through HTTP calls. The module does not serve any endpoints itself.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245)

## Responsibilities

- Provides the preferences dialog, where signed-in users edit theme, locale, timezone, display name, and accent through `PreferencesDialog` and `PreferencesForm`.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105) [apps/web/src/modules/account/preferences-dialog.tsx:236-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L245)

- Saves preferences with an expected-revision check, and handles reload and conflict states in `usePreferencesSave` and the reload helpers.
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431) [apps/web/src/modules/account/preferences-dialog.tsx:605-613](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L605-L613)

- Lets a signed-in user change their password in `ChangePasswordDialog`, with field state, validation flags, and failure keys held in `useChangePassword`.
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75) [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

- Renders the account deletion section in `AccountDeletionSection` and its confirmation dialog in `AccountDeletionDialog`. Submission is gated by a blocker preview, the password, and typed confirmation, which the `useAccountDeletionController` hook manages.
Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196) [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135)

- Submits the deletion through `acceptAccountDeletion`, which falls back to reading the deletion status when a response is ambiguous or rejected.
Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

- Shows the deletion status page through `AccountDeletionStatus`, which polls the receipt and maps unknown server values to fixed translation keys.
Sources: [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45) [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

- Shows the Google link state and lets the user link or unlink a Google account after password re-authentication, through `GoogleLink` and `useGoogleLinkController`.
Sources: [apps/web/src/modules/account/google-link.tsx:17-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L143)

- Renders the header user menu in `UserMenu`, including avatar initials from `initialsOf` and links or actions for settings, account, password, and sign-out.
Sources: [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136) [apps/web/src/modules/account/user-menu.tsx:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L28-L33)

- Provides pre-sign-in appearance controls in `AppearanceControl`, plus the per-device `SkinPicker` and the `AccentPicker` swatch group.
Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79) [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63) [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Key Files and Symbols

`apps/web/src/modules/account/deletion-api.ts` is the client-side API for account deletion. It submits password-confirmed deletion requests and reads deletion status. When the submit response is ambiguous or the request fails, it falls back to the status receipt. The key symbols are `readAccountDeletionStatus` and `acceptAccountDeletion`.

Sources: [apps/web/src/modules/account/deletion-api.ts:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L1-L74); [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21); [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

`apps/web/src/modules/account/skin-picker.css` styles the skin option cards and the terminal preview in the per-device skin picker. It uses theme tokens and a fixed terminal swatch variable defined in `globals.css`.

Sources: [apps/web/src/modules/account/skin-picker.css:1-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.css#L1-L74)

`apps/web/src/modules/account/index.ts` is the public entry point for the account module. It re-exports seven account UI components, so other modules import only from this index.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Interfaces and Dependencies

The account module depends on four backend HTTP endpoints. The recorded contracts are all outbound calls that the module makes, and none of them is an endpoint the module serves.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

The account deletion screen calls `GET /api/v1/exports/json` from `account-deletion.tsx`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

The deletion API client sends `POST /api/v1/auth/account/deletion` from `deletion-api.ts` to request account erasure.

Sources: [apps/web/src/modules/account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

The `ChangePasswordDialog` screen sends `POST /api/v1/auth/password` from `change-password-dialog.tsx`.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

The `PreferencesDialog` screen sends `PUT /api/v1/settings/preferences` from `preferences-dialog.tsx`.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

## Data and State

`GoogleLinkControls` holds no state of its own. It takes a `GoogleLinkVm` view model and reads everything it renders from that object: the `status` query result, the `password` value, the `link` and `unlink` mutations, and the `error` and `providerError` values. The `t` translation function is also taken from the view model.

The server-side link state appears in the `status` query. The controls render only when `status.isSuccess` is true and `status.data.configured` is set. Inside that branch, `status.data.linked` selects the label and the action button. The password input is controlled: its value comes from `password`, and each keystroke calls `setPassword`. The Link and Unlink buttons stay disabled until `password` is non-empty, and each button is also disabled while its own mutation is pending (`link.isPending` or `unlink.isPending`). Calling `link.mutate()` or `unlink.mutate()` is the only way the component changes linked state. The snippet does not show how `status` is refreshed after a mutation succeeds, nor where `password` is cleared.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

Mutation failures are stored in `error` and `providerError`. The component does not write them anywhere else. `error` is displayed as a message chosen from the `ApiError` code: `password_incorrect` maps to `password.incorrect`, and any other error maps through `apiFailureKey` with a fallback to `change.failed`. `providerError` shows `linkFailed` as an alert. Both values exist only in the view model and are cleared or replaced by the view model's logic, which the snippet does not include.

Sources: [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)

## Error Handling

The account UI rejects bad input and stale state in a few places. Form fields are checked before submission, the deletion flow requires a typed confirmation, and reload actions stop when a newer request has superseded them.

Preferences dialog limits the display name to 80 characters through a max-length check. The `display_name` rule is the only length cap in that dialog.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

Password change in `change-password-dialog.tsx` enforces a minimum length of 12 characters for the `next` password. The same minimum is checked again in the ready state, so the form stays blocked until the new password is long enough. When `confirm` does not match the new password, the dialog reports the `password.mismatch` message.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71)
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L73-L73)
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

Account deletion in `account-deletion.tsx` has two input guards. The `password` field accepts at most 128 characters, and the `confirmation` field passes a custom check that requires the value `DELETE`.

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

The following table summarizes the guards and validations in this component.

| Target | Rule | Constraint | Outcome |
|---|---|---|---|
| `display_name` | Preferences dialog | max 80 | Input rejected |
| `next` | Change password dialog | min length 12 | Form blocked |
| `confirm` | Change password dialog | must match new password | `password.mismatch` shown |
| `password` | Account deletion | max length 128 | Input rejected |
| `confirmation` | Account deletion | must equal `DELETE` | Deletion blocked |
| `!latest` (reload actions) | `createReloadActions` | stale request | Error returned |

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L73)
Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)
Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)
Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644)

Reload actions in `createReloadActions` guard against stale results. `discardAndReload` and `retryLoad` both return an error when the request is no longer the latest one, so an outdated reload cannot overwrite newer state.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:641-644](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L641-L644)
Sources: [apps/web/src/modules/account/preferences-dialog.tsx:664-667](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L664-L667)

`readAccountDeletionStatus` in `deletion-api.ts` throws when the response is not OK. The caller then sees a failed query rather than a partial status.

Sources: [apps/web/src/modules/account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19)

`AccountDeletionStatusDetails` in `deletion-status.tsx` turns query failures into a visible alert. A 404 response shows the `noReceipt` message. Any other failure shows `status.unavailable`. The retry button is hidden once the status is `succeeded`, and it is disabled while a fetch is in progress.

Sources: [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85)
