# UC-MOD-10: Test draft AI model settings

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-MOD-10 [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Goal: Let an authenticated user check whether a draft AI model configuration can be reached within the privacy policy and credential rules. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Actors: Any authenticated user [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Trigger: Any authenticated user starts "Test draft AI model settings" on Budgets & timeouts [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
- Confidence: inferred [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

## Preconditions

- Requires budget, workspace write. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

## Main Flow

1. Any authenticated user starts the use AI model actions step from the Budgets & timeouts screen. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
2. The system checks that the account id is at least 1 and that a session digest is provided. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
3. The system sends a draft embedding model test request to the external provider. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)
4. The system checks that the model name is at least 1 characters long and that the requested dimensions stay within the value limit. [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)
5. The system checks whether a draft gateway credential was entered for the probe, or whether a local model is used. [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
6. The system checks that the gateway identity matches the required format. [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. For the embeddings or reranking capability, the system checks whether the privacy policy allows the probe, and denies it if not. [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
8. For any other capability, the system checks whether the privacy policy allows reasoning, and denies the probe if not. [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If no gateway credential is configured and no local model is used, the system rejects the request with "Configure a gateway credential first". [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)
- If the session or account cannot be verified, the system rejects the request with "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If no draft gateway credential is entered and no local model is used, the system rejects the request with "Enter the draft gateway credential to probe". [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)

## Postconditions

- The system sends a draft embedding model test request to the external provider. [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

## Business Rules

- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1030: Rejected with "Probe denied by privacy policy" when the capability is embeddings or reranking and policy does not allow embeddings (state denied) [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490)
- BR-GEN-1031: Rejected with "Probe denied by privacy policy" when the capability is neither embeddings nor reranking and policy does not allow reasoning (state denied) [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2036: Rejected with "Enter the draft gateway credential to probe" when no credential is provided and the connection is not local [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-403: Model must be between 1 and 200 characters long [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90)
- BR-GEN-538: Requested dimensions has a value limit [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-MOD-17: Rejected with "Configure a gateway credential first" when no credential is provided and the connection is not local [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258)

## Screens

- Budgets & timeouts [settings/ai-settings.tsx:155-226](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L155-L226)

## Test Scenarios

- [Test Scenarios: Workspace AI and privacy settings](fn-tests--cap-b152bad6) [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906)

## Traceability

| Item | Code |
|---|---|
| S1 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| S2 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S3 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
| S4 | — [model_gateway/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L238-L238) [model_gateway/schemas.py:245-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L245-L245) |
| S5 | `probe_draft` [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) |
| S6 | — [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S7 | `probe_draft` [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) |
| S8 | `probe_draft` [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `discover_models` [settings/routes.py:257-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/routes.py#L257-L258) |
| E3 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E4 | `probe_draft` [model_gateway/routes.py:479-480](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L479-L480) |
| E5 | `probe_draft` [model_gateway/routes.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L489-L490) |
| E6 | `probe_draft` [model_gateway/routes.py:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L491-L492) |
| UC-MOD-10 | `useAiModelActions` [settings/ai-settings.tsx:905-906](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/ai-settings.tsx#L905-L906) |
