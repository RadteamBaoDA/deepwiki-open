# Web Account UI Module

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

The Web Account UI Module is the account screen layer of the web app, located in `apps/web/src/modules/account`. It covers the preferences dialog, the password change dialog, Google account linking, the account deletion section and its status page, the header user menu, and the appearance and skin pickers. Signed-in users and visitors both reach these screens. The module's public entry point is `index.ts`, which re-exports seven account UI components so that other modules import only from this index.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8), [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

## Responsibilities

- Edit owner preferences (theme, locale, timezone, display name, accent) through a draft with save, reload, and conflict handling.
- Change the signed-in user's password and refresh the stored CSRF token after success.
- Show Google sign-in status and link or unlink a Google account after password re-authentication.
- Preview and accept account deletion, and show the deletion receipt on a polling status page.
- Render the header user menu and the pre-sign-in appearance control.
- Apply the per-device skin and accent choices.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/user-menu.tsx:49-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L49-L136), [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79)

## Key Files and Symbols

| File | Key symbols | Role |
|---|---|---|
| `preferences-dialog.tsx` | `PreferencesDialog`, `PreferencesForm`, `usePreferencesSave`, `createReloadActions`, `TimezoneField`, `isValidTimezone` | Preferences draft, save, reload, and timezone validation |
| `change-password-dialog.tsx` | `ChangePasswordDialog`, `useChangePassword`, `submit`, `handleOpenChange` | Password change form and hook |
| `account-deletion.tsx` | `AccountDeletionSection`, `useAccountDeletionController`, `AccountDeletionDialog`, `AccountDeletionIntro` | Deletion section, preview query, and mutation |
| `deletion-api.ts` | `readAccountDeletionStatus`, `acceptAccountDeletion` | Client calls for deletion submit and status |
| `deletion-status.tsx` | `AccountDeletionStatus`, `useAccountDeletionStatusController` | Deletion status page and polling |
| `google-link.tsx` | `GoogleLink`, `GoogleLinkControls`, `useGoogleLinkController` | Google link state and actions |
| `user-menu.tsx` | `UserMenu`, `initialsOf`, `openDialog` | Avatar menu and initials helper |
| `skin-picker.tsx` | `SkinPicker`, `applySkin`, `readSkin` | Per-device skin choice |
| `accent-picker.tsx` | `AccentPicker` | Accent swatch radio group |
| `appearance-control.tsx` | `AppearanceControl` | Pre-sign-in theme and language preview |

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L105), [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155), [apps/web/src/modules/account/account-deletion.tsx:28-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L28-L38), [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21), [apps/web/src/modules/account/deletion-status.tsx:35-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L35-L45), [apps/web/src/modules/account/google-link.tsx:17-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L17-L27), [apps/web/src/modules/account/user-menu.tsx:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L28-L33), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63), [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51), [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79)

## Interfaces and Dependencies

The module calls the following HTTP endpoints. Each call is made from a specific screen or hook.

| Method and path | Caller | Purpose |
|---|---|---|
| `GET /api/v1/exports/json` | `AccountDeletionIntro` (export link) | Download the account export |
| `GET /api/v1/auth/account/deletion-preview` | `useAccountDeletionController` | Blocker and scope preview |
| `POST /api/v1/auth/account/deletion` | `acceptAccountDeletion` | Submit password-confirmed deletion |
| `GET /api/v1/auth/account/deletion-status` | `readAccountDeletionStatus` | Read deletion receipt |
| `POST /api/v1/auth/password` | `useChangePassword` | Change password |
| `PUT /api/v1/settings/preferences` | `usePreferencesSave` | Save preferences |
| `GET /api/v1/auth/google/status` | `useGoogleLinkController` | Read Google link state |
| `POST /api/v1/auth/reauthenticate` | `useGoogleLinkController` | Re-authenticate before link or unlink |
| `POST /api/v1/auth/google/start` | `useGoogleLinkController` | Get Google authorization URL (`purpose: link`) |
| `POST /api/v1/auth/google/unlink` | `useGoogleLinkController` | Unlink Google account |

The Google link flow redirects the browser to the `authorization_url` returned by the server. The context does not show any events published or consumed by this module.

Sources: [apps/web/src/modules/account/account-deletion.tsx:43-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L43-L58), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:17-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L74), [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

The deletion submit flow is shown below.

```mermaid
sequenceDiagram
  participant U as User
  participant S as AccountDeletionSection
  participant A as deletion-api.ts
  participant API as Backend /api/v1/auth
  U->>S: Type password and "DELETE"
  S->>API: GET deletion-preview
  API-->>S: can_delete, blockers
  U->>S: Submit
  S->>A: acceptAccountDeletion(password, csrf)
  A->>API: POST account/deletion
  alt ok, or 5xx/401 with receipt
    A->>API: GET deletion-status
    API-->>A: DeletionStatus
    A-->>S: DeletionStatus
  else rejected
    A-->>S: ApiError
  end
```

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

## Data and State

Preferences use a draft model. `usePreferencesDraftState` holds the draft, the accent draft and baseline, and the baseline values. Refs track the mounted state, the open state, the auth generation, the edit session, and the reload request and controller. The dialog is dirty when the draft differs from the baseline or the accent differs from its baseline. Saving sends the draft to `PUT /api/v1/settings/preferences`, updates the `['owner-preferences']` query, and applies the accent. Closing without saving clears the live preview and reverts the accent. The accent is also mirrored to localStorage for first paint.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:312-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L312-L390), [apps/web/src/modules/account/preferences-dialog.tsx:434-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L434-L504), [apps/web/src/modules/account/preferences-dialog.tsx:675-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L675-L747)

Account deletion state is held in React Query, with the keys `['account-deletion-preview']` and `['account-deletion-status']`. The status query polls every 3,000 ms and stops when the status is `succeeded` or the response is a 404. The password and the receipt are kept out of persistent storage. The password is cleared on settle, and closing the dialog clears the password and confirmation.

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115), [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

After a successful password change, the module writes the new `csrfToken` into the cached session data and clears the form. The Google link state is cached under `['auth-google-status']` and invalidated after unlink. Skin choices apply and persist immediately, outside the preferences draft.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75), [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143), [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63)

## Error Handling

Validation and guards in the module:

- **Deletion confirmation:** the typed value must be exactly `DELETE`. The submit button stays disabled until the preview allows deletion, the password is present, and no request is pending.
- **Deletion password:** the input has a maximum length of 128.
- **Deletion failures:** a 429 response maps to a "too many" message and `password_incorrect` maps to a password message. Other failures use a generic message. A 5xx or 401 response triggers a receipt read before the original rejection is reported.
- **Deletion status:** a non-OK status response throws. A 404 maps to "no receipt". Unknown phase, status, and error codes map to fixed translation keys.
- **Password change:** the new password must be at least 12 characters. The confirmation must match. A 429 response maps to a "too many" message and `password_incorrect` maps to a password message.
- **Preferences:** the display name has a maximum of 80 characters. Save is blocked when the timezone is invalid (`isValidTimezone`) or when nothing changed. A 409 response shows a conflict message.
- **Preferences reload:** a reload result that is `null` or stale is ignored. The reload error flag is set instead of replacing the draft.
- **Google link and unlink:** both require a password. Errors show a password message or a generic failure message.

Sources: [apps/web/src/modules/account/account-deletion.tsx:61-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L61-L135), [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196), [apps/web/src/modules/account/deletion-api.ts:17-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L74), [apps/web/src/modules/account/deletion-status.tsx:50-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L50-L85), [apps/web/src/modules/account/change-password-dialog.tsx:27-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L155), [apps/web/src/modules/account/preferences-dialog.tsx:236-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L236-L309), [apps/web/src/modules/account/preferences-dialog.tsx:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L48-L55), [apps/web/src/modules/account/preferences-dialog.tsx:583-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L583-L672), [apps/web/src/modules/account/google-link.tsx:53-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L53-L97)