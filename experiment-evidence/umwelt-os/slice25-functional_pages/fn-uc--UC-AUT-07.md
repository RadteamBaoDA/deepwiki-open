# UC-AUT-07: Revoke other sign-in sessions

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-07 | The system deletes Sign-In Session. | User with account write access | POST /api/v1/auth/sessions/revoke-others | inferred [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession
  a1->>s1: Revoke other sign-in sessions
  s1->>d1: deletes
  s1-->>a1: result
```

[auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

## Preconditions

- Requires account write. [auth/routes.py:1240-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1240-L1240)

## Main Flow

1. The user with account write access submits a request to revoke their other sign-in sessions. [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)
2. The system deletes the other Sign-In Sessions belonging to that user. [auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249)

## Postconditions

- The system deletes the other Sign-In Sessions belonging to that user. [auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249)

## Test Scenarios

- [Test Scenarios: Account sign-in and session management](fn-tests--cap-fc749882) [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238)

## Traceability

| Item | Code |
|---|---|
| S1 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
| S2 | `revoke_other_sessions` [auth/routes.py:1244-1249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1244-L1249) |
| UC-AUT-07 | `revoke_other_sessions` [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) |
