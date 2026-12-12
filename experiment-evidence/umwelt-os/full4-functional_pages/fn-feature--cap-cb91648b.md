# AI Settings, Integrations and Privacy Configuration

## What It Is For

Preference changes appear as a preview before they are saved, so users can see the effect first. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) Signed-in users can retrieve their current settings at any time. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

```mermaid
flowchart LR
  u1["Retrieve settings preferences"]
  a1("Signed-in user")
  u2["Test a model role connection"]
  a2("User with budget and workspace write ac…")
  u3["Test workflow service connection from d…"]
  a3("User with workspace read and workspace…")
  u4["Update system prompts for a workspace"]
  u5["Use web search editor"]
  u6["Browse OpenRouter model catalog"]
  u7["use preferences save"]
  a4("User with account write access")
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a3 --> u4
  a3 --> u5
  a1 --> u6
  a4 --> u7
```

[settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Who Uses It

- Signed-in user
- User with account write access
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-SET-03 | Retrieve settings preferences | Signed-in user calls GET /api/v1/settings/preferences. | GET /api/v1/settings/preferences | below [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-SET-02 | Test a model role connection | The system recalculates options, remaining. | POST /api/v1/settings/models/{role}/test | [Open](fn-uc--UC-SET-02) [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-SET-05 | Test workflow service connection from draft settings | The system checks that the request does not break this rule: credential_required. | User with workspace read and workspace write access starts "Test workflow service connection from draft settings" on N 8 n settings workspace | below [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) |
| UC-SET-01 | Update system prompts for a workspace | The system validates the request. | User with workspace read and workspace write access starts "Update system prompts for a workspace" on Settings prompts | below [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-SET-07 | Use web search editor | The system checks that the request does not break this rule: credential_required. | User with workspace read and workspace write access starts "Use web search editor" on Web search settings page | below [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) |
| UC-SET-04 | Browse OpenRouter model catalog | The system validates the request. | Signed-in user starts "Browse OpenRouter model catalog" on the screen | below [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-SET-06 | use preferences save | The system validates the request. | User with account write access submits User settings | below [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |

### UC-SET-03: Retrieve settings preferences

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-03 | Signed-in user calls GET /api/v1/settings/preferences. | Signed-in user | GET /api/v1/settings/preferences | confirmed [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |

#### Preconditions

- Requires account. [settings/routes.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L72-L72)

#### Main Flow

1. The signed-in user requests their settings preferences. [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SET-05: Test workflow service connection from draft settings

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-05 | The system checks that the request does not break this rule: credential_required. | User with workspace read and workspace write access | User with workspace read and workspace write access starts "Test workflow service connection from draft settings" on N 8 n settings workspace | inferred [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read and workspace…
  participant u1 as UI N 8 n settings workspace
  participant s1 as System
  a1->>u1: Test workflow service connection from d…
  u1->>s1: Test workflow service connection from d…
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Authentication required
  end
  break credential required
  s1-->>u1: credential required
  end
```

[settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:476-476](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L476-L476) [settings/routes.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L483-L483)

#### Main Flow

1. The workspace user with read and write access chooses Save in the workspace settings to start testing the draft connection. [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)
2. The system checks that the request does not break this rule: Workspace session is unavailable. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that a valid session digest is present. [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system checks that the request does not break this rule: credential_required. [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E4 | Rejected when no API key is available (code credential_required) [settings/routes.py:511-512](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L511-L512) | credential required |  | [BR-SET-21](fn-rules--cap-cb91648b) |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-24](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-21](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483)



### UC-SET-01: Update system prompts for a workspace

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-01 | The system validates the request. | User with workspace read and workspace write access | User with workspace read and workspace write access starts "Update system prompts for a workspace" on Settings prompts | inferred [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read and workspace…
  participant u1 as UI Settings prompts
  participant s1 as System
  a1->>u1: Update system prompts for a workspace
  u1->>s1: Update system prompts for a workspace
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Your session has ended. Sign in again.…
  end
  break Could not load system prompts.
  s1-->>u1: Could not load system prompts.
  end
  Note over s1: 3 more exceptions: see table
```

[settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:384-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L384-L384) [settings/routes.py:393-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L393-L393)

#### Main Flow

1. The user with workspace read and workspace write access chooses 'system prompts workspace' on the Settings prompts screen, or cancels with 'Cancel'. [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)
2. The system checks that the request does not break this rule: Workspace session is unavailable. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system requires a session digest and rejects the request when the digest is missing or malformed. [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required | Your session has ended. Sign in again. / You do not have permission to do that. / This changed elsewhere. Reload and try again.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-GEN-2488](fn-rules--cap-gen) |
| E4 | The system shows 'Could not load system prompts.' when the system prompts cannot be loaded. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103) | Could not load system prompts. |  | — |
| E5 | The system shows 'Could not save system prompts.' when the system prompts cannot be saved. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134) | Could not save system prompts. |  | — |
| E6 | The system shows 'Could not load system prompts.' when the system prompts cannot be loaded on retry. [settings/system-prompts.tsx:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L103-L103) | Could not load system prompts. |  | — |
| E7 | The system shows 'Could not save system prompts.' when the system prompts cannot be saved on retry. [settings/system-prompts.tsx:134-134](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L134-L134) | Could not save system prompts. |  | — |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-02](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87)



### UC-SET-07: Use web search editor

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-07 | The system checks that the request does not break this rule: credential_required. | User with workspace read and workspace write access | User with workspace read and workspace write access starts "Use web search editor" on Web search settings page | inferred [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read and workspace…
  participant u1 as UI Web search settings page
  participant s1 as System
  a1->>u1: Use web search editor
  u1->>s1: Use web search editor
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break rejected
  s1-->>u1: Workspace session is unavailable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Authentication required
  end
  break credential required
  s1-->>u1: credential required
  end
  Note over s1: 9 more exceptions: see table
```

[settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)

#### Preconditions

- Requires workspace read, workspace write. [settings/routes.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L408-L408) [settings/routes.py:417-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L417-L417)

#### Main Flow

1. A user with workspace read and workspace write access opens the web search settings page and starts the use web search editor. [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)
2. The system checks that the request does not break this rule: Workspace session is unavailable. [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system requires a session digest before continuing. [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
5. The system checks that the request does not break this rule: credential_required. [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Workspace session is unavailable" when no workspace session is present [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) | Workspace session is unavailable |  | [BR-AUTH-24](fn-rules--cap-fc749882) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E4 | Rejected when the endpoint is missing, or the provider is not searxng and no key is supplied (code credential_required) [settings/routes.py:458-459](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L458-L459) | credential required |  | [BR-SET-12](fn-rules--cap-cb91648b) |
| E5 | Rejected with "Web search endpoint is invalid" when the endpoint's scheme is not allowed (only 'https', or 'http' when HTTP is allowed), or the endpoint has no host, or the endpoint carries user information [model_gateway/transport.py:246-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L246-L251) | Web search endpoint is invalid |  | [BR-OTH-227](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Web search endpoint is invalid" (condition: ipaddress.ip_address(host) raises ValueError) [model_gateway/transport.py:253-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L253-L257) | Web search endpoint is invalid |  | [BR-OTH-95](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Web search endpoint host is not allowed by deployment policy" when the origin's host, with the port included unless it is the default for the scheme, is not in the deployment's allowed hosts [model_gateway/transport.py:262-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/transport.py#L262-L265) | Web search endpoint host is not allowed by deployment policy |  | [BR-OTH-48](fn-rules--cap-d0941e68) |
| E8 | Rejected when the normalized query is empty (code empty_query) [chat/web_search.py:106-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L106-L107) | web search error |  | [BR-SET-23](fn-rules--cap-cb91648b) |
| E9 | Rejected when the normalized web search query is longer than the allowed maximum number of characters (code query_too_long) [chat/web_search.py:108-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L108-L109) | web search error |  | [BR-SET-17](fn-rules--cap-cb91648b) |
| E10 | Rejected when the provider is not one of tavily, brave, searxng or omniroute, or the API key contains characters that are not printable ASCII [chat/web_search.py:361-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L361-L364) | web search error |  | [BR-SET-25](fn-rules--cap-cb91648b) |
| E11 | Rejected when the provider response is not successful [chat/web_search.py:326-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L326-L327) | web search error |  | [BR-SET-24](fn-rules--cap-cb91648b) |
| E12 | Rejected when the response media type is not JSON (code provider_error) [chat/web_search.py:329-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L329-L332) | web search error |  | [BR-SET-19](fn-rules--cap-cb91648b) |
| E13 | Rejected when the web search response body is larger than the allowed maximum response size (code provider_error) [chat/web_search.py:336-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/web_search.py#L336-L337) | web search error | Response too large  [en-us/webSearch.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/webSearch.json#L1-L1) | [BR-SET-16](fn-rules--cap-cb91648b) |


#### Business Rules

[BR-AUTH-24](fn-rules--cap-fc749882), [BR-GEN-24](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OTH-227](fn-rules--cap-d0941e68), [BR-OTH-48](fn-rules--cap-d0941e68), [BR-OTH-95](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-03](fn-rules--cap-cb91648b), [BR-SET-12](fn-rules--cap-cb91648b), [BR-SET-16](fn-rules--cap-cb91648b), [BR-SET-17](fn-rules--cap-cb91648b), [BR-SET-19](fn-rules--cap-cb91648b), [BR-SET-23](fn-rules--cap-cb91648b), [BR-SET-24](fn-rules--cap-cb91648b), [BR-SET-25](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [app-shell/workspace-session.ts:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/workspace-session.ts#L20-L20) [settings/schemas.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L239-L239)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272)



### UC-SET-04: Browse OpenRouter model catalog

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-04 | The system validates the request. | Signed-in user | Signed-in user starts "Browse OpenRouter model catalog" on the screen | inferred [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |

> Note: flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  a1->>s1: Browse OpenRouter model catalog
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1->>s1: checks key
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break credential required
  s1-->>a1: credential required
  end
  break network denied
  s1-->>a1: network denied
  end
  break rejected
  s1-->>a1: Authentication required
  end
  Note over s1: 3 more exceptions: see table
```

[settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Main Flow

1. A signed-in user starts browsing the OpenRouter model catalog. [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system reviews the browse request and its filters, offset and limit before going further. [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345)
4. The system checks that an OpenRouter credential is available and rejects the request if none is. [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864)
5. The system checks that a model gateway address is configured and denies the request if network access is not allowed. [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867)
6. The system requires a session digest before it sends the request to the provider. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when no API key is available (code credential_required) [settings/routes.py:863-864](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L863-L864) | credential required |  | [BR-SET-21](fn-rules--cap-cb91648b) |
| E3 | Rejected when the gateway base URL is missing (code network_denied) [settings/routes.py:866-867](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L866-L867) | network denied |  | [BR-SET-11](fn-rules--cap-cb91648b) |
| E4 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E5 | Rejected with "Model gateway is not configured" when the base URL is missing or no API key is provided [model_gateway/client.py:1029-1030](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1029-L1030) | Model gateway is not configured |  | [BR-OTH-282](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E7 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OTH-282](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-01](fn-rules--cap-cb91648b), [BR-SET-05](fn-rules--cap-cb91648b), [BR-SET-11](fn-rules--cap-cb91648b), [BR-SET-20](fn-rules--cap-cb91648b), [BR-SET-21](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794)


> Coverage: the analysed code path for this use case is incomplete.


### UC-SET-06: use preferences save

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-06 | The system validates the request. | User with account write access | User with account write access submits User settings | inferred [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |

```mermaid
sequenceDiagram
  participant a1 as User with account write access
  participant u1 as UI User settings
  participant s1 as System
  a1->>u1: use preferences save
  u1->>s1: use preferences save
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Authentication required
  end
```

[account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)

#### Preconditions

- Requires account write. [settings/routes.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L86-L86)

#### Main Flow

1. The User with account write access submits the use preferences save action from the User settings screen. [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The request is checked for control characters, names over 80 characters, a valid IANA timezone (otherwise "Timezone must be a valid IANA timezone"), and a session digest (otherwise "A session digest is required"). [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [settings/schemas.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L35-L35)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-143](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-637](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OWN-07](fn-rules--cap-9056fbe1), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [settings/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L41-L41) [auth/schemas.py:38-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L38-L44)

#### Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408)



## Screens

| Screen | Route |
|---|---|
| N 8 n settings workspace [settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) | — |
| User settings [account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) | — |
| Web search settings page [web-search/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/web-search/page.tsx#L5-L5) | — |
| Settings prompts [prompts/page.tsx:5-5](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28workspace%29/settings/prompts/page.tsx#L5-L5) | — |

### N 8 n settings workspace

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>N 8 n settings workspace</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Connection to Umwelt-OS</div><div style="font-weight:700;margin:4px 0">Running on n8n</div><div style="font-weight:700;margin:4px 0">Workflows</div><div style="font-size:12px;opacity:.7">Changing or removing the webhook token means setting up your existing workflows again; until then they keep using the old token.</div><div style="font-size:12px;opacity:.7">Your sources collect through workflows that run on n8n. Check how each one is doing and set up the server below.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Enable n8n integration</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Service URL</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">API key</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Webhook token</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Collect now</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Deactivate</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Test connection</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Copy</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="font-size:11px;opacity:.7">+2 more</span></div></div></div>

[settings/n8n-settings.tsx:555-555](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L555-L555) [settings/n8n-settings.tsx:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L202-L202)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Enable n8n integration | checkbox | — | — |
| Service URL | text | — | — |
| API key | text | — | — |
| Webhook token | text | — | — |
| Collect now | button (primary) | — | UC-CON2-17 |
| Deactivate | button | — | UC-CON2-06 |
| Test connection | button | `test.isPending` | — |
| Copy | button | — | — |
| Retry | button | — | — |
| Cancel | button | `disabled={saving \|\| !dirty}` | — |
| Save | button | `disabled={saving \|\| !dirty}` | — |
| Test workflow service connection from draft settings | button | — | UC-SET-05 |

### User settings

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>User settings</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Changes are previewed until saved.</div><div style="font-size:12px;opacity:.7">Used in your dashboard greeting. Leave empty to hide it.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:50%"></span><span>Theme</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Time zone *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div><div style="font-size:11px;opacity:.7">Timezone must be a valid IANA timezone</div><div style="font-size:11px;opacity:.7">Time zone must be at least 1 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Display name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Reject control characters or names over 80 characters</div><div style="font-size:11px;opacity:.7">Your name (optional) must be at most 200 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Language</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">use preferences save</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Discard draft and reload</span></div></div></div>

[account/preferences-dialog.tsx:88-104](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L88-L104) [account/preferences-dialog.tsx:168-196](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L168-L196)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Theme | radio | — | — |
| Time zone * | select | BR-GEN-635, BR-GEN-637 | — |
| Display name | text | BR-GEN-143, BR-OWN-07 | — |
| Language | select | — | — |
| use preferences save | button (primary) | — | UC-SET-06 |
| Cancel | button | `not save.isPending` | — |
| Retry | button | `not (reloadPending \|\| retrying)` | — |
| Discard draft and reload | button | — | — |

## Rules

The business rules of this feature are listed in [Business Rules: AI Settings, Integrations and Privacy Configuration](fn-rules--cap-cb91648b): 26 validation, 2 calculation [settings/schemas.py:345-345](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L345-L345) [settings/schemas.py:157-157](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L157-L157).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-13 | Which business capability do the labels of cap-cb91648b describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-SET-03 | `read_owner_preferences` [settings/routes.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L70-L71) |
| UC-SET-02 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| UC-SET-05 | `useN8nDraft` [settings/n8n-settings.tsx:448-448](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L448-L448) [settings/n8n-settings.tsx:482-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L482-L483) [settings/n8n-settings.tsx:461-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/n8n-settings.tsx#L461-L462) |
| UC-SET-01 | `SystemPromptsWorkspace` [settings/system-prompts.tsx:83-83](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L83-L83) [settings/system-prompts.tsx:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/system-prompts.tsx#L86-L87) |
| UC-SET-07 | `useWebSearchEditor` [settings/web-search-settings.tsx:233-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L233-L233) [settings/web-search-settings.tsx:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L271-L272) [settings/web-search-settings.tsx:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L247-L248) |
| UC-SET-04 | `useAiDiscovery.browseOpenRouter` [settings/ai-settings.tsx:793-794](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L793-L794) |
| UC-SET-06 | `usePreferencesSave` [account/preferences-dialog.tsx:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/preferences-dialog.tsx#L408-L408) |
