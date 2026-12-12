# Configure AI providers and models

## What It Is For

The feature lets owners set up AI providers and embedding models, test models, and request a search reindex from AI settings. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) Its main purpose is to make sure AI features are reliable and within privacy rules before anyone depends on them. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) Any signed-in user can check whether an AI model responds correctly before relying on it. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) Owners can run AI discovery from the Budgets & timeouts screen, but only when the workspace, the gateway configuration, and the sign-in session are all valid. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) Only the request timeout can be changed in this area, because token and spend budgets are not available. [settings/ai-settings.tsx:542-542](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L542-L542) [settings/ai-settings.tsx:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L556-L556) Unsaved edits on the Budgets & timeouts screen can be discarded, so the previously saved values stay in effect. [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) A search reindex starts for the workspace only after the remote embedding model and index generation checks pass. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) A reindex request is refused if no remote embedding model is configured and permitted. [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229) A model with no matching test slot for its type is rejected as untestable. [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) A model test for embeddings or reranking is denied when the privacy policy does not allow embeddings. [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) A model test for other capabilities is denied when the privacy policy does not allow reasoning. [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) Provider identifiers must be between 1 and 64 characters long, and model names must be at least one character long. [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) The number of requested embedding dimensions has an upper limit. [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-MODE-01 | Request search reindex | command | Any authenticated user [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MODE-02 | Use AI discovery | command | Any authenticated user [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MODE-04 | Test AI model | command | Any authenticated user [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) |
| UC-MODE-03 | Use AI model actions | command | Any authenticated user [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MODE-05 | Cancel changes | command | Any authenticated user [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |

### UC-MODE-01: Request search reindex

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODE-01 [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Goal: Start a search reindex for the workspace once the remote embedding model and index generation checks pass. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Actors: Any authenticated user [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Trigger: Any authenticated user starts "Request search reindex" on Budgets & timeouts [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
- Confidence: inferred [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)

#### Preconditions

- Requires workspace write. [search/routes.py:218-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L218-L218)

#### Main Flow

1. Any authenticated user starts a search reindex request from the Budgets & timeouts screen. [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)
2. The system checks that the workspace is permitted to use a remote embedding model, and rejects the request with the message "Configure and permit a remote embedding model first" if it is not. [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
3. The system checks that the request does not break this rule: An index generation for another gateway is still running. [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
4. The system checks whether an index generation is available for the reindex. [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Configure and permit a remote embedding model first". [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
- If the condition is not met, the system shows "An index generation for another gateway is still running". [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
- If the condition is not met, the system shows "Index generation is not available". [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)

#### Business Rules

- BR-MODE-06: Rejected with "Configure and permit a remote embedding model first" when the indexing authority is not permitted because no remote embedding model is configured and permitted [search/routes.py:226-229](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L226-L229)
- BR-MODE-09: The condition of this rule could not be worded in business terms. [settings/embedding-dimensions.tsx:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L56-L56)
- BR-MODE-10: Rejected with "Index generation is not available" when the index generation is not available [search/routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L242-L243)
- BR-MODE-15: Rejected with "An index generation for another gateway is still running" (condition: ValueError raised while creating index generation) [search/routes.py:238-241](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L238-L241)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI providers and models](fn-tests--cap-993b77b9) [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54)



### UC-MODE-02: Use AI discovery

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODE-02 [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Goal: Let an authenticated user run AI discovery from the Budgets & timeouts screen only when the workspace, gateway configuration, and session are valid. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Actors: Any authenticated user [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Trigger: Any authenticated user starts "Use AI discovery" on Budgets & timeouts [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
- Confidence: inferred [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

> Note: flow may be incomplete [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

#### Main Flow

1. Any authenticated user starts use AI discovery from the Budgets & timeouts screen. [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that a gateway credential is available or that a local destination is used, and requires the user to Configure a gateway credential first when neither is present. [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
5. The system checks that a session digest is present and valid before the discovery request proceeds. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- The system rejects the request with "Configure a gateway credential first" when no gateway credential is set and no local destination is used. [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- The system stops with "Model gateway is not configured" when the gateway base address is missing or neither an API key nor a local destination is set. [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993)
- Internal checks: BR-OTH-59 [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MODE-11: Rejected with "Configure a gateway credential first" when no credential is present and the provider is not local [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- BR-MODE-14: Rejected with "Model gateway is not configured" when the base URL is missing or the request has neither an API key nor a destination ID starting with 'local:' [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI providers and models](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-04: Test AI model

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODE-04 [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Goal: Allow any authenticated user to check whether an AI model responds correctly before relying on it. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Actors: Any authenticated user [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Trigger: Any authenticated user starts "Test AI model" on Budgets & timeouts [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
- Confidence: inferred [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

> Note: flow may be incomplete [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131) [model_gateway/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L454-L454)

#### Main Flow

1. Any authenticated user starts the AI model test from the Budgets & timeouts screen. [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)
2. The system checks whether the model can be tested, requires the draft gateway credential to probe, requires a session digest, and checks the privacy policy for the probe. [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825) [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238)
3. The system sends the test probe to the background and chat AI model test services. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)
4. The system calculates the remaining options for the model test. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)

#### Alternative and Exception Flows

- The test stops with the outcome untestable when no test slot exists for the model type. [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- The test stops with the message "Enter the draft gateway credential to probe" when there is neither a credential nor a local endpoint. [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- If the condition is not met, the system shows "max_tokens must be between 1 and 8192". [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- The system returns an error with the message "Test result could not be stored" when the test result cannot be saved. [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- The test fails with a model gateway error when the model returns a different number of dimensions than requested and the provider ignored the dimensions request. (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- The test fails with a model gateway error when the model returns more dimensions than the index limit and the reduced-dimension probe does not return the index limit size. (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- Internal checks: BR-OTH-116, BR-OTH-132, BR-OTH-155, BR-OTH-156, BR-OTH-158, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-220, BR-OTH-226, BR-OTH-59, BR-OWN-105, BR-OWN-61 [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23) [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)

#### Postconditions

- The system sends the test probe to the background and chat AI model test services. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-393: Viz router model must be at most 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MODE-01: Model must be at least 1 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-MODE-02: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-03: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-04: Requested dimensions has a value limit [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)
- BR-MODE-05: Rejected with "untestable" when no slot is found for the model's type [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- BR-MODE-07: Rejected with "Probe denied by privacy policy" when the probe capability is embeddings or reranking and the privacy policy does not allow embeddings [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- BR-MODE-08: Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking and the privacy policy does not allow reasoning [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- BR-MODE-12: Rejected with "Enter the draft gateway credential to probe" when no credential is present and the provider is not local [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- BR-MODE-13: Rejected with "Test result could not be stored" [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-118: Rejected with "max_tokens must be between 1 and 8192" when the optional completion token cap is set and falls outside the range 1 to 8192 [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-155: Rejected when the call is not a probe and no per-call before-send fence is provided (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- BR-OTH-156: Rejected with "Tool calling is recorded as unsupported for this model" when the call is not a probe, the capability is tools, and tool calling is already recorded as unsupported for this model [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- BR-OTH-158: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-19: Max_tokens must be between 1 and 8192 [model_gateway/client.py:1105-1106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1105-L1106) [model_gateway/client.py:1498-1499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1498-L1499)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-38: Temperature must be between 0 and 2 [model_gateway/client.py:1107-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1107-L1108) [model_gateway/client.py:1500-1501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1500-L1501)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-07: Rejected when the embeddings capability is not proved for the reduced response, or its embedding length differs from the maximum index dimensions (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- BR-SET-15: Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- BR-SET-26: The rule covers the use AI model test and use AI model actions operations. [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI providers and models](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-03: Use AI model actions

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODE-03 [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Goal: An authenticated user checks that configured AI models respond correctly and within privacy policy before they are relied on. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Actors: Any authenticated user [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Trigger: Any authenticated user starts "Use AI model actions" on Budgets & timeouts [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Confidence: inferred [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

> Note: flow may be incomplete [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

#### Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131) [model_gateway/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L454-L454)

#### Main Flow

1. Any authenticated user starts the use AI model actions task from the Budgets & timeouts screen. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
2. The system checks that the request does not break this rule: A session digest is required; Enter the draft gateway credential to probe; Probe denied by privacy policy. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system sends a test request to the embedding model settings. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
4. The system calculates the options and the remaining options. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
5. The system sends test requests to the background and chat model settings. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If no gateway credential is configured and the provider is not local, the system stops and shows "Configure a gateway credential first". [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the model gateway has no base address, or has no API key and is not a local destination, the system stops and shows "Model gateway is not configured". [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993)
- If no draft gateway credential is entered and the provider is not local, the system stops and shows "Enter the draft gateway credential to probe". [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- If the requested maximum output token count is outside 1 to 8192, the system rejects the request with "max_tokens must be between 1 and 8192". [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- If the model type has no test slot available, the model is marked as "untestable". [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- If the condition is not met, the request is rejected (model gateway error). (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- If the condition is not met, the request is rejected (model gateway error). (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- Internal checks: BR-MODE-13, BR-OTH-116, BR-OTH-132, BR-OTH-155, BR-OTH-156, BR-OTH-158, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-220, BR-OTH-226, BR-OTH-59 [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142) [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)

#### Postconditions

- The system sends a test request to the embedding model settings. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- The system sends test requests to the background and chat model settings. [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L842-L842)

#### Business Rules

- BR-GEN-2113: Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, no authentication session identifiers are available, or the first captured identifier differs from the account identifier [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-393: Viz router model must be at most 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MODE-01: Model must be at least 1 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-MODE-02: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-03: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-04: Requested dimensions has a value limit [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)
- BR-MODE-05: Rejected with "untestable" when no slot is found for the model's type [settings/ai-settings.tsx:825-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L825-L825)
- BR-MODE-07: Rejected with "Probe denied by privacy policy" when the probe capability is embeddings or reranking and the privacy policy does not allow embeddings [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- BR-MODE-08: Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking and the privacy policy does not allow reasoning [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- BR-MODE-11: Rejected with "Configure a gateway credential first" when no credential is present and the provider is not local [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- BR-MODE-12: Rejected with "Enter the draft gateway credential to probe" when no credential is present and the provider is not local [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- BR-MODE-13: Rejected with "Test result could not be stored" [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- BR-MODE-14: Rejected with "Model gateway is not configured" when the base URL is missing or the request has neither an API key nor a destination ID starting with 'local:' [model_gateway/client.py:992-993](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L992-L993)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-118: Rejected with "max_tokens must be between 1 and 8192" when the optional completion token cap is set and falls outside the range 1 to 8192 [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-155: Rejected when the call is not a probe and no per-call before-send fence is provided (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- BR-OTH-156: Rejected with "Tool calling is recorded as unsupported for this model" when the call is not a probe, the capability is tools, and tool calling is already recorded as unsupported for this model [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- BR-OTH-158: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-19: Max_tokens must be between 1 and 8192 [model_gateway/client.py:1105-1106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1105-L1106) [model_gateway/client.py:1498-1499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1498-L1499)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-38: Temperature must be between 0 and 2 [model_gateway/client.py:1107-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1107-L1108) [model_gateway/client.py:1500-1501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1500-L1501)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-SET-07: Rejected when the embeddings capability is not proved for the reduced response, or its embedding length differs from the maximum index dimensions (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- BR-SET-15: Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- BR-SET-26: The rule covers the use AI model test and use AI model actions operations. [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI providers and models](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

#### Open Questions

- flow may be incomplete [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)


> Coverage: the analysed code path for this use case is incomplete.


### UC-MODE-05: Cancel changes

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-MODE-05 [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Goal: Discard unsaved edits on the Budgets & timeouts screen so that the saved values stay in effect. [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Actors: Any authenticated user [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Trigger: Any authenticated user chooses "Cancel changes" on Budgets & timeouts [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
- Confidence: inferred [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)

#### Preconditions

- Requires workspace write. [model_gateway/routes.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L131-L131)

#### Main Flow

1. Any authenticated user opens Budgets & timeouts and chooses "Cancel changes". [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system receives the model test result request reported by the Models table. [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
5. The system checks whether the test result was stored and returned. [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the test result cannot be stored, the system returns the error "Test result could not be stored". [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)

#### Business Rules

- BR-GEN-393: Viz router model must be at most 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-MODE-01: Model must be at least 1 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-MODE-02: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-03: Provider id must be between 1 and 64 characters long [model_gateway/routes.py:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L89-L89)
- BR-MODE-13: Rejected with "Test result could not be stored" [model_gateway/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L141-L142)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

#### Test Scenarios

- [Test Scenarios: Configure AI providers and models](fn-tests--cap-993b77b9) [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885)



## Screens

| Screen | Route |
|---|---|
| Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226) | — |

## Data

- ModelTestResultRecord 

## Rules

The business rules of this feature are listed in [Business Rules: Configure AI providers and models](fn-rules--cap-993b77b9) [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90).

## Traceability

| Use case | Code |
|---|---|
| UC-MODE-01 | `requestSearchReindex` [settings/embedding-dimensions.tsx:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/embedding-dimensions.tsx#L54-L54) |
| UC-MODE-02 | `useAiDiscovery` [settings/ai-settings.tsx:770-771](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L770-L771) |
| UC-MODE-04 | `useAiModelTest` [settings/ai-settings.tsx:847-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L847-L847) [settings/ai-settings.tsx:839-839](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L839-L839) [settings/ai-settings.tsx:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L851-L851) |
| UC-MODE-03 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| UC-MODE-05 | `useAiModelTest.finishTest` [settings/ai-settings.tsx:884-885](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L884-L885) |
