# UC-SET-02: Test a model role configuration

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-SET-02 [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Goal: An external client checks whether a configured AI model role can be reached under the workspace's privacy policy, and receives a clear result or a reason it was refused. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Actors: External client [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Trigger: POST /api/v1/settings/models/{role}/test [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Confidence: inferred [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

> Note: +10 more in the rule catalogue [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
> Note: flow may be incomplete [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L556) [model_gateway/routes.py:560-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L560-L560)

## Main Flow

1. The external client submits a model role test request to the role's test endpoint. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
2. The system checks that the identifier and the role match their required formats. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)
3. The system checks that a provider and a model are either both given or both left out. [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371)
4. The system submits the probe request for the model role. [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system checks that the model role has a saved configuration to test. [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
6. The system reads the saved privacy and access settings that apply to the probe. [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system determines whether the probe destination is local. [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580)
8. The system checks whether the privacy policy allows the requested capability for this destination. [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
9. The system requires a valid session digest before continuing. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
10. The system calculates the remaining options for the probe. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)

## Alternative and Exception Flows

- If the condition is not met, the system shows "provider id and model must be provided together". [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371)
- If the condition is not met, the system shows "Configure this model role first". [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592)
- If the condition is not met, the system shows "Probe denied by current settings". [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the probe is not a probe and no pre-send step is in place, the request fails as an invalid value. [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- If a tool-calling test is requested for a model already known not to support tools, the result is recorded with the message "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- If tools are requested for a non-probe call and the model is known not to support them, the request is refused with the message "Tool calling is recorded as unsupported for this model". [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)

## Business Rules

- BR-GEN-196: Config fhir patient id must match the required format [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942)
- BR-GEN-2113: Rejected with "Authentication required" when the current value is not an auth session, the account is not an test account read dependency returns auth row, the ids are missing, or the first entry in the ids differs from the account ID, in the None state [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-242: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-243: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-259: Duplicate model id [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- BR-GEN-260: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-393: Viz router model must be at most 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-397: Models must be at most MAX_DECISION_MODELS [generative_ui/external_router.py:327-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/external_router.py#L327-L328)
- BR-GEN-484: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-485: Providers must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-486: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is missing or its model name is empty after removing surrounding whitespace, with the state None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-118: Rejected with "max_tokens must be between 1 and 8192" when the maximum token count is set and is not between 1 and 8192 [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- BR-OTH-132: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-155: The condition of this rule could not be worded in business terms. (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- BR-OTH-156: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- BR-OTH-158: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base address is missing, or the mapping is missing, with state None or denied [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities, with state denied [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-19: Max_tokens must be between 1 and 8192 [model_gateway/client.py:1105-1106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1105-L1106) [model_gateway/client.py:1498-1499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1498-L1499)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and the role and mapping are known to not support tools [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: Rejected when the wait is not None and is at least the inline retry-after threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when the attempt count equals 1 or the emitted flag is set, leaving the state failed [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-38: Temperature must be between 0 and 2 [model_gateway/client.py:1107-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1107-L1108) [model_gateway/client.py:1500-1501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1500-L1501)
- BR-OTH-59: Rejected with "Model capacity is unavailable" when the wait timeout expires during lease acquisition and the state is unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405, or 422, and the states are rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the outbound call to the endpoint has been denied by the network access policy [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-SET-03: Providers may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)
- BR-SET-04: Role must match the required format [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)
- BR-SET-06: Rejected with "provider id and model must be provided together" when exactly one of the provider identifier and the model is missing [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) [chat/schemas.py:816-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L816-L817)
- BR-SET-07: Rejected when the embeddings capability is not proven by the reduced test, or the returned embedding length does not equal the maximum index dimensions (only when `native &gt; _MAX_INDEX_DIMENSIONS`) [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- BR-SET-08: Rejected with "Probe denied by privacy policy" when the requested capability is embeddings or reranking, the policy does not allow embeddings, and the model is not local (state denied) [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
- BR-SET-09: Rejected with "Probe denied by privacy policy" when the requested capability is neither embeddings nor reranking, the policy does not allow reasoning, and the model is not local (state denied) [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592)
- BR-SET-13: Rejected with "Model is not configured on this provider" when the entry is None and the states are None (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394)
- BR-SET-14: Rejected with "Only chat (llm) models can be probed for chat" when the entry type is not 'llm' (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398)
- BR-SET-15: The condition of this rule could not be worded in business terms. (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- BR-SET-17: Rejected with "Configure this model role first" when the model mapping for this role is None [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
- BR-SET-20: Rejected with "Probe denied by current settings" [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617)
- BR-SET-24: Rejected with "Provider model probes support the chat role only" (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390)
- BR-SET-25: When model settings for a role are tested, a calculation determines the test result returned. [_settings/common.py:419-419](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L419-L419) [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580)
- BR-SET-26: The calculation applies to testing a model for a settings role, and to the AI model test and AI model actions. [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Workspace and account settings management](fn-tests--cap-cb91648b) [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Open Questions

- +10 more in the rule catalogue [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- flow may be incomplete [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Traceability

| Item | Code |
|---|---|
| S1 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561) |
| S3 | `ProbeRequest._both_or_neither` [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) |
| S4 | — [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) |
| S5 | `probe_model` [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) |
| S6 | — [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S7 | `probe_model` [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580) |
| S8 | `probe_model` [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) |
| S9 | `AccountSessionRef.__post_init__` [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S10 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363) |
| E1 | `ProbeRequest._both_or_neither` [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) |
| E2 | `probe_model` [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) |
| E3 | `probe_model` [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) |
| E4 | `probe_model` [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592) |
| E5 | `probe_model` [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617) |
| E6 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E7 | `_check_request` [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803) |
| E8 | `_check_request` [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807) |
| E9 | `_check_request` [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) |
| E10 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E11 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E12 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E13 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E14 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E15 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| UC-SET-02 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |

> Coverage: the analysed code path for this use case is incomplete.
