# UC-AUTH-02: Handle Google sign-in callback

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUTH-02 [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Goal: The system checks that binding, email, normalized, purpose, settings, stored, target.email, transaction, userinfo allows the action (transaction not dict, purpose not allowed, binding missing or mismatched, or Google not configured; not google userinfo valid(userinfo); normalize account email raises ValueError; Invalid email identifier; target.email != email; stored). [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Actors: External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Trigger: GET /api/v1/auth/google/callback [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Confidence: inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Preconditions

- No precondition found in code. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Main Flow

1. An external client sends a Google sign-in callback request. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the Google account email is verified and that the subject identifier is within the maximum allowed length. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
3. The system checks the sign-in transaction, binding, purpose, settings, Google user information and normalized email, confirms that the invitation target email matches, and verifies that the enrollment proof is stored. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)

## Alternative and Exception Flows

- The request is rejected with the message "Authentication is temporarily unavailable" when the stored OAuth state cannot be retrieved because of a cache error or timeout. [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- The flow ends without signing in when the sign-in transaction is invalid, the purpose is not allowed, the binding is missing or mismatched, or Google sign-in is not configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
- The flow ends without signing in when the Google user information is not valid. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
- The flow ends without signing in when the email address cannot be normalized. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
- The email is rejected with the message "Invalid email identifier" when it exceeds 320 characters, does not contain exactly one @ sign, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The flow ends when the invitation target's email does not match the email from Google. [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853)
- The flow ends when the stored state is reported as stored. [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871)

## Postconditions

- No change to data or messages found in code. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Business Rules

- BR-AUTH-01: The condition of this rule could not be worded in business terms. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026)
- BR-AUTH-02: state must be at most 256 characters. [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005)
- BR-AUTH-03: sub must be at most 255 characters. [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
- BR-AUTH-04: An account email that fails normalization is rejected as invalid. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
- BR-AUTH-05: Google account information that fails validation is rejected. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
- BR-AUTH-06: This guard applies only when the relevant record is stored. [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871)
- BR-AUTH-07: A request is rejected when the target's email does not match the email supplied. [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853)
- BR-AUTH-08: A sign-in transaction is rejected if it is malformed, has a disallowed purpose, lacks or mismatches its binding, or if Google is not configured. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
- BR-AUTH-09: The request is rejected with the message "Authentication is temporarily unavailable" when a Redis error or timeout occurs while retrieving the OAuth state. [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- BR-GEN-01: The condition of this rule could not be worded in business terms. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-93: An email identifier is rejected as "Invalid email identifier" if it is longer than 320 characters, does not contain exactly one @ symbol, or contains any whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)

## Test Scenarios

- [Test Scenarios: Authentication and account access management](fn-tests--cap-e4115d2f) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Traceability

| Item | Code |
|---|---|
| S1 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| S2 | `_google_userinfo_valid` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| S3 | `google_callback` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) |
| E1 | `_consume_google_state` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| E2 | `google_callback` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| E3 | `google_callback` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| E4 | `google_callback` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| E5 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E6 | `_google_invitation_branch` [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853) |
| E7 | `_google_invitation_branch` [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871) |
| UC-AUTH-02 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
