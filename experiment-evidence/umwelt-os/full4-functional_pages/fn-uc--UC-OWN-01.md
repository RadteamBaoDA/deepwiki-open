# UC-OWN-01: Create owner Account owner

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OWN-01 | The system creates Account owner. | Visitor | Create owner | inferred [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |

- Side effects (conditional): Workspace, WorkspaceMembership [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)

```mermaid
sequenceDiagram
  participant a1 as Visitor
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data Workspace , WorkspaceMembership
  a1->>s1: Create owner Account owner
  s1->>s1: validates the request
  s1->>s1: checks configured token
  s1->>s1: checks origin, settings
  s1->>d1: creates
  opt may create Workspace , Workspa…
  s1->>d2: creates
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: CSRF protection is not configured
  end
  break rejected
  s1-->>a1: Owner setup is not configured
  end
  break rejected
  s1-->>a1: Origin is not allowed
  end
  break rejected
  s1-->>a1: Setup token is invalid
  end
  Note over s1: 12 more exceptions: see table
```

[setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)

## Main Flow

1. Visitor opens and chooses "Create owner". [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)
2. The system checks the incoming setup request. [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36)
3. The system checks that the request does not break this rule: Owner setup is not configured. [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260)
4. The system rejects the request when the request origin is not allowed. [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262)
5. The system rejects the request when the setup token is missing or does not match the configured token. [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264)
6. The system creates Account owner. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)
7. The system may create Workspace, WorkspaceMembership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "CSRF protection is not configured" when the CSRF signing secret is empty [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) | CSRF protection is not configured |  | [BR-GEN-2875](fn-rules--cap-gen) |
| E2 | Rejected with "Owner setup is not configured" when the configured setup token is empty; roles=owner [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) | Owner setup is not configured |  | [BR-OWN-85](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Origin is not allowed" when the request origin is not allowed [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) | Origin is not allowed |  | [BR-OWN-45](fn-rules--cap-9056fbe1) |
| E4 | Rejected with "Setup token is invalid" when the supplied setup token is missing or does not equal the configured setup token [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) | Setup token is invalid |  | [BR-OWN-105](fn-rules--cap-9056fbe1) |
| E5 | Rejected with "CSRF token is invalid" when the CSRF token does not validate against the CSRF cookie [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) | CSRF token is invalid |  | [BR-OWN-46](fn-rules--cap-9056fbe1) |
| E6 | Rejected with "Too many authentication attempts" when authentication attempts from this address exceed five, or attempts for a non-login action across all addresses exceed twenty [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) | Too many authentication attempts |  | [BR-GEN-3122](fn-rules--cap-gen) |
| E7 | Rejected with "A real password hash is required" when no real password hash is supplied for the owner account during setup [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) | A real password hash is required |  | [BR-OWN-99](fn-rules--cap-9056fbe1) |
| E8 | Rejected with "Owner is already configured" when a competing setup has already configured the owner [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) | Owner is already configured |  | [BR-OWN-44](fn-rules--cap-9056fbe1) |
| E9 | The setup page shows "Passwords do not match." when the password and confirmation differ. [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) | Passwords do not match. |  | — |
| E10 | The setup page shows "Enter the setup token." when the setup token is left empty. [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) | Enter the setup token. |  | — |
| E11 | The setup page shows "Use at least 12 characters." when the password is shorter than 12 characters. [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) | Use at least 12 characters. |  | — |
| E12 | If the request fails, the system shows "Setup could not be completed.". [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) | Setup could not be completed. |  | — |
| E13 | The setup page shows "Passwords do not match." when the password and confirmation differ. [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) | Passwords do not match. |  | — |
| E14 | The setup page shows "Enter the setup token." when the setup token is left empty. [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) | Enter the setup token. |  | — |
| E15 | The setup page shows "Use at least 12 characters." when the password is shorter than 12 characters. [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) | Use at least 12 characters. |  | — |
| E16 | If the request fails, the system shows "Setup could not be completed.". [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) | Setup could not be completed. |  | — |


## Postconditions

- The system creates Account owner. [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51)
- The system may create Workspace, WorkspaceMembership. [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156)

## Business Rules

[BR-GEN-143](fn-rules--cap-gen), [BR-GEN-1569](fn-rules--cap-gen), [BR-GEN-2397](fn-rules--cap-gen), [BR-GEN-2875](fn-rules--cap-gen), [BR-GEN-3122](fn-rules--cap-gen), [BR-OWN-04](fn-rules--cap-9056fbe1), [BR-OWN-07](fn-rules--cap-9056fbe1), [BR-OWN-105](fn-rules--cap-9056fbe1), [BR-OWN-12](fn-rules--cap-9056fbe1), [BR-OWN-14](fn-rules--cap-9056fbe1), [BR-OWN-15](fn-rules--cap-9056fbe1), [BR-OWN-17](fn-rules--cap-9056fbe1), [BR-OWN-24](fn-rules--cap-9056fbe1), [BR-OWN-44](fn-rules--cap-9056fbe1), [BR-OWN-45](fn-rules--cap-9056fbe1), [BR-OWN-46](fn-rules--cap-9056fbe1), [BR-OWN-85](fn-rules--cap-9056fbe1), [BR-OWN-99](fn-rules--cap-9056fbe1) [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)

## Test Scenarios

- [Test Scenarios: Connected knowledge ingestion and grounded querying](fn-tests--cap-9056fbe1) [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51)

## Traceability

| Item | Code |
|---|---|
| S1 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
| S2 | — [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44) [auth/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L36-L36) [auth/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L35-L35) |
| S3 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| S4 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| S5 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| S6 | `provision_bootstrap_account_in_uow` [auth/public.py:50-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L50-L51) |
| S7 | `provision_default_workspace_in_uow` [workspaces/public.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L147-L148) [workspaces/public.py:149-156](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L149-L156) |
| E1 | `_csrf_signature` [auth/dependencies.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/dependencies.py#L57-L58) |
| E2 | `create_owner` [auth/routes.py:259-260](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L259-L260) |
| E3 | `create_owner` [auth/routes.py:261-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L261-L262) |
| E4 | `create_owner` [auth/routes.py:263-264](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L263-L264) |
| E5 | `create_owner` [auth/routes.py:266-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L266-L267) |
| E6 | `_allow_attempt` [auth/routes.py:168-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L168-L173) |
| E7 | `provision_bootstrap_account_in_uow` [auth/public.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L48-L49) |
| E8 | `create_owner` [auth/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L279-L280) |
| E9 | `SetupPage` [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) |
| E10 | `SetupPage` [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) |
| E11 | `SetupPage` [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) |
| E12 | `SetupPage` [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) |
| E13 | `SetupPage` [setup/page.tsx:42-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L42-L42) |
| E14 | `SetupPage` [setup/page.tsx:82-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L82-L86) |
| E15 | `SetupPage` [setup/page.tsx:101-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L101-L105) |
| E16 | `SetupPage` [setup/page.tsx:122-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L122-L126) |
| UC-OWN-01 | `SetupPage` [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) |
