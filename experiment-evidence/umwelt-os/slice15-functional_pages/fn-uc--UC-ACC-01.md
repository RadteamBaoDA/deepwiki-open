# UC-ACC-01: Delete user account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-01 | The system creates Account Deletion Request. | User with account write access | User with account write access chooses "Delete my account" on Account deletion section | inferred [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

- Side effects: Login Session [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Account deletion section
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data AccountDeletionOperation
  participant d3 as Data Owner
  participant d4 as Data
  a1->>u1: Delete my account
  u1->>s1: Delete user account
  s1->>s1: checks token
  s1->>d1: reads
  s1->>s1: checks owner password hash, body curren…
  s1->>s1: checks blockers
  s1->>d2: creates
  Note over d3: status: any -> disabled
  s1->>d4: deletes
  s1-->>u1: result
  break http exception
  s1-->>u1: http exception
  end
  break rejected
  s1-->>u1: Too many attempts. Wait a minute before…
  end
  break rejected
  s1-->>u1: Authentication state changed retry the…
  end
  break rejected
  s1-->>u1: Authentication required
  end
  Note over s1: 9 more exceptions: see table
```

[account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

## Preconditions

- Requires account write. [auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89)

## Main Flow

1. The user with account write access chooses "Delete my account" in the Account deletion section. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
2. The system checks that the request does not break this rule: deletion_preview_required. [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
3. The system reads the Login Session and Account Owner records. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks the entered current password and rejects the request if the password is incorrect. [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
5. The system checks for account deletion blockers and rejects the request if any blockers exist. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
6. The system creates an Account Deletion Request. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126)
7. The system sets the Account Owner to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
8. The system deletes the Login Session. [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the deletion receipt token is missing from the request (code deletion_preview_required) [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) | http exception |  | [BR-ACC-27](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "Too many authentication attempts" when more than 5 attempts are recorded for the address, or, for any action other than "login", more than 20 attempts are recorded globally [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | Too many attempts. Wait a minute before trying again.  [en-us/accountDeletion.json:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L18-L18) | [BR-GEN-89](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication state changed; retry the request" when the database reports lock contention with error state "55P03" during a nowait owner or session lock [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-57](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when the owner cannot be found for the stale session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-83](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when the authentication session is missing, is not owned by the owner, or has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-47](fn-rules--cap-gen) |
| E6 | Rejected with "Authentication required" when the owner has no active account under the current workspace setting [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-48](fn-rules--cap-gen) |
| E7 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie fails validation or the CSRF token does not match the session's stored CSRF hash [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-51](fn-rules--cap-gen) |
| E8 | Rejected with "CSRF protection is not configured" when the configured signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-79](fn-rules--cap-gen) |
| E9 | Rejected with "Password is incorrect" when the supplied current password does not match the owner's password [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) | Password is incorrect | The current password is incorrect.  [en-us/accountDeletion.json:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L17-L17) | [BR-ACC-33](fn-rules--cap-b5c9ffed) |
| E10 | Rejected when the account has any deletion blockers [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) | http exception |  | [BR-ACC-06](fn-rules--cap-b5c9ffed) |
| E11 | Rejected when an account deletion operation already exists for the receipt token (code deletion_preview_required) [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) | http exception |  | [BR-ACC-08](fn-rules--cap-b5c9ffed) |
| E12 | Rejected with "Deletion status unavailable" when the deletion status response is not successful [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) | Deletion status unavailable |  | [BR-ACC-22](fn-rules--cap-b5c9ffed) |
| E13 | If the user lacks account write access, the action is denied. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | denied |  | — |


## Postconditions

- The system creates an Account Deletion Request. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126)
- The system sets the Account Owner to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
- The system deletes the Login Session. [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

## Business Rules

[BR-ACC-03](fn-rules--cap-b5c9ffed), [BR-ACC-06](fn-rules--cap-b5c9ffed), [BR-ACC-08](fn-rules--cap-b5c9ffed), [BR-ACC-22](fn-rules--cap-b5c9ffed), [BR-ACC-27](fn-rules--cap-b5c9ffed), [BR-ACC-33](fn-rules--cap-b5c9ffed), [BR-ACC-42](fn-rules--cap-b5c9ffed), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-41](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen), [BR-GEN-51](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-57](fn-rules--cap-gen), [BR-GEN-73](fn-rules--cap-gen), [BR-GEN-79](fn-rules--cap-gen), [BR-GEN-81](fn-rules--cap-gen), [BR-GEN-83](fn-rules--cap-gen), [BR-GEN-89](fn-rules--cap-gen) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

## Test Scenarios

- [Test Scenarios: Account deletion and recovery](fn-tests--cap-b5c9ffed) [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

## Traceability

| Item | Code |
|---|---|
| S1 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
| S2 | `accept_account_deletion` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| S3 | `_lock_auth_session` [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S4 | `accept_account_deletion` [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) |
| S5 | `accept_account_deletion` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| S6 | `accept_account_deletion` [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) |
| S7 | `accept_account_deletion` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| S8 | `accept_account_deletion` [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128) |
| E1 | `accept_account_deletion` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| E2 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E3 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E4 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E5 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E6 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E7 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E8 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E9 | `accept_account_deletion` [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) |
| E10 | `accept_account_deletion` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| E11 | `accept_account_deletion` [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) |
| E12 | `readAccountDeletionStatus` [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) |
| E13 | — [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
| UC-ACC-01 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
