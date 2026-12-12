# Manage AI model providers and privacy settings

## What It Is For

Owners use the AI settings screen to configure AI providers, models, and embeddings for their workspace. For now, only the request timeout can be set, because token and spend budgets are not yet available. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556)

```mermaid
flowchart LR
  u1["Request search reindex"]
  a1("User with workspace write access")
  u2["Start AI model discovery"]
  a2("Signed-in user")
  u3["Test AI model"]
  a3("User with budget and workspace write ac…")
  u4["Test AI model actions"]
  u5["Cancel changes"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a3 --> u4
  a1 --> u5
```

[settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

## Who Uses It

- owner_admin_viewer_role
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-MODE-01 | Request search reindex |  | User with workspace write access starts "Request search reindex" on Budgets & timeouts | below [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MODE-02 | Start AI model discovery | The system validates the request. | Signed-in user starts "Start AI model discovery" on Budgets & timeouts | below [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MODE-04 | Test AI model | Verify that a configured AI model responds correctly for its capability before it is relied on. | User with budget and workspace write access starts "Test AI model" on Budgets & timeouts | below [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) |
| UC-MODE-03 | Test AI model actions |  | User with budget and workspace write access starts "Test AI model actions" on Budgets & timeouts | below [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MODE-05 | Cancel changes | The system checks that the request does not break this rule: Test result could not be stored. | User with workspace write access chooses "Cancel changes" on Budgets & timeouts | below [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |

### UC-MODE-01: Request search reindex

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MODE-01 | Start a search reindex for the workspace so that its search index is rebuilt against the current embedding configuration. | User with workspace write access | User with workspace write access starts "Request search reindex" on Budgets & timeouts | inferred [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Budgets timeouts
  participant s1 as System
  a1->>u1: Request search reindex
  u1->>s1: Request search reindex
  s1->>s1: checks authority
  s1->>s1: checks generation
  s1->>s1: checks generation
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Configure and permit a remote embedding…
  end
  break rejected
  s1-->>u1: An index generation for another gateway…
  end
  break rejected
  s1-->>u1: Index generation is not available
  end
```

[settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)

#### Preconditions

- Requires workspace write. [search/routes.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L218-L218)

#### Main Flow

1. A user with workspace write access starts a search reindex request from the Budgets & timeouts screen. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
2. The system checks that a remote embedding model has been configured and permitted, and refuses the request if it has not. [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
3. The system checks that the request does not break this rule: An index generation for another gateway is still running. [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
4. The system checks that an index generation is available and refuses the request if none can be created. [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Configure and permit a remote embedding model first" [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) | Configure and permit a remote embedding model first |  | [BR-MODE-06](fn-rules--cap-993b77b9) |
| E3 | Rejected with "An index generation for another gateway is still running" (condition: ValueError raised while creating index generation) [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241) | An index generation for another gateway is still running |  | [BR-MODE-15](fn-rules--cap-993b77b9) |
| E4 | Rejected with "Index generation is not available" when the index generation is missing [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243) | Index generation is not available |  | [BR-MODE-10](fn-rules--cap-993b77b9) |


#### Business Rules

[BR-MODE-06](fn-rules--cap-993b77b9), [BR-MODE-09](fn-rules--cap-993b77b9), [BR-MODE-10](fn-rules--cap-993b77b9), [BR-MODE-15](fn-rules--cap-993b77b9), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56)

#### Test Scenarios

- [Test Scenarios: Manage AI model providers and privacy settings](fn-tests--cap-993b77b9) [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)



### UC-MODE-02: Start AI model discovery

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MODE-02 | The system validates the request. | Signed-in user | Signed-in user starts "Start AI model discovery" on Budgets & timeouts | inferred [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |

> Note: flow may be incomplete [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant u1 as UI Budgets timeouts
  participant s1 as System
  a1->>u1: Start AI model discovery
  u1->>s1: Start AI model discovery
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks credential, local
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Your session has ended. Sign in again.
  end
  break rejected
  s1-->>u1: Your session has ended. Sign in again.…
  end
  break rejected
  s1-->>u1: Model gateway is not configured
  end
  Note over s1: 1 more exceptions: see table
```

[settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

#### Main Flow

1. A signed-in user starts AI discovery from the Budgets & timeouts screen. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that a gateway credential is provided or that a local destination is available, and rejects the request if neither exists. [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
5. The system requires a valid session digest before it admits the short session. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Configure a gateway credential first" when there is no credential and no local provider available [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) | Configure a gateway credential first | Your session has ended. Sign in again.  [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-MODE-11](fn-rules--cap-993b77b9) |
| E3 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required | Your session has ended. Sign in again. / You do not have permission to do that. / This changed elsewhere. Reload and try again.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-GEN-2488](fn-rules--cap-gen) |
| E4 | Rejected with "Model gateway is not configured" when the base URL is missing, or neither an API key is provided nor the destination identifier starts with "local:" [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993) | Model gateway is not configured |  | [BR-MODE-14](fn-rules--cap-993b77b9) |
| E5 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |


#### Business Rules

[BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-MODE-11](fn-rules--cap-993b77b9), [BR-MODE-14](fn-rules--cap-993b77b9), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Test Scenarios

- [Test Scenarios: Manage AI model providers and privacy settings](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-04: Test AI model

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MODE-04 | Verify that a configured AI model responds correctly for its capability before it is relied on. | User with budget and workspace write access | User with budget and workspace write access starts "Test AI model" on Budgets & timeouts | inferred [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) |

> Note: flow may be incomplete [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

```mermaid
sequenceDiagram
  participant a1 as User with budget and workspace write ac…
  participant u1 as UI Budgets timeouts
  participant s1 as System
  participant x1 as POST /api/v1/settings/models/background…
  a1->>u1: Test AI model
  u1->>s1: Test AI model
  s1->>s1: checks
  s1->>x1: POST /api/v1/settings/models/background…
  s1-->>u1: result
  break rejected
  s1-->>u1: untestable
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Enter the draft gateway credential to p…
  end
  break rejected
  s1-->>u1: Authentication required
  end
  Note over s1: 14 more exceptions: see table
```

[settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131) [model_gateway/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L454-L454)

#### Main Flow

1. A user with budget and workspace write access starts the use AI model test action from the Budgets & timeouts screen. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
2. The system checks that the model can be tested, that a draft gateway credential is entered, and that a session digest is required. [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238)
3. The system sends test requests to the model provider's background and chat test services. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)
4. The system calculates the remaining options for the model test. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "untestable" when no test role is defined for the model type [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) | untestable |  | [BR-MODE-05](fn-rules--cap-993b77b9) |
| E2 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | Rejected with "Enter the draft gateway credential to probe" when there is no credential and no local provider available [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) | Enter the draft gateway credential to probe |  | [BR-MODE-12](fn-rules--cap-993b77b9) |
| E4 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E5 | Rejected with "Probe denied by privacy policy" when the probe is for embeddings or reranking and the privacy policy does not allow embeddings [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) | Probe denied by privacy policy |  | [BR-MODE-07](fn-rules--cap-993b77b9) |
| E6 | Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking and the privacy policy does not allow reasoning [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) | Probe denied by privacy policy |  | [BR-MODE-08](fn-rules--cap-993b77b9) |
| E7 | Rejected when the call is not a probe and no per-call fence is provided (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803) | value error |  | [BR-OTH-206](fn-rules--cap-d0941e68) |
| E8 | Rejected with "Model request denied by privacy policy" when the privacy policy does not match or the model request is not allowed by the privacy policy [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)  | 403: Probe denied by privacy policy |  | [BR-OTH-211](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Model gateway is not configured" when the base URL is missing or the model mapping is missing [model_gateway/client.py:808-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L808-L809) | Model gateway is not configured |  | [BR-OTH-281](fn-rules--cap-d0941e68) |
| E10 | Rejected with "{self.protocol.display_name} does not offer {capability}" when the model protocol does not support the requested path [model_gateway/client.py:810-812](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L810-L812) | {self.protocol.display_name} does not offer {capability} |  | [BR-OTH-215](fn-rules--cap-d0941e68) |
| E11 | Rejected with "Tool calling is recorded as unsupported for this model" when the call is not a probe, requests tool calling, and tool calling is recorded as unsupported for this model [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) | Tool calling is recorded as unsupported for this model |  | [BR-OTH-207](fn-rules--cap-d0941e68) |
| E12 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Test result could not be stored" when the stored test result cannot be found after it is saved [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) | Test result could not be stored |  | [BR-MODE-13](fn-rules--cap-993b77b9) |
| E17 | Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) | model gateway error |  | [BR-SET-15](fn-rules--cap-cb91648b) |
| E18 | Rejected when the reduced-dimension embedding probe fails to prove the embeddings capability or returns an embedding whose length differs from the index dimension limit (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347) | model gateway error |  | [BR-SET-07](fn-rules--cap-cb91648b) |


#### Postconditions

- The system sends test requests to the model provider's background and chat test services. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Business Rules

[BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-393](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-MODE-01](fn-rules--cap-993b77b9), [BR-MODE-02](fn-rules--cap-993b77b9), [BR-MODE-03](fn-rules--cap-993b77b9), [BR-MODE-04](fn-rules--cap-993b77b9), [BR-MODE-05](fn-rules--cap-993b77b9), [BR-MODE-07](fn-rules--cap-993b77b9), [BR-MODE-08](fn-rules--cap-993b77b9), [BR-MODE-12](fn-rules--cap-993b77b9), [BR-MODE-13](fn-rules--cap-993b77b9), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-206](fn-rules--cap-d0941e68), [BR-OTH-207](fn-rules--cap-d0941e68), [BR-OTH-211](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-215](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-281](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-07](fn-rules--cap-cb91648b), [BR-SET-15](fn-rules--cap-cb91648b), [BR-SET-28](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)

#### Test Scenarios

- [Test Scenarios: Manage AI model providers and privacy settings](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-03: Test AI model actions

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MODE-03 | Verify that configured AI models respond and report their capabilities while respecting the workspace privacy policy. | User with budget and workspace write access | User with budget and workspace write access starts "Test AI model actions" on Budgets & timeouts | inferred [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |

> Note: flow may be incomplete [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

```mermaid
sequenceDiagram
  participant a1 as User with budget and workspace write ac…
  participant u1 as UI Budgets timeouts
  participant s1 as System
  participant x1 as POST /api/v1/settings/models/embedding/…
  participant x2 as POST /api/v1/settings/models/background…
  a1->>u1: Test AI model actions
  u1->>s1: Test AI model actions
  s1->>s1: checks
  s1->>x1: POST /api/v1/settings/models/embedding/…
  s1->>x2: POST /api/v1/settings/models/background…
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Your session has ended. Sign in again.
  end
  break rejected
  s1-->>u1: Your session has ended. Sign in again.…
  end
  break rejected
  s1-->>u1: Model gateway is not configured
  end
  Note over s1: 16 more exceptions: see table
```

[settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

#### Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131) [model_gateway/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L454-L454)

#### Main Flow

1. A user with budget and workspace write access starts the use AI model actions command from the Budgets & timeouts screen. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
2. The system checks that the request does not break this rule: A session digest is required; Enter the draft gateway credential to probe; Probe denied by privacy policy. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system sends an embedding model test to the AI settings service and records the returned capability result. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
4. The system calculates the remaining options for the model test. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
5. The system sends background and chat model tests and records their results. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Configure a gateway credential first" when there is no credential and no local provider available [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) | Configure a gateway credential first | Your session has ended. Sign in again.  [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-MODE-11](fn-rules--cap-993b77b9) |
| E3 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required | Your session has ended. Sign in again. / You do not have permission to do that. / This changed elsewhere. Reload and try again.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-GEN-2488](fn-rules--cap-gen) |
| E4 | Rejected with "Model gateway is not configured" when the base URL is missing, or neither an API key is provided nor the destination identifier starts with "local:" [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993) | Model gateway is not configured |  | [BR-MODE-14](fn-rules--cap-993b77b9) |
| E5 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E6 | Rejected with "Enter the draft gateway credential to probe" when there is no credential and no local provider available [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) | Enter the draft gateway credential to probe | Your session has ended. Sign in again.  [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-MODE-12](fn-rules--cap-993b77b9) |
| E7 | Rejected with "Probe denied by privacy policy" when the probe is for embeddings or reranking and the privacy policy does not allow embeddings [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) | Probe denied by privacy policy | You do not have permission to do that. / This changed elsewhere. Reload and try again. / The service is unavailable. Try again shortly.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-MODE-07](fn-rules--cap-993b77b9) |
| E8 | Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking and the privacy policy does not allow reasoning [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) | Probe denied by privacy policy | You do not have permission to do that. / This changed elsewhere. Reload and try again. / The service is unavailable. Try again shortly.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-MODE-08](fn-rules--cap-993b77b9) |
| E9 | Rejected when the call is not a probe and no per-call fence is provided (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803) | value error |  | [BR-OTH-206](fn-rules--cap-d0941e68) |
| E10 | Rejected with "Model request denied by privacy policy" when the privacy policy does not match or the model request is not allowed by the privacy policy [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)  | 403: Probe denied by privacy policy | You do not have permission to do that. / This changed elsewhere. Reload and try again. / The service is unavailable. Try again shortly.    [en-us/common.json:1-1](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/common.json#L1-L1) | [BR-OTH-211](fn-rules--cap-d0941e68) |
| E11 | Rejected with "Model gateway is not configured" when the base URL is missing or the model mapping is missing [model_gateway/client.py:808-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L808-L809) | Model gateway is not configured |  | [BR-OTH-281](fn-rules--cap-d0941e68) |
| E12 | Rejected with "{self.protocol.display_name} does not offer {capability}" when the model protocol does not support the requested path [model_gateway/client.py:810-812](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L810-L812) | {self.protocol.display_name} does not offer {capability} |  | [BR-OTH-215](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Tool calling is recorded as unsupported for this model" when the call is not a probe, requests tool calling, and tool calling is recorded as unsupported for this model [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) | Tool calling is recorded as unsupported for this model |  | [BR-OTH-207](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E17 | Rejected with "untestable" when no test role is defined for the model type [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) | untestable |  | [BR-MODE-05](fn-rules--cap-993b77b9) |
| E18 | Rejected with "Test result could not be stored" when the stored test result cannot be found after it is saved [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) | Test result could not be stored |  | [BR-MODE-13](fn-rules--cap-993b77b9) |
| E19 | Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) | model gateway error |  | [BR-SET-15](fn-rules--cap-cb91648b) |
| E20 | Rejected when the reduced-dimension embedding probe fails to prove the embeddings capability or returns an embedding whose length differs from the index dimension limit (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347) | model gateway error |  | [BR-SET-07](fn-rules--cap-cb91648b) |


#### Postconditions

- The system sends an embedding model test to the AI settings service and records the returned capability result. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- The system sends background and chat model tests and records their results. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Business Rules

[BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-393](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-MODE-01](fn-rules--cap-993b77b9), [BR-MODE-02](fn-rules--cap-993b77b9), [BR-MODE-03](fn-rules--cap-993b77b9), [BR-MODE-04](fn-rules--cap-993b77b9), [BR-MODE-05](fn-rules--cap-993b77b9), [BR-MODE-07](fn-rules--cap-993b77b9), [BR-MODE-08](fn-rules--cap-993b77b9), [BR-MODE-11](fn-rules--cap-993b77b9), [BR-MODE-12](fn-rules--cap-993b77b9), [BR-MODE-13](fn-rules--cap-993b77b9), [BR-MODE-14](fn-rules--cap-993b77b9), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-206](fn-rules--cap-d0941e68), [BR-OTH-207](fn-rules--cap-d0941e68), [BR-OTH-211](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-215](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-281](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-SET-07](fn-rules--cap-cb91648b), [BR-SET-15](fn-rules--cap-cb91648b), [BR-SET-28](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)

#### Test Scenarios

- [Test Scenarios: Manage AI model providers and privacy settings](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-05: Cancel changes

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MODE-05 | The system checks that the request does not break this rule: Test result could not be stored. | User with workspace write access | User with workspace write access chooses "Cancel changes" on Budgets & timeouts | inferred [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Budgets timeouts
  participant s1 as System
  a1->>u1: Cancel changes
  u1->>s1: Cancel changes
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Test result could not be stored
  end
```

[settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)

#### Preconditions

- Requires workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131)

#### Main Flow

1. User with workspace write access opens Budgets & timeouts and chooses "Cancel changes". [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
5. The system checks whether the test result was stored, and rejects the request with the message "Test result could not be stored" if no row was saved. [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Test result could not be stored" when the stored test result cannot be found after it is saved [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) | Test result could not be stored |  | [BR-MODE-13](fn-rules--cap-993b77b9) |


#### Business Rules

[BR-GEN-393](fn-rules--cap-gen), [BR-MODE-01](fn-rules--cap-993b77b9), [BR-MODE-02](fn-rules--cap-993b77b9), [BR-MODE-03](fn-rules--cap-993b77b9), [BR-MODE-13](fn-rules--cap-993b77b9), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)

#### Test Scenarios

- [Test Scenarios: Manage AI model providers and privacy settings](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)



## Screens

| Screen | Route |
|---|---|
| Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226) | — |

### Budgets & timeouts

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Budgets &amp; timeouts</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">An embedding model turns your notes, documents and messages into vectors so Search, the command palette and chat retrieval can match by meaning, not only by exact words. Without it, only keyword (lexical) search runs.</div><div style="font-size:12px;opacity:.7">Keyword search still works.</div><div style="font-size:12px;opacity:.7">Token and spend budgets are not available yet. Only the request timeout can be set.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Request timeout (seconds)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div><div style="font-size:11px;opacity:.7">Request timeout (seconds) has a value limit</div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Allow remote reasoning</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Allow remote embeddings</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Allow widgets to load public images and map tiles (Wikipedia/Wikimedia Commons, USGS) through the Umwelt-OS proxy</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Cancel changes</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Test</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Use AI settings state for model test results</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Request search reindex</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Start AI model discovery</span><span style="font-size:11px;opacity:.7">+2 more</span></div></div></div>

[settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226) [settings/ai-settings.tsx:417-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L417-L427)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Request timeout (seconds) | number | BR-MOD-05 | — |
| Allow remote reasoning | checkbox | — | — |
| Allow remote embeddings | checkbox | — | — |
| Allow widgets to load public images and map tiles (Wikipedia/Wikimedia Commons, USGS) through the Umwelt-OS proxy | checkbox | — | — |
| Cancel changes | button (primary) | `save.isPending \|\| !dirty` | UC-MODE-05 |
| Retry | button | — | — |
| Test | button | `save.isPending \|\| dirty \|\| embeddingProbe.isPending` | — |
| Use AI settings state for model test results | button | — | UC-MOD-08 |
| Request search reindex | button | — | UC-MODE-01 |
| Start AI model discovery | button | — | UC-MODE-02 |
| Test AI model | button | — | UC-MODE-04 |
| Test AI model actions | button | — | UC-MODE-03 |

## Data

- ModelTestResultRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Manage AI model providers and privacy settings](fn-rules--cap-993b77b9): 15 validation [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90).

## Traceability

| Use case | Code |
|---|---|
| UC-MODE-01 | `requestSearchReindex` [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MODE-02 | `useAiDiscovery` [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MODE-04 | `useAiModelTest` [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L851-L851) |
| UC-MODE-03 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MODE-05 | `useAiModelTest.finishTest` [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |
