# UC-AUT-08: Revoke another session of the caller's account

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT-08 | The system deletes Login Session. | User with account write access | `DELETE /api/v1/auth/sessions/{session_id}` | inferred [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant s1 as System
  participant d1 as Data AuthSession
  a1->>s1: Revoke another session of the caller s account
  s1->>s1: checks session id
  s1->>s1: checks auth session token hash, session id
  s1->>d1: deletes
  s1->>s1: checks result
  s1-->>a1: result
  break Session not found
  s1-->>a1: Session not found
  end
  break Use logout to end the current session
  s1-->>a1: Use logout to end the current session
  end
  Note over s1: 1 more exceptions: see table
```

[auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

## Preconditions

- Requires account write. [auth/routes.py:1260-1260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1260-L1260)

## Main Flow

1. The signed-in user with account write access submits a request to revoke one session of their account by its identifier. [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)
2. The system checks that the request does not break this rule: BR-AUT-17: Rejected with "Session not found" when the session ID is not exactly 16 characters long. [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265)
3. The system checks that the request does not break this rule: BR-AUT-13: Rejected with "Use logout to end the current session" when the token hash of the auth session starts with the session id in the request. [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267)
4. The system deletes the matching session belonging to the user's account. [auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)
5. The system checks that the request does not break this rule: BR-AUT-18: Rejected with "Session not found" when the result's rowcount, taken as 0 when absent, is zero. [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Session not found" when the session ID is not exactly 16 characters long [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) | Session not found | — | [BR-AUT-17](fn-rules--cap-fc749882) |
| E2 | Rejected with "Use logout to end the current session" when the token hash of the auth session starts with the session id in the request [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) | Use logout to end the current session | — | [BR-AUT-13](fn-rules--cap-fc749882) |
| E3 | Rejected with "Session not found" when the result's rowcount, taken as 0 when absent, is zero [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) | Session not found | — | [BR-AUT-18](fn-rules--cap-fc749882) |


## Postconditions

- The system deletes the matching session belonging to the user's account. [auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273)

## Business Rules

[BR-AUT-13](fn-rules--cap-fc749882), [BR-AUT-17](fn-rules--cap-fc749882), [BR-AUT-18](fn-rules--cap-fc749882) [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265)

## Test Scenarios

- [Test Scenarios: Account authentication and session management](fn-tests--cap-fc749882) [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257)

## Traceability

| Item | Code |
|---|---|
| S1 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
| S2 | `revoke_session` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
| S3 | `revoke_session` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| S4 | `revoke_session` [auth/routes.py:1268-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1268-L1273) |
| S5 | `revoke_session` [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| E1 | `revoke_session` [auth/routes.py:1264-1265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1264-L1265) |
| E2 | `revoke_session` [auth/routes.py:1266-1267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1266-L1267) |
| E3 | `revoke_session` [auth/routes.py:1275-1276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1275-L1276) |
| UC-AUT-08 | `revoke_session` [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) |
