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

The `apps/web/src/modules/account` module is the account UI of the web app. It provides the preferences dialog, the password change dialog, Google account linking, the account deletion section and its status page, the header user menu, and the pre-sign-in appearance control. Other modules import from its public entry point, which re-exports seven account UI components.

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

The module is a feature module under `apps/web/src/modules`. It calls the server APIs under `/api/v1/auth`, `/api/v1/settings`, and `/api/v1/exports`, and it does not implement authentication itself. For the wider design, see [Architecture](architecture), [Key Flows](key_flows), [Configuration](configuration), and [Overview](overview).

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

## Responsibilities

- Edit owner preferences (theme, locale, timezone, display name, accent) through a draft with save, reload, and conflict handling.
- Change the signed-in user's password, using the current password and a new password with confirmation.
- Show Google sign-in status and link or unlink a Google account after password re-authentication.
- Start account deletion with a password and typed confirmation, show the export link, and show blockers before deletion.
- Poll the account deletion status receipt and show translated progress, failure, and retry controls.
- Render the user menu avatar and the pre-sign-in appearance dialog, and apply the per-device skin and accent choices.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:1-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L1-L155)

Sources: [apps/web/src/modules/account/google-link.tsx:1-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L1-L143)

Sources: [apps/web/src/modules/account/account-deletion.tsx:1-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L1-L196)

Sources: [apps/web/src/modules/account/deletion-status.tsx:1-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L1-L115)

Sources: [apps/web/src/modules/account/user-menu.tsx:1-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L1-L136)

Sources: [apps/web/src/modules/account/appearance-control.tsx:1-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L1-L79)

## Key Files and Symbols

The table lists the files that carry most of the module's behavior.

| File | Key symbols | Role |
|---|---|---|
| `preferences-dialog.tsx` | `PreferencesDialog`, `usePreferencesSave`, `createReloadActions`, `timezoneOptions`, `isValidTimezone` | Preferences draft, save, reload, and close handling |
| `change-password-dialog.tsx` | `useChangePassword`, `ChangePasswordDialog`, `handleOpenChange` | Password form state and submit |
| `account-deletion.tsx` | `AccountDeletionSection`, `useAccountDeletionController`, `AccountDeletionDialog` | Deletion dialog, gating, and mutation |
| `deletion-api.ts` | `acceptAccountDeletion`, `readAccountDeletionStatus` | Deletion request and receipt read with fallback |
| `deletion-status.tsx` | `AccountDeletionStatus`, `useAccountDeletionStatusController` | Receipt polling and status display |
| `google-link.tsx` | `GoogleLink`, `useGoogleLinkController`, `GoogleLinkControls` | Google link and unlink flow |
| `user-menu.tsx` | `UserMenu`, `initialsOf`, `openDialog` | Avatar menu and initials helper |
| `appearance-control.tsx` | `AppearanceControl` | Pre-sign-in theme and language preview |
| `skin-picker.tsx` | `SkinPicker`, `applySkin`, `readSkin` | Per-device skin choice |
| `accent-picker.tsx` | `AccentPicker` | Accent swatch selection |

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:1-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L1-L747)

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)

Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

Sources: [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

Sources: [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

Sources: [apps/web/src/modules/account/user-menu.tsx:28-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/user-menu.tsx#L28-L33)

The component layout is shown below. Each dialog or section is composed from the controller hooks in its own file.

```mermaid
graph TD
  Index[index.ts entry] --> Prefs[PreferencesDialog]
  Index --> Pwd[ChangePasswordDialog]
  Index --> Goog[GoogleLink]
  Index --> Del[AccountDeletionSection]
  Index --> DelStatus[AccountDeletionStatus]
  Index --> Menu[UserMenu]
  Index --> Appear[AppearanceControl]
  Prefs --> Accent[AccentPicker]
  Prefs --> Skin[SkinPicker]
```

Sources: [apps/web/src/modules/account/index.ts:1-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/index.ts#L1-L8)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L75-L75)

Sources: [apps/web/src/modules/account/accent-picker.tsx:25-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/accent-picker.tsx#L25-L51)

## Interfaces and Dependencies

The module calls the following HTTP endpoints. Other calls appear in the controller code, including the deletion preview, deletion status, re-authentication, and Google start and unlink routes.

| Method | Path | Caller |
|---|---|---|
| GET | `/api/v1/exports/json` | `AccountDeletionIntro` (export link) |
| POST | `/api/v1/auth/account/deletion` | `acceptAccountDeletion` |
| GET | `/api/v1/auth/account/deletion-status` | `readAccountDeletionStatus` |
| GET | `/api/v1/auth/account/deletion-preview` | `useAccountDeletionController` |
| POST | `/api/v1/auth/password` | `useChangePassword` |
| PUT | `/api/v1/settings/preferences` | `usePreferencesSave` |
| POST | `/api/v1/auth/reauthenticate` | `useGoogleLinkController` |
| GET | `/api/v1/auth/google/status` | `useGoogleLinkController` |
| POST | `/api/v1/auth/google/start` | `useGoogleLinkController` (link) |
| POST | `/api/v1/auth/google/unlink` | `useGoogleLinkController` (unlink) |

Sources: [apps/web/src/modules/account/account-deletion.tsx:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L52-L52)

Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21)

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

Sources: [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

Deletion is the main multi-step interface. The dialog submits the password and the `DELETE` confirmation. If the submit response is ambiguous, the client falls back to the status receipt.

```mermaid
sequenceDiagram
  participant U as User
  participant D as AccountDeletionDialog
  participant A as acceptAccountDeletion
  participant S as Server
  U->>D: Enter password and DELETE
  D->>A: submit
  A->>S: POST /api/v1/auth/account/deletion
  alt ok, or 5xx/401 with receipt
    S-->>A: receipt or error
    A->>S: GET deletion-status
    S-->>A: DeletionStatus
    A-->>D: status
  else other error
    A-->>D: throw ApiError
  end
```

Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)

The module depends on the query client, CSRF handling through `csrfHeaders`, the workspace session, and the display preferences context. The password change updates the session query with the new CSRF token.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75)

Sources: [apps/web/src/modules/account/google-link.tsx:100-143](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/google-link.tsx#L100-L143)

## Data and State

Preferences use a local draft. The `draft` and `baselineRef` values are compared to decide whether the form is dirty. A successful save writes the `owner-preferences` query, applies the accent, clears the draft, and closes the dialog. Accent is also mirrored to localStorage for first paint.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:312-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L312-L390)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:393-431](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L393-L431)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:675-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L675-L747)

Closing the preferences dialog without saving restores the committed values. It clears the live theme or locale preview and reverts the unsaved accent preview. Reload attempts are tied to an edit session, a request counter, and an auth generation, so stale responses are ignored.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:695-720](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L695-L720)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:605-624](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L605-L624)

Password change state is local to the hook. On success, the hook writes the new `csrfToken` into the session query and clears the three password fields.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:27-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L27-L75)

Deletion keeps the password and confirmation only in component state. Closing the dialog clears them. The receipt and password are kept out of persistent storage. The status page polls `account-deletion-status` every 3 seconds, and it stops when the status is `succeeded` or the receipt returns 404.

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)

Sources: [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)

Skin choice is applied and persisted immediately, outside the preferences draft. The appearance control clears its locale preview when it unmounts.

Sources: [apps/web/src/modules/account/skin-picker.tsx:18-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/skin-picker.tsx#L18-L63)

Sources: [apps/web/src/modules/account/appearance-control.tsx:19-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/appearance-control.tsx#L19-L79)

## Error Handling

Input validations reject bad values before submit:

- The deletion confirmation must equal `DELETE`, and the deletion submit is blocked until the preview has no blockers and the password is non-empty.
- The deletion password is limited to 128 characters.
- The display name is limited to 80 characters.
- The new password must be at least 12 characters, and the confirmation must match it.

Sources: [apps/web/src/modules/account/account-deletion.tsx:158-158](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L158-L158)

Sources: [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L73)

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L127-L127)

Server failures map to fixed translation keys. A 429 response shows the too-many message. A `password_incorrect` code shows the incorrect-password message. A 409 response sets the conflict flag in the preferences dialog.

Sources: [apps/web/src/modules/account/change-password-dialog.tsx:78-155](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L78-L155)

Sources: [apps/web/src/modules/account/account-deletion.tsx:138-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L138-L196)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:675-747](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L675-L747)

Guards in the reload actions keep the draft when a reload fails or is stale. A null result sets the reload error and returns without changing the draft.

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:631-669](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L631-L669)

Sources: [apps/web/src/modules/account/preferences-dialog.tsx:583-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L583-L672)

`readAccountDeletionStatus` throws when the response is not ok. `acceptAccountDeletion` falls back to the status receipt on network errors, on 5xx and 401 responses, and on unreadable success bodies. If no receipt exists, the original rejection is kept.

Sources: [apps/web/src/modules/account/deletion-api.ts:17-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L17-L21)

Sources: [apps/web/src/modules/account/deletion-api.ts:27-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L27-L74)

The status page maps unknown server values to fixed keys, and a 404 receipt shows a no-receipt message rather than the raw value.

Sources: [apps/web/src/modules/account/deletion-status.tsx:50-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L50-L85)

Sources: [apps/web/src/modules/account/deletion-status.tsx:88-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-status.tsx#L88-L115)