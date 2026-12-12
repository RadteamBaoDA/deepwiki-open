# UC-WOR-03: GET /api/v1/auth/google/callback Google Sign-In Identity

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-WOR-03 [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Goal: The system creates/updates Google Sign-In Identity. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Actors: External client [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Trigger: GET /api/v1/auth/google/callback [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Side effects (conditional): Google Sign-In Identity, SESSION_COOKIE [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
- Confidence: inferred [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Main Flow

1. An external client returns from Google sign-in to the callback endpoint. [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)
2. The system checks that the identifier, terms version, verified-email flag and subject meet their required format, custom check and length limits. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
3. The system checks that the transaction, purpose, binding and settings are valid for this sign-in. [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
4. The system checks that the Google user information is present and valid, and returns the response unchanged if it is not. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
5. The system checks that the email address is well formed and, when the purpose is an invitation, passes the request to the invitation branch. [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
6. The system reads the login session, shared document and workspace invitation records. [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
7. The system creates or updates the Google sign-in identity. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
8. The system may delete the existing session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Authentication is temporarily unavailable". [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)
- The system returns "Invalid email identifier" when the email is too long, does not contain exactly one @ sign, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- The system returns "Invitation is no longer available" when the invitation is no longer live. [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- If the condition is not met, the system shows "invariant violated: row must not be None". [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- The system rejects the request with "A positive actor ID is required" when the actor ID is not a positive integer. [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- The system rejects the request with "A valid workspace and membership role are required" when the workspace identifier or membership role is invalid. [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- The system rejects the request with "A positive membership revision is required" when the membership revision is not a positive integer. [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Authentication required". [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- The system returns "Reauthentication required" when the login is more than five minutes old or its age cannot be determined. [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- The system returns "CSRF protection is not configured" when no signing secret is configured. [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)

## Postconditions

- The system creates or updates the Google sign-in identity. [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985)
- The system may delete the existing session cookie. [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991)

## Business Rules

- BR-AUT-188: For the listed operations and the Live Map credential put, no calculation is defined. [dashboard/live_credentials.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_credentials.py#L463-L463)
- BR-CONN-70: For the listed operations, the calculation applies when the state is complete or completed, and the onboarding step is saved with the current UTC time. [settings/onboarding.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L96-L97)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-1756: Rejected with "Invalid email identifier" when the normalized value is longer than 320 characters, does not contain exactly one at-sign character, or contains any whitespace character [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-1987: Rejected with "Invitation is no longer available" when the invitation is not live for the supplied row and digest [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2362: Rejected with "CSRF protection is not configured" when no secret is provided [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58)
- BR-GEN-2457: Rejected when the owner is missing, the owner's account is not active, the owner has no password set, or the owner has no default workspace [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-2771: Rejected with "invariant violated: row must not be None" when the login session or workspace membership record is missing or its state is None [dashboard/briefs.py:1412-1413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/briefs.py#L1412-L1413) [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3601: For the listed operations, the lifecycle settings retention use and the onboarding step save are included, and no calculation is defined for them. [settings/onboarding.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L98-L98) [_settings/preferences.py:187-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L187-L187)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-602: Google authorization state is invalid [connectors/oauth_routes.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L578-L579) [auth/routes.py:1005-1005](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1005-L1005)
- BR-GEN-626: Row terms version must match the required format [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91)
- BR-GEN-905: Rejected when the account ID is not 1 and multi-workspace is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-GEN-929: Rejected with "Reauthentication required" when the age is missing, is negative, or is greater than 5 minutes [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430)
- BR-GEN-998: Rejected with "Authentication required" [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492)
- BR-GOA-04: Row citations must be at most 40 [dashboard/_export.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_export.py#L454-L454) [dashboard/_brief_evidence.py:212-212](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_brief_evidence.py#L212-L212)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-OWN-150: For the listed operations, the calculation applies when the state is active. [agents/worker.py:456-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L456-L458)
- BR-REP-349: For the listed operations, no calculation is defined. [_routes/activation.py:1273-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/activation.py#L1273-L1273)
- BR-WOR-05: Userinfo email verified must pass its custom check [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026)
- BR-WOR-08: Userinfo sub must be at most 255 characters long [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025)
- BR-WOR-22: Rejected when no active account can be found for the owner (states None, active, owner; role owner) [auth/routes.py:1101-1109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1101-L1109)
- BR-WOR-23: The condition of this rule could not be worded in business terms. [auth/routes.py:918-920](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L918-L920)
- BR-WOR-24: Rejected when the owner ID is not a whole number, excluding booleans, for the owner in the owner state [auth/routes.py:943-944](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L943-L944)
- BR-WOR-30: Rejected when the linked user is set and is not the owner [auth/routes.py:951-953](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L951-L953)
- BR-WOR-32: Rejected when the account email normalization fails with a value error [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075)
- BR-WOR-34: The condition of this rule could not be worded in business terms. [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071)
- BR-WOR-45: Rejected when the owner is absent (None), or no active account can be retrieved for the owner (states: None, active, owner; roles: owner) [auth/routes.py:906-916](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L906-L916)
- BR-WOR-46: Rejected when the owner is missing [_settings/preferences.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/preferences.py#L308-L309) [auth/routes.py:955-957](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L955-L957)
- BR-WOR-58: The condition of this rule could not be worded in business terms. [auth/routes.py:870-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L870-L871)
- BR-WOR-59: Rejected when the owner identifier on the subject identity differs from the owner's id, or the identity issuer differs from the Google issuer, or the identity subject differs from the subject, while the state is owner and the role is owner [auth/routes.py:975-979](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L975-L979)
- BR-WOR-63: Rejected when the target email differs from the supplied email [auth/routes.py:851-853](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L851-L853)
- BR-WOR-66: Rejected when the transaction is not a dictionary, the purpose is not allowed, the binding is missing or mismatched, or Google is not configured [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062)
- BR-WOR-67: The condition of this rule could not be worded in business terms. [auth/routes.py:961-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L961-L971)
- BR-WOR-76: Rejected with "Authentication is temporarily unavailable" when a Redis error or a timeout error is raised while taking the OAuth state; states unavailable [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011)

## Test Scenarios

- [Test Scenarios: Manage workspace invitations and owner account access](fn-tests--cap-eeecd959) [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032)

## Traceability

| Item | Code |
|---|---|
| S1 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [auth/routes.py:1026-1026](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1026-L1026) [auth/routes.py:1025-1025](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1025-L1025) |
| S3 | `google_callback` [auth/routes.py:1054-1062](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1054-L1062) |
| S4 | `google_callback` [auth/routes.py:1070-1071](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1070-L1071) |
| S5 | `google_callback` [auth/routes.py:1073-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1073-L1075) |
| S6 | `invitation_target` [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:478-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L478-L483) |
| S7 | `_google_link_branch` [auth/routes.py:981-983](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L981-L983) [auth/routes.py:985-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L985-L985) |
| S8 | `_google_link_branch` [auth/routes.py:991-991](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L991-L991) |
| E1 | `_consume_google_state` [auth/routes.py:1008-1011](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1008-L1011) |
| E2 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E3 | `invitation_target` [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) |
| E4 | `invitation_target` [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E8 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E9 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E10 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| UC-WOR-03 | `google_callback` [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
