# UC-ACC-02: Read account deletion progress

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ACC-02 | The system checks that the request does not break this rule: invariant violated: token must not be None. | Visitor | GET /api/v1/auth/account/deletion-status | inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  a1->>s1: Read account deletion progress
  s1->>s1: checks operation
  s1->>s1: checks token
  s1-->>a1: result
  break http exception
  s1-->>a1: http exception
  end
  break rejected
  s1-->>a1: invariant violated token must not be No…
  end
```

[auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Main Flow

1. A visitor requests the account deletion status, and the response is marked so that it is not cached. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system looks up the deletion operation for the receipt token and rejects the request as unavailable when no operation is found. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
3. The system checks that the request does not break this rule: invariant violated: token must not be None. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the deletion receipt does not match any deletion operation (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) | http exception |  | [BR-ACC-17](fn-rules--cap-b5c9ffed) |
| E2 | Rejected with "invariant violated: token must not be None" when the deletion receipt token is missing [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) | invariant violated: token must not be None |  | [BR-ACC-28](fn-rules--cap-b5c9ffed) |


## Business Rules

[BR-ACC-03](fn-rules--cap-b5c9ffed), [BR-ACC-17](fn-rules--cap-b5c9ffed), [BR-ACC-28](fn-rules--cap-b5c9ffed) [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)

## Test Scenarios

- [Test Scenarios: Account deletion and recovery](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Traceability

| Item | Code |
|---|---|
| S1 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| S2 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| S3 | `account_deletion_status` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| E1 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| E2 | `account_deletion_status` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
