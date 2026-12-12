# UC-ACC-01: Accept account deletion

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-01 | User with account write access delete my account (Account Deletion Request) | User with account write access | User with account write access chooses "Delete my account" on Account deletion section | inferred [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |

- Side effects: Account Owner and auth session [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI Account deletion section
  participant s1 as System
  participant d1 as Data AuthSession
  participant d2 as Data Owner
  participant d3 as Data AccountDeletionOperation
  a1->>u1: Delete my account
  u1->>s1: Accept account deletion
  s1->>s1: checks token
  s1->>d1: reads
  s1->>d2: reads
  s1->>s1: checks owner password hash, body current password
  s1->>s1: checks blockers
  s1->>d3: writes
  s1->>d2: writes
  Note over d2: status: any -> disabled
  s1->>d1: deletes
  s1-->>u1: result
  break http exception
  s1-->>u1: Cancel
  end
  break rejected
  s1-->>u1: Too many attempts. Wait a minute before trying again.
  end
  break rejected
  s1-->>u1: Cancel
  end
  break rejected
  s1-->>u1: The current password is incorrect.
  end
  Note over s1: 7 more exceptions: see table
```

[account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)

## Preconditions

- Requires account write. [auth/deletion_routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L89-L89)

## Main Flow

1. The User with account write access chooses "Delete my account" in the Account deletion section to accept account deletion. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40)
2. The system checks that the request does not break this rule: deletion preview required. [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101)
3. The system reads the auth session and Account Owner records. [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
4. The system checks that the request does not break this rule: Password is incorrect. [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110)
5. The system checks whether the account has any deletion blockers. [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)
6. The system creates or updates the Account Deletion Request for the Account Owner. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
7. The system sets the Account Owner state to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
8. The system deletes the auth session. [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the deletion receipt token is missing from the request (code deletion_preview_required) [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) | http exception | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-ACC-13](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "Too many authentication attempts" when the count of remaining attempts is a whole number greater than 0 [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts | Too many attempts. Wait a minute before trying again.  [en-us/accountDeletion.json:18-18](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L18-L18) | [BR-GEN-37](fn-rules--cap-gen) |
| E3 | Rejected with "Authentication state changed; retry the request" when an exception in the cause chain of the DBAPI error has a sqlstate attribute equal to "55P03" [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-GEN-35](fn-rules--cap-gen) |
| E4 | Rejected with "Authentication required" when no account is found for the session [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-GEN-27](fn-rules--cap-gen) |
| E5 | Rejected with "CSRF token is invalid" when the request origin is not allowed or the CSRF token is not valid for the owner session (only when `body.purpose in {"login", "invitation"}`) [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-GEN-25](fn-rules--cap-gen) |
| E6 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is not configured [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-GEN-46](fn-rules--cap-gen) |
| E7 | Rejected with "Password is incorrect" when the entered current password does not match the owner's stored password [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) | Password is incorrect | The current password is incorrect.  [en-us/accountDeletion.json:17-17](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L17-L17) | [BR-GEN-42](fn-rules--cap-gen) |
| E8 | Rejected when account deletion blockers are present for the owner [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) | http exception | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-ACC-03](fn-rules--cap-b5c9ffed) |
| E9 | Rejected when an account deletion operation already exists for the receipt token (code deletion_preview_required) [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) | http exception | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-ACC-05](fn-rules--cap-b5c9ffed) |
| E10 | Rejected with "Deletion status unavailable" when the response is not successful [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) | Deletion status unavailable | Cancel  [en-us/accountDeletion.json:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/accountDeletion.json#L14-L14) | [BR-ACC-11](fn-rules--cap-b5c9ffed) |
| E11 | If the user lacks permission, the request is denied. [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) | denied |  | — |


## Postconditions

- The system creates or updates the Account Deletion Request for the Account Owner. [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
- The system sets the Account Owner state to disabled. [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127)
- The system deletes the auth session. [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128)

## Business Rules

[BR-ACC-02](fn-rules--cap-b5c9ffed), [BR-ACC-03](fn-rules--cap-b5c9ffed), [BR-ACC-05](fn-rules--cap-b5c9ffed), [BR-ACC-11](fn-rules--cap-b5c9ffed), [BR-ACC-13](fn-rules--cap-b5c9ffed), [BR-ACC-23](fn-rules--cap-b5c9ffed), [BR-GEN-01](fn-rules--cap-gen), [BR-GEN-25](fn-rules--cap-gen), [BR-GEN-27](fn-rules--cap-gen), [BR-GEN-28](fn-rules--cap-gen), [BR-GEN-34](fn-rules--cap-gen), [BR-GEN-35](fn-rules--cap-gen), [BR-GEN-37](fn-rules--cap-gen), [BR-GEN-42](fn-rules--cap-gen), [BR-GEN-43](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-48](fn-rules--cap-gen) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113)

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
| S6 | `accept_account_deletion` [auth/deletion_routes.py:126-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L126-L126) [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| S7 | `accept_account_deletion` [auth/deletion_routes.py:127-127](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L127-L127) |
| S8 | `accept_account_deletion` [auth/deletion_routes.py:128-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L128-L128) |
| E1 | `accept_account_deletion` [auth/deletion_routes.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L100-L101) |
| E2 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E3 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E4 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E5 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E6 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E7 | `accept_account_deletion` [auth/deletion_routes.py:104-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L104-L110) |
| E8 | `accept_account_deletion` [auth/deletion_routes.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L112-L113) |
| E9 | `accept_account_deletion` [auth/deletion_routes.py:115-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L115-L116) |
| E10 | `readAccountDeletionStatus` [account/deletion-api.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L19-L19) |
| E11 | — [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
| UC-ACC-01 | `acceptAccountDeletion` [account/deletion-api.ts:32-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/deletion-api.ts#L32-L40) |
