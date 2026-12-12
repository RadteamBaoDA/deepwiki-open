# UC-AUT-10: Change password

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-10 | The system creates/deletes Login Session. | User with account write access | User with account write access chooses "Change password" on Change password dialog | inferred [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Change password dialog
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data AuthSession
  a1->>u1: Change password
  u1->>s1: Change password
  s1->>s1: validates the request
  s1->>s1: checks per address, global count, action
  s1->>d1: reads
  s1->>s1: checks
  s1->>d2: writes
  s1-->>u1: result
  break rejected
  s1-->>u1: Too many attempts. Wait a minute and tr…
  end
  break rejected
  s1-->>u1: Authentication state changed retry the…
  end
  break rejected
  s1-->>u1: Authentication required
  end
  break rejected
  s1-->>u1: Invalid email identifier
  end
  Note over s1: 7 more exceptions: see table
```

[account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Preconditions

- Requires account write. [auth/routes.py:655-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L655-L655)

## Main Flow

1. The User with account write access chooses Change password in the Change password dialog. [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)
2. The system checks the change password request. [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100)
3. The system rejects the request with "Too many authentication attempts" when the attempts from this address exceed the limit, or when a non-login action exceeds the global limit. [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
4. The system reads the User Account. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system rejects the request with "Password is incorrect" when the current password does not match the stored password. [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671)
6. The system rejects the request with "New password must differ from the current password" when the new password matches the current password. [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675)
7. The system creates new Login Sessions and deletes the existing Login Sessions for the account. [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Too many authentication attempts" when more than 5 attempts come from one address, or the action is not "login" and more than 20 global attempts are counted [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | Too many attempts. Wait a minute and try again.  [en-us/account.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/account.json#L1-L1) | [BR-GEN-89](fn-rules--cap-gen) |
| E2 | Rejected with "Authentication state changed; retry the request" when the database reports nowait lock contention with SQLSTATE "55P03" while locking the owner or session [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication required" when the owner is missing [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-83](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the login session is missing, belongs to a different owner than the given owner, or its expiry time has passed [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when the owner's account is not active under the current workspace setting [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-48](fn-rules--cap-gen) |
| E6 | Rejected with "Invalid email identifier" when the email identifier, after trimming and lowercasing, is longer than 320 characters, does not contain exactly one '@' sign, or contains any whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) | Invalid email identifier |  | [BR-GEN-63](fn-rules--cap-gen) |
| E7 | Rejected with "Invalid email identifier" when the email identifier has an empty local part, an empty domain, or a local part longer than 64 characters [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) | Invalid email identifier |  | [BR-GEN-77](fn-rules--cap-gen) |
| E8 | Rejected with "CSRF token is invalid" when the CSRF check is required and the CSRF token is invalid or does not match the session's stored value [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-51](fn-rules--cap-gen) |
| E9 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E10 | Rejected with "Password is incorrect" when the current password is incorrect [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) | Password is incorrect | The current password is incorrect.  [en-us/account.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/account.json#L1-L1) | [BR-AUT-25](fn-rules--cap-fc749882) |
| E11 | Rejected with "New password must differ from the current password" when the new password is the same as the current password [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) | New password must differ from the current password |  | [BR-AUT-35](fn-rules--cap-fc749882) |


## Postconditions

- The system creates new Login Sessions and deletes the existing Login Sessions for the account. [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688)

## Business Rules

[BR-AUT-04](fn-rules--cap-fc749882), [BR-AUT-05](fn-rules--cap-fc749882), [BR-AUT-25](fn-rules--cap-fc749882), [BR-AUT-35](fn-rules--cap-fc749882), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-51](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-63](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-77](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen) [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) [account/change-password-dialog.tsx:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L71-L71)

## Test Scenarios

- [Test Scenarios: Authentication and session management](fn-tests--cap-fc749882) [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39)

## Traceability

| Item | Code |
|---|---|
| S1 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
| S2 | — [auth/schemas.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L100-L100) |
| S3 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `change_password` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| S6 | `change_password` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| S7 | `change_password` [auth/routes.py:677-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L677-L677) [auth/routes.py:680-688](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L680-L688) |
| E1 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E2 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E3 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E4 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E5 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E6 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E7 | `normalize_account_email` [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E8 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E9 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E10 | `change_password` [auth/routes.py:670-671](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L670-L671) |
| E11 | `change_password` [auth/routes.py:672-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L672-L675) |
| UC-AUT-10 | `useChangePassword` [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) |
