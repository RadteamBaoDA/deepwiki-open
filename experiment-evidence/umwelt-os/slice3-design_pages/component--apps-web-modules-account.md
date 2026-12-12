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

The account module (`apps/web/modules/account`, implemented under `apps/web/src/modules/account`) provides the account UI for the web app. It covers user preferences, password change, Google account linking, account deletion and its status page, the user menu, and pre-sign-in appearance controls. It is a client-side UI module that calls the server through `/api/v1` endpoints and does not own the server-side logic behind them.

The module's public entry point is `index.ts`, which re-exports seven account UI components. Other modules are expected to import only from this index.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Responsibilities

- Edit owner preferences (theme, locale, timezone, display name, accent) in a dialog with draft, save, reload, and conflict handling.
- Change the signed-in user's password and refresh the stored CSRF token after success.
- Show Google sign-in status and link or unlink a Google account after password re-authentication.
- Preview and accept account deletion, with a typed `DELETE` confirmation and password.
- Poll and display the progress of an account deletion through a status page.
- Render the header user menu and the pre-sign-in appearance control.
- Apply the per-device skin (Default or Terminal) immediately, outside the preferences draft.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L75), [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155), [apps/web/src/modules/account/google-link.tsx:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L17), [apps/web/src/modules/account/account-deletion.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L28-L38), [apps/web/src/modules/account/deletion-status.tsx:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L35), [apps/web/src/modules/account/user-menu.tsx:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L49), [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63)

## Key Files and Symbols

| File | Key symbols | Role |
|---|---|---|
| `preferences-dialog.tsx` | `PreferencesDialog`, `PreferencesForm`, `usePreferencesSave`, `createReloadActions`, `isValidTimezone`, `timezoneOptions` | Preferences editing, save, reload, and timezone checks |
| `change-password-dialog.tsx` | `useChangePassword`, `ChangePasswordDialog` | Password form state, submit, and failure key mapping |
| `account-deletion.tsx` | `AccountDeletionSection`, `useAccountDeletionController`, `AccountDeletionDialog` | Deletion preview, confirmation, and submit gating |
| `deletion-api.ts` | `readAccountDeletionStatus`, `acceptAccountDeletion` | Deletion API calls with receipt fallback |
| `deletion-status.tsx` | `AccountDeletionStatus`, `useAccountDeletionStatusController` | Status page polling and translated states |
| `google-link.tsx` | `GoogleLink`, `useGoogleLinkController` | Google link and unlink flow |
| `user-menu.tsx` | `UserMenu`, `initialsOf` | Header avatar menu and initials helper |
| `appearance-control.tsx` | `AppearanceControl` | Pre-sign-in theme and language preview |
| `skin-picker.tsx` | `SkinPicker`, `applySkin`, `readSkin` | Per-device skin selection |
| `accent-picker.tsx` | `AccentPicker` | Accent swatch radio group |

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L75), [apps/web/src/modules/account/preferences-dialog.tsx:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L48-L55), [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143), [apps/web/src/modules/account/user-menu.tsx:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L28-L33), [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63), [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Interfaces and Dependencies

The module calls the following HTTP endpoints:

| Method and path | Used by | Purpose |
|---|---|---|
| `PUT /api/v1/settings/preferences` | `PreferencesDialog` | Save preferences with `expected_revision` |
| `POST /api/v1/auth/password` | `ChangePasswordDialog` | Change password with CSRF header |
| `GET /api/v1/auth/account/deletion-status` | `readAccountDeletionStatus` | Read deletion receipt |
| `GET /api/v1/auth/account/deletion-preview` | `useAccountDeletionController` | Load deletion blockers |
| `POST /api/v1/auth/account/deletion` | `acceptAccountDeletion` | Submit password-confirmed deletion |
| `GET /api/v1/exports/json` | `AccountDeletionIntro` | Export link before deletion |
| `GET /api/v1/auth/google/status` | `useGoogleLinkController` | Read Google link state |
| `POST /api/v1/auth/reauthenticate` | `useGoogleLinkController` | Re-authenticate before link or unlink |
| `POST /api/v1/auth/google/start` | `useGoogleLinkController` | Get Google authorization URL |
| `POST /api/v1/auth/google/unlink` | `useGoogleLinkController` | Unlink Google account |

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408), [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39), [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74), [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

The module also depends on `useWorkspaceSession` for the CSRF token, `useQueryClient` for cached session and preference data, and `useDisplayPreferences` for the live theme and locale preview.

Sources: [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143), [apps/web/src/modules/account/preferences-dialog.tsx:312-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L312-L390)

```mermaid
graph TD
  UI["Account UI components"] --> PREF["PUT /api/v1/settings/preferences"]
  UI --> PWD["POST /api/v1/auth/password"]
  UI --> DEL["Deletion preview, status and submit endpoints"]
  UI --> GOOG["Google status, reauthenticate, start and unlink endpoints"]
  DEL --> EXP["GET /api/v1/exports/json"]
```

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408), [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39), [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

## Data and State

Most state is local to each component or hook. Nothing is stored in persistent storage except where noted.

- **Change password:** `current`, `next`, and `confirm` are local React state. `clear` resets them after success or dialog close. On success, the cached session entry gets the new `csrfToken`.
- **Preferences:** `draft` holds unsaved edits. `baselineRef` and `baselineValues` hold the committed values used to compute `dirty`. Reload uses `editSessionRef`, `reloadRequestRef`, and `reloadControllerRef` so that stale responses are ignored. Save updates the cached `['owner-preferences']` query.
- **Accent:** the accent draft is kept beside the preferences draft. On save, it is sent to the server and mirrored to localStorage for first paint.
- **Deletion:** `password` and `confirmation` are local state. The password is cleared on settle and on close. The receipt is kept out of persistent storage.
- **Deletion status:** the `['account-deletion-status']` query polls every 3,000 ms and stops when the status is `succeeded` or the response is 404.
- **Skin:** `applySkin` and `readSkin` manage the per-device skin, which persists immediately and is separate from the preferences draft.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/preferences-dialog.tsx:312-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L312-L390), [apps/web/src/modules/account/preferences-dialog.tsx:583-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L583-L672), [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63)

## Error Handling

- **New password length:** the new password must be at least 12 characters. The field is flagged as too short, and the submit button stays disabled until `ready` holds.
- **Confirm mismatch:** the confirm field shows `password.mismatch` when it differs from the new password.
- **Password max length:** the deletion password input is limited to 128 characters.
- **Deletion confirmation:** the confirmation must equal `DELETE`, and the submit button stays disabled until the blocker preview succeeds.
- **Deletion gating:** submit runs only when the preview allows deletion, the preview is not fetching or in error, a password is entered, and confirmation matches. Closing the dialog is blocked while a deletion is pending.
- **Deletion failures:** a 429 maps to `tooMany`, `password_incorrect` maps to `passwordIncorrect`, and anything else maps to `failed`. `acceptAccountDeletion` falls back to the status receipt on network errors, invalid JSON, 5xx, or 401, and otherwise throws an `ApiError`.
- **Status errors:** a non-OK status response throws. A 404 shows `noReceipt`. Unknown `phase`, `error_code`, or `status` values map to fixed translation keys rather than being displayed directly.
- **Display name:** limited to 80 characters.
- **Timezone:** `isValidTimezone` rejects invalid zones. Save is disabled while the timezone is invalid.
- **Save conflict:** a 409 response shows the `conflict` message.
- **Reload guards:** a reload result is applied only if the dialog is still mounted and open, and the request, edit session, and auth generation are current. If the reload fails or returns nothing, the draft is kept and a reload error is set.
- **Google link:** unlink and link require a password, and the re-authentication step must succeed before the Google call.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155), [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102), [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74), [apps/web/src/modules/account/deletion-status.tsx:66-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L66-L85), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258), [apps/web/src/modules/account/preferences-dialog.tsx:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L48-L55), [apps/web/src/modules/account/preferences-dialog.tsx:236-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L309), [apps/web/src/modules/account/preferences-dialog.tsx:631-652](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L631-L652), [apps/web/src/modules/account/preferences-dialog.tsx:654-669](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L654-L669), [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)