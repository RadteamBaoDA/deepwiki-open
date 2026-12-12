# UC-ACC-02: Read account deletion progress

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-02 [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Goal: Let an external client see the safe progress of an account deletion using only the deletion receipt, including after the session has been revoked. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Actors: External client [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Trigger: GET /api/v1/auth/account/deletion-status [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
- Confidence: inferred [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Main Flow

1. The external client requests the progress of an account deletion. [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)
2. The system checks whether a deletion receipt is available for the operation. [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
3. The system checks that the receipt token is present. [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (http exception). [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- If the receipt token is missing, the system fails with the message "invariant violated: token must not be None". [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Business Rules

- BR-ACC-03: Receipt cookie must match the required format [auth/deletion_routes.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L39-L39)
- BR-ACC-17: Rejected when no deletion operation is found for the presented receipt token (code deletion_receipt_unavailable) [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147)
- BR-ACC-28: Rejected with "invariant violated: token must not be None" when no receipt token is present on the request [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149)

## Test Scenarios

- [Test Scenarios: Account deletion and erasure](fn-tests--cap-b5c9ffed) [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137)

## Traceability

| Item | Code |
|---|---|
| S1 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
| S2 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| S3 | `account_deletion_status` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| E1 | `account_deletion_status` [auth/deletion_routes.py:146-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L146-L147) |
| E2 | `account_deletion_status` [auth/deletion_routes.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L148-L149) |
| UC-ACC-02 | `account_deletion_status` [auth/deletion_routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_routes.py#L136-L137) |
