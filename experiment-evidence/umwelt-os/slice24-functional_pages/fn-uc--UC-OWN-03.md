# UC-OWN-03: Change account password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-03 | User with account write access change password (Account Owner) | User with account write access | User with account write access chooses "Change password" on Change password dialog | inferred [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

- Side effects: Login Session [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Change password dialog
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  a1->>u1: Change password
  u1->>s1: Change account password
  s1->>s1: validates the request
  s1->>s1: checks per address, global count, action
  s1->>d1: reads
  s1->>s1: checks
  s1->>d1: writes
  s1->>d2: writes
  s1-->>u1: result
  break Too many authentication attempts
  s1-->>u1: Too many attempts. Wait a minute and try again.
  end
  break Authentication state changed retry the request
  s1-->>u1: Authentication state changed retry the request
  end
  break Authentication required
  s1-->>u1: Authentication required
  end
  break CSRF token is invalid
  s1-->>u1: CSRF token is invalid
  end
  Note over s1: 5 more exceptions: see table
```

[account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Preconditions

- Requires account write. [auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655)

## Main Flow

1. A user with account write access chooses Change password in the Change password dialog to start changing the Account Owner's password. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
2. The system checks the incoming password change request. [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100)
3. The system checks the number of authentication attempts by address, globally, and by action, and rejects the request with "Too many authentication attempts" when more than 5 attempts come from one address or, for actions other than login, more than 20 attempts occur globally. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
4. The system reads the Login Session. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483)
5. The system checks that the current password is correct and rejects the request with "Password is incorrect" if it is not. [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671)
6. The system checks that the new password differs from the current password and rejects the request with "New password must differ from the current password" if it does not. [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675)
7. The system updates the Account Owner's password, deletes the existing Login Session records for that owner, and creates a new Login Session. [auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Too many authentication attempts" when the number of attempts from this address is above 5, or the action is other than "login" and the global attempt count is above 20 [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | Too many attempts. Wait a minute and try again.  [en-us/account.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/account.json#L1-L1) | [BR-GEN-72](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication state changed; retry the request" when the underlying exception chain contains an error whose SQLSTATE indicates PostgreSQL nowait lock contention on the owner lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request | — | [BR-GEN-50](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when no owner is found for the session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required | — | [BR-GEN-66](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the authentication session is missing, belongs to a different owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required | — | [BR-GEN-41](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when the owner has no active account [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required | — | [BR-GEN-42](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie or submitted CSRF token fails validation against the session [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid | — | [BR-GEN-45](fn-rules--cap-gen) |
| E7 | Rejected with "CSRF protection is not configured" when no signing secret is configured for CSRF protection [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | — | [BR-GEN-62](fn-rules--cap-gen) |
| E8 | Rejected with "Password is incorrect" when the submitted current password does not match the stored password [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) | Password is incorrect | The current password is incorrect.  [en-us/account.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/account.json#L1-L1) | [BR-OWN-08](fn-rules--cap-9056fbe1) |
| E9 | Rejected with "New password must differ from the current password" when the new password is the same as the owner's current password [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) | New password must differ from the current password | — | [BR-OWN-12](fn-rules--cap-9056fbe1) |


## Postconditions

- The system updates the Account Owner's password, deletes the existing Login Session records for that owner, and creates a new Login Session. [auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677)

## Business Rules

[BR-GEN-01](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-42](fn-rules--cap-gen), [BR-GEN-45](fn-rules--cap-gen), [BR-GEN-49](fn-rules--cap-gen), [BR-GEN-50](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-62](fn-rules--cap-gen), [BR-GEN-64](fn-rules--cap-gen), [BR-GEN-66](fn-rules--cap-gen), [BR-GEN-72](fn-rules--cap-gen), [BR-OWN-03](fn-rules--cap-9056fbe1), [BR-OWN-04](fn-rules--cap-9056fbe1), [BR-OWN-08](fn-rules--cap-9056fbe1), [BR-OWN-12](fn-rules--cap-9056fbe1) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)

## Test Scenarios

- [Test Scenarios: Initial owner account setup](fn-tests--cap-9056fbe1) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Traceability

| Item | Code |
|---|---|
| S1 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
| S2 | — [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) |
| S3 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| S4 | `_lock_auth_session` [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) |
| S5 | `change_password` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| S6 | `change_password` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| S7 | `change_password` [auth/routes.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L676-L676) [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) |
| E1 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E2 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E3 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E4 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E5 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E6 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E7 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E8 | `change_password` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| E9 | `change_password` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| UC-OWN-03 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
