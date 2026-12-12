# UC-ACC-03: GET /api/v1/auth/google/callback Google Sign-In Link

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-03 [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Goal: Match a Google-verified email to an owner account and establish a valid sign-in session or link. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Actors: External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Trigger: GET /api/v1/auth/google/callback [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Side effects (conditional): Google Sign-In Link, SESSION_COOKIE [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Confidence: inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Main Flow

1. The external client returns from Google sign-in to the callback endpoint. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the Email verified value passes its custom check and that the Sub value is at most 255 characters long. [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
3. The system checks that the transaction, purpose, binding and settings are valid before continuing. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
4. The system checks that the userinfo returned by Google is valid. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
5. The system checks whether the sign-in is for an invitation and routes it to the invitation branch when it is. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
6. The system reads the existing auth session and Account Owner records. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483)
7. The system creates or updates the Google Sign-In Link. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
8. The system may delete the session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Alternative and Exception Flows

- If a Redis error or timeout occurs while retrieving the OAuth state, the system responds with "Authentication is temporarily unavailable". [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- If the email identifier is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the CSRF signing secret is not configured, the system rejects the request with "CSRF protection is not configured". [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- Internal checks: BR-GEN-40, BR-GEN-42 [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)

## Postconditions

- The system creates or updates the Google Sign-In Link. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
- The system may delete the session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Business Rules

- BR-ACC-02: Userinfo email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026)
- BR-ACC-04: State must be at most 256 characters long [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005)
- BR-ACC-05: Userinfo sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
- BR-ACC-09: Rejected when no active account exists for the owner [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109)
- BR-ACC-10: Rejected when no Google identity is found for the subject, or the found identity belongs to a different owner than the current owner [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920)
- BR-ACC-11: Rejected when the owner ID is not an integer or is a boolean [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944)
- BR-ACC-13: Rejected when the Google identity is already linked to a different owner than the one being signed in [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953)
- BR-ACC-14: Rejected (condition: normalize account email raises ValueError) [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
- BR-ACC-15: Rejected when the Google user information in the token is not valid [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
- BR-ACC-19: Rejected when the owner is missing or the owner has no active account [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916)
- BR-ACC-20: Rejected when the owner is missing [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957)
- BR-ACC-23: Rejected when the enrollment proof is not stored [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871)
- BR-ACC-24: Rejected when the subject's existing identity belongs to a different owner, or the owner's linked identity has a different issuer or subject than this Google account [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979)
- BR-ACC-26: Rejected when the invitation target email differs from the Google account email [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853)
- BR-ACC-29: Rejected when the transaction is not a valid record with a login, link, or invitation purpose, the stored binding is missing or does not match the binding cookie, or Google sign-in is not configured [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
- BR-ACC-30: Rejected when the stored session hash differs from the current session's token hash, or the owner has no active account under the configured multi-workspace setting [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971)
- BR-ACC-37: Rejected with "Authentication is temporarily unavailable" (condition: RedisError or TimeoutError raised while taking OAuth state) [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- BR-GEN-01: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-36: Rejected when the account ID is not 1 and the multi-workspace rollout flag is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-40: Rejected with "Reauthentication required" when the last successful password check is missing, lies in the future, or is more than 5 minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-GEN-42: Rejected with "Authentication required" when no session is found, the session belongs to a different owner, or the session has expired [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GEN-55: Rejected with "Invalid email identifier" when the email identifier is longer than 320 characters, does not contain exactly one "@" character, or contains whitespace [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-62: Rejected with "CSRF protection is not configured" when the configured CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-64: Rejected when the owner is missing, the account state is not "active", the password hash is empty, or no default workspace is set [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-82: Account Owner account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-83: Account Owner email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-85: Account Owner id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

## Test Scenarios

- [Test Scenarios: Resumable account deletion](fn-tests--cap-b5c9ffed) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Traceability

| Item | Code |
|---|---|
| S1 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| S2 | `_google_userinfo_valid` [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| S3 | `google_callback` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| S4 | `google_callback` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| S5 | `google_callback` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| S6 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) |
| S7 | `_google_link_branch` [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) |
| S8 | `_google_link_branch` [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) |
| E1 | `_consume_google_state` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| E2 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E3 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-ACC-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
