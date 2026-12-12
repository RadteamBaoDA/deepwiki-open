# UC-OWN-01: POST /api/v1/auth/setup Account Owner

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OWN-01 [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Goal: The system creates Account Owner. [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Actors: External client [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Trigger: POST /api/v1/auth/setup [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
- Confidence: inferred [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Preconditions

- No precondition found in code. [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Main Flow

1. External client calls POST /api/v1/auth/setup. [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)
2. The system checks the entered data (display_name_max; password-max-length; rule.validation:ReauthenticateRequest.password:max_length; rule.validation:ReauthenticateRequest.password:min_length; validation:LoginRequest.password:min_length; validation:SetupRequest.display_name:custom; validation:SetupRequest.display_name:max_length; validation:SetupRequest.password:max_length; validation:SetupRequest.password:min_length). [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [core/auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [core/auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) [core/auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [core/auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [core/auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
3. The system checks that action, configured_token, cookie, expires_at, global_count, password_hash, per_address, secret, submitted allows the action (Owner setup is not configured; not cookie or not submitted; expires_at &lt;= now or expires_at &gt; now + CSRF_MAX_AGE_SECONDS; CSRF protection is not configured; Too many authentication attempts; A real password hash is required). [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
4. The system creates Account Owner. [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Owner setup is not configured". [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- If the condition is not met, the system shows "". [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- If the condition is not met, the system shows "". [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- If the condition is not met, the system shows "CSRF protection is not configured". [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- If the condition is not met, the system shows "Too many authentication attempts". [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- If the condition is not met, the system shows "A real password hash is required". [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)
- If password is invalid, the system shows "Password must contain 12 to 128 characters". [core/auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [core/auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370)

## Postconditions

- The system creates Account Owner. [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)

## Business Rules

- BR-GEN-07: The condition of this rule could not be worded in business terms. [core/auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)
- BR-GEN-08: displayname must be at most 80. [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258)
- BR-GEN-09: displayname must be at most 200 characters. [core/auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
- BR-GEN-103: The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66)
- BR-GEN-108: The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-123: The condition of this rule could not be worded in business terms. [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173)
- BR-GEN-33: password must be at most 128 characters. [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [core/auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [core/auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-GEN-34: password must be at least 1 characters. [core/auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [core/auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) [core/auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35)
- BR-GEN-74: The condition of this rule could not be worded in business terms. [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74)
- BR-OWN-10: The condition of this rule could not be worded in business terms. [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
- BR-OWN-11: The condition of this rule could not be worded in business terms. [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49)

## Test Scenarios

- [Test Scenarios: Owner authentication and account management](fn-tests--cap-9056fbe1) [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242)

## Traceability

| Item | Code |
|---|---|
| S1 | — [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
| S2 | — [apps/web/src/modules/account/preferences-dialog.tsx:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L258-L258) [apps/web/src/modules/account/account-deletion.tsx:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/account-deletion.tsx#L102-L102) [core/auth/google_schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L27-L27) [core/auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) [core/auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [core/auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [core/auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S3 | `create_owner` [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| S4 | `provision_bootstrap_account_in_uow` [core/auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) |
| E1 | `create_owner` [core/auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| E2 | `_valid_csrf` [core/auth/dependencies.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L65-L66) |
| E3 | `_valid_csrf` [core/auth/dependencies.py:73-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L73-L74) |
| E4 | `_csrf_signature` [core/auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E5 | `_allow_attempt` [core/auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E6 | `provision_bootstrap_account_in_uow` [core/auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| E7 | `recover_bootstrap_account_in_uow` [core/auth/recovery.py:30-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/recovery.py#L30-L31) [core/auth/public.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L369-L370) |
| UC-OWN-01 | `create_owner` [core/auth/routes.py:241-242](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L241-L242) |
