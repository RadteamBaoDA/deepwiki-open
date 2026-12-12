# UC-AUTH-15: GET /api/v1/settings/onboarding Login session

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUTH-15 | The system reads OnboardingStateRecord. | Signed-in user | GET /api/v1/settings/onboarding | inferred [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) |

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data Owner
  participant d2 as Data OnboardingStateRecord
  a1->>s1: GET /api/v1/settings/onboarding Login s…
  s1->>s1: validates the request
  s1->>s1: checks actor user id, multi workspace e…
  s1->>s1: checks account id, multi workspace enab…
  s1->>d1: reads
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Positive actor and explicit configured…
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 1 more exceptions: see table
```

[settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)

## Preconditions

- Requires account. [settings/onboarding_routes.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L22-L22)

## Main Flow

1. The signed-in user requests their onboarding settings. [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)
2. The request must include a valid session digest. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system checks that the request does not break this rule: Positive actor and explicit configured feature flag are required. [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229)
4. The system verifies account id, multi workspace enabled. [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
5. The system reads Account owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
6. The system checks that the request does not break this rule: Authentication required. [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244)
7. The system reads the onboarding state record for the account. [settings/onboarding.py:33-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L33-L37)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Positive actor and explicit configured feature flag are required" when the acting user ID is not a positive integer or the multi-workspace setting is not a boolean [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229) | Positive actor and explicit configured feature flag are required |  | [BR-GEN-959](fn-rules--cap-gen) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Authentication required" when no active account is found for the session's owner [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244) | Authentication required |  | [BR-GEN-939](fn-rules--cap-gen) |


## Business Rules

[BR-GEN-07](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-939](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-959](fn-rules--cap-gen), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

## Test Scenarios

- [Test Scenarios: Manage account sessions and workspace access](fn-tests--cap-fc749882) [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21)

## Traceability

| Item | Code |
|---|---|
| S1 | — [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) |
| S2 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S3 | `require_preferences_account` [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229) |
| S4 | `get_active_account` [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70) |
| S5 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S6 | `require_preferences_account` [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244) |
| S7 | `read_onboarding_state` [settings/onboarding.py:33-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding.py#L33-L37) |
| E1 | `require_preferences_account` [_settings/common.py:224-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L224-L229) |
| E2 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E5 | `require_preferences_account` [_settings/common.py:243-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L243-L244) |
| UC-AUTH-15 | `read_progress` [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) |
