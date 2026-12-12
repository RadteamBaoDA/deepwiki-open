# UC-AUTH-25: Sign in as the owner account Login session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTH-25 | The system updates Login session. | Signed-in user | Signed-in user chooses "Sign in as the owner account" on Login page | inferred [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) |

> Note: +7 more in the rule catalogue [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Login page
  participant s1 as System
  participant d1 as Data WorkspaceInvitation
  participant d2 as Data AuthSession
  participant d3 as Data Owner
  a1->>u1: Sign in as the owner account
  u1->>s1: Sign in as the owner account Login sess…
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: updates
  s1->>d3: reads
  s1->>d2: creates
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Google sign-in is not configured
  end
  break rejected
  s1-->>u1: CSRF protection is not configured
  end
  break rejected
  s1-->>u1: Too many authentication attempts
  end
  Note over s1: 21 more exceptions: see table
```

[login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

## Main Flow

1. Signed-in user opens Login page and chooses "Sign in as the owner account". [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)
2. The system checks that Google sign-in is configured, that the CSRF token is valid, and that invitation acceptance is enabled. [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7)
3. The system reads the workspace invitation record. [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527)
4. The system updates the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
5. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355)
6. The system creates a new login session. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)
7. The system calculates a delay before the sign-in result is returned. [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Google sign-in is not configured" when Google sign-in is not configured [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) | Google sign-in is not configured |  | [BR-AUTH-25](fn-rules--cap-fc749882) |
| E3 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-2875](fn-rules--cap-gen) |
| E4 | Rejected with "Too many authentication attempts" when authentication attempts from this address exceed five, or attempts for a non-login action across all addresses exceed twenty [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-3122](fn-rules--cap-gen) |
| E5 | Rejected with "Invitation is no longer available" when the invitation is no longer live [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) | Invitation is no longer available |  | [BR-GEN-2306](fn-rules--cap-gen) |
| E6 | Rejected with "invariant violated: row must not be None" when the brief schedule record for the workspace and owner is missing [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) | invariant violated: row must not be None |  | [BR-GEN-3376](fn-rules--cap-gen) |
| E7 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) | Origin is not allowed |  | [BR-GEN-2308](fn-rules--cap-gen) |
| E8 | Rejected with "Authentication required" when no access token is provided [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) | Authentication required |  | [BR-GEN-2918](fn-rules--cap-gen) |
| E9 | Rejected with "Authentication required" when the row is None, or row.expires_at is less than or equal to now [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) | Authentication required |  | [BR-GEN-3353](fn-rules--cap-gen) |
| E10 | The request fails with the message Email or password is incorrect when the email is longer than 320 characters, does not contain exactly one @ sign, or contains whitespace. [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  | 401: Email or password is incorrect |  | [BR-GEN-1988](fn-rules--cap-gen), [BR-GEN-2785](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E13 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E14 | Rejected with "Authentication required" when no active account is found for the session's owner [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) | Authentication required |  | [BR-GEN-939](fn-rules--cap-gen) |
| E15 | Rejected with "CSRF token is invalid" when the CSRF token does not match the session's signed CSRF proof [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) | CSRF token is invalid |  | [BR-GEN-2313](fn-rules--cap-gen) |
| E16 | Rejected with "Authentication required" when no authentication session is found for the request [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) | Authentication required |  | [BR-AUTH-28](fn-rules--cap-fc749882) |
| E17 | Rejected with "Authentication state changed; retry the request" when the database reports the nowait lock-contention state 55P03 on the owner row [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) | Authentication state changed; retry the request |  | [BR-GEN-1632](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the owner is missing [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) | Authentication required |  | [BR-GEN-3001](fn-rules--cap-gen) |
| E19 | Rejected with "Authentication required" when auth session is None, or auth_session.owner_id differs from owner_id, or auth_session.expires_at is at or before datetime.now(UTC) [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) | Authentication required |  | [BR-GEN-1070](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the owner has no active account [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) | Authentication required |  | [BR-GEN-1080](fn-rules--cap-gen) |
| E21 | Rejected with "CSRF token is invalid" when CSRF checking is required and the CSRF cookie is invalid or the supplied CSRF token does not match the session's stored token [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) | CSRF token is invalid |  | [BR-GEN-1193](fn-rules--cap-gen) |
| E22 | Rejected with "Reauthentication required" when the owner's last password reauthentication is missing, lies in the future, or is more than 5 minutes old [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) | Reauthentication required |  | [BR-GEN-972](fn-rules--cap-gen) |
| E23 | Rejected with "Authentication is temporarily unavailable" when the login binding was not stored [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) | Authentication is temporarily unavailable |  | [BR-AUTH-84](fn-rules--cap-fc749882) |
| E24 | Rejected with "Unsafe authorization URL" when the authorization URL is not safe [core/safe-url.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/safe-url.ts#L19-L19) | Unsafe authorization URL |  | [BR-OWN-32](fn-rules--cap-9056fbe1) |
| E25 | Rejected with "CSRF token is invalid" when the submitted CSRF token does not validate against the CSRF cookie [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) | CSRF token is invalid |  | [BR-AUTH-54](fn-rules--cap-fc749882) |


## Postconditions

- The system updates the login session. [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132)
- The system creates a new login session. [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414)

## Business Rules

[BR-AUTH-04](fn-rules--cap-fc749882), [BR-AUTH-05](fn-rules--cap-fc749882), [BR-AUTH-06](fn-rules--cap-fc749882), [BR-AUTH-15](fn-rules--cap-fc749882), [BR-AUTH-17](fn-rules--cap-fc749882), [BR-AUTH-25](fn-rules--cap-fc749882), [BR-AUTH-26](fn-rules--cap-fc749882), [BR-AUTH-27](fn-rules--cap-fc749882), [BR-AUTH-28](fn-rules--cap-fc749882), [BR-AUTH-39](fn-rules--cap-fc749882), [BR-AUTH-54](fn-rules--cap-fc749882), [BR-AUTH-64](fn-rules--cap-fc749882), [BR-AUTH-70](fn-rules--cap-fc749882), [BR-AUTH-84](fn-rules--cap-fc749882), [BR-AUTH-98](fn-rules--cap-fc749882), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1070](fn-rules--cap-gen), [BR-GEN-1080](fn-rules--cap-gen), [BR-GEN-1193](fn-rules--cap-gen), [BR-GEN-1569](fn-rules--cap-gen), [BR-GEN-1632](fn-rules--cap-gen), [BR-GEN-1988](fn-rules--cap-gen), [BR-GEN-2306](fn-rules--cap-gen), [BR-GEN-2308](fn-rules--cap-gen), [BR-GEN-2313](fn-rules--cap-gen), [BR-GEN-2397](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2785](fn-rules--cap-gen), [BR-GEN-2875](fn-rules--cap-gen), [BR-GEN-2918](fn-rules--cap-gen), [BR-GEN-2944](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3001](fn-rules--cap-gen), [BR-GEN-3122](fn-rules--cap-gen), [BR-GEN-3353](fn-rules--cap-gen), [BR-GEN-3376](fn-rules--cap-gen), [BR-GEN-3578](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-939](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-972](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-32](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [providers/google_api.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/google_api.py#L262-L262) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63)

## Test Scenarios

- [Test Scenarios: Manage account sessions and workspace access](fn-tests--cap-fc749882) [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

## Open Questions

- +7 more in the rule catalogue [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319)

## Traceability

| Item | Code |
|---|---|
| S1 | `useLoginRequests` [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) |
| S2 | — [auth/google_schemas.py:8-8](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L8-L8) [auth/google_schemas.py:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/google_schemas.py#L7-L7) [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) [auth/routes.py:719-722](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L719-L722) [auth/routes.py:725-726](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L725-L726) [auth/schemas.py:63-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L63-L63) [auth/schemas.py:62-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L62-L62) |
| S3 | `invitation_target` [workspaces/public.py:523-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L523-L527) |
| S4 | `_account_session` [auth/dependencies.py:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L132-L132) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [auth/routes.py:355-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L355-L355) [auth/routes.py:366-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L366-L366) |
| S6 | `_login_verify` [auth/routes.py:414-414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L414-L414) |
| S7 | `_login_record` [auth/routes.py:226-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L226-L226) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `google_start` [auth/routes.py:716-717](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L716-L717) |
| E3 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E4 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E5 | `invitation_target` [workspaces/public.py:528-529](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L528-L529) |
| E6 | `invitation_target` [workspaces/public.py:530-531](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L530-L531) |
| E7 | `require_account_write` [auth/dependencies.py:177-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L177-L178) |
| E8 | `_account_session` [auth/dependencies.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L117-L118) |
| E9 | `_account_session` [auth/dependencies.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L121-L122) |
| E10 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)  [auth/public.py:36-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L36-L37) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E12 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E13 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E14 | `_account_session` [auth/dependencies.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L139-L140) |
| E15 | `require_account_write` [auth/dependencies.py:180-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L180-L185) |
| E16 | `google_start` [auth/routes.py:736-737](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L736-L737) |
| E17 | `_raise_if_owner_lock_busy` [auth/routes.py:437-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L437-L439) |
| E18 | `_lock_owner_session` [auth/routes.py:519-520](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L519-L520) |
| E19 | `_lock_auth_session` [auth/routes.py:487-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L487-L492) |
| E20 | `_lock_owner_session` [auth/routes.py:524-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L524-L532) |
| E21 | `_lock_owner_session` [auth/routes.py:533-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L533-L541) |
| E22 | `_require_recent_reauthentication` [auth/routes.py:429-430](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L429-L430) |
| E23 | `google_start` [auth/routes.py:763-764](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L763-L764) |
| E24 | `assignAuthorizationUrl` [core/safe-url.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/safe-url.ts#L19-L19) |
| E25 | `login` [auth/routes.py:315-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L315-L316) |
| UC-AUTH-25 | `useLoginRequests` [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) |
