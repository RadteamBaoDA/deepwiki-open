# UC-ACC-09: Test a configured model role

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-ACC-09 [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Goal: External clients verify that a configured model role can be reached under the current privacy and capacity rules, without receiving credential material. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Actors: External client [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Trigger: POST /api/v1/settings/models/{role}/test [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
- Confidence: inferred [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

> Note: +10 more in the rule catalogue [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
> Note: flow may be incomplete [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Main Flow

1. An external client submits a test request for a model role. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
2. The system checks that the identifier and the role follow the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)
3. The system checks that a provider and a model are supplied together. [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371)
4. The system checks that the model name is at most 200 characters long and that the maximum output tokens stay within the value limit. [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system checks that the model role has been configured. [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
6. The system checks that the gateway identity follows the required format. [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system determines whether the target destination is a local provider. [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580)
8. For a non-local destination, the system checks whether the privacy policy allows a probe of the requested capability. [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
9. The system checks that the account identifier is at least 1 and that a session digest is present. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
10. The system calculates the probe options and remaining wait time, falling back to the open-breaker duration when no positive remaining time exists, and selects the dimension set or the default dimension. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)

## Alternative and Exception Flows

- If the condition is not met, the system shows "provider id and model must be provided together". [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371)
- The probe is refused because model probes support the chat role only. [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390)
- The request is refused because the model is not configured on this provider. [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394)
- The probe is refused because only chat (llm) models can be probed for chat. [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398)
- The request is refused with the message "Configure this model role first" when no mapping exists for the role. [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
- If the condition is not met, the system shows "Probe denied by privacy policy". [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592)
- If the condition is not met, the system shows "Probe denied by current settings". [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617)
- If the condition is not met, the system shows "Authentication required". [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- If the condition is not met, the request is rejected (value error). [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- The request is recorded as "Tool calling is recorded as unsupported for this model" when tool calling is already known to be unsupported for this model. [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- The request is recorded as "Tool calling is recorded as unsupported for this model" when tools are requested and tool calling is already known to be unsupported for this model. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)

## Business Rules

- BR-ACC-05: Max_tokens must be between 1 and 8192 [model_gateway/client.py:1105-1106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1105-L1106) [model_gateway/client.py:1498-1499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1498-L1499)
- BR-ACC-08: Role must match the required format [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)
- BR-ACC-09: Temperature must be between 0 and 2 [model_gateway/client.py:1107-1108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1107-L1108) [model_gateway/client.py:1500-1501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1500-L1501)
- BR-ACC-18: Rejected with "provider id and model must be provided together" when only one of the provider identifier and the model is provided [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) [chat/schemas.py:816-817](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/schemas.py#L816-L817)
- BR-ACC-19: Rejected when the embeddings capability is not proved or the embedding length differs from the maximum index dimensions [model_gateway/routes.py:340-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L340-L347)
- BR-ACC-22: Rejected with "Probe denied by privacy policy" when the capability is embeddings or reranking, policy does not allow embeddings, and the model is not local (state denied) [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
- BR-ACC-23: Rejected with "Probe denied by privacy policy" when the capability is neither embeddings nor reranking, policy does not allow reasoning, and the model is not local (state denied) [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592)
- BR-ACC-28: Rejected with "Model is not configured on this provider" when the entry is None and the state is None [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394)
- BR-ACC-29: Rejected with "Only chat (llm) models can be probed for chat" [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398)
- BR-ACC-32: The condition of this rule could not be worded in business terms. [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325)
- BR-ACC-35: Rejected with "Configure this model role first" when the mapping is None, with state None, when testing the model settings for the role [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
- BR-ACC-36: Rejected with "max_tokens must be between 1 and 8192" when the maximum token count is set and is outside the range 1 to 8192, with state None [model_gateway/client.py:1594-1595](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1594-L1595)
- BR-ACC-43: Rejected with "Probe denied by current settings" [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617)
- BR-ACC-46: Rejected when the request is not a probe and the before-send value is None in the None state (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803)
- BR-ACC-47: Rejected with "Tool calling is recorded as unsupported for this model" when the request is not a probe, the capability is tools, and tools are known to be unsupported [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818)
- BR-ACC-48: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)
- BR-ACC-53: Rejected with "Provider model probes support the chat role only" [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390)
- BR-ACC-73: A calculation applies to the test operation for a model role in settings. [_settings/common.py:419-419](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L419-L419) [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580)
- BR-ACC-74: The calculation applies when model settings for a given role are tested. [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1358: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405 or 422, with states rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-GEN-1520: Rejected with "Model gateway network policy denied the destination" when the underlying cause of the failure is an endpoint network policy error and the state is denied [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-GEN-1863: Rejected when the mapping is None or its model is blank after trimming whitespace; the state is None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-GEN-203: Fhir patient id must match the required format [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942)
- BR-GEN-2037: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-GEN-2107: Rejected with "Authentication required" when the current session is not an authenticated session, the account is not an account read record, the identifiers are missing, or the first identifier does not equal the account's identifier; states: None [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-249: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-250: Home Assistant entity IDs must be unique entity identifiers [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)
- BR-GEN-2585: Rejected when the policy is local-only, or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-267: Duplicate model id [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139)
- BR-GEN-268: Duplicate provider id [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3244: Rejected when the wait time is not None and is at least the inline retry-after limit in seconds [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3602: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-402: Model must be between 1 and 200 characters long [model_gateway/routes.py:90-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L90-L90) [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365)
- BR-GEN-407: Models must be at most MAX_DECISION_MODELS [generative_ui/external_router.py:327-328](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/generative_ui/external_router.py#L327-L328)
- BR-GEN-494: Too many providers [_settings/ai_save.py:121-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L121-L122) [settings/web-search-settings.tsx:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L324-L324)
- BR-GEN-495: Providers (comma separated) must be between 1 and MAX_PROVIDERS [settings/web-search-settings.tsx:342-342](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/web-search-settings.tsx#L342-L342)
- BR-GEN-496: Providers (comma separated) must match the required format [settings/openrouter-model-browser.tsx:144-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L144-L144)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-MOD-04: Providers (comma separated) may contain at most 4 items [settings/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/schemas.py#L195-L195)

## Test Scenarios

- [Test Scenarios: Manage owner account, settings and data connectors](fn-tests--cap-b5c9ffed) [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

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
| E2 | `_resolve_probe_target` [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390) |
| E3 | `_resolve_probe_target` [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394) |
| E4 | `_resolve_probe_target` [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398) |
| E5 | `probe_model` [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) |
| E6 | `probe_model` [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) |
| E7 | `probe_model` [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592) |
| E8 | `probe_model` [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617) |
| E9 | `authenticated_session_ref` [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) |
| E10 | `_check_request` [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803) |
| E11 | `_check_request` [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807) |
| E12 | `_check_request` [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) |
| E13 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E14 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E15 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| UC-ACC-09 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |

> Coverage: the analysed code path for this use case is incomplete.
