# UC-SET-02: Test a model role connection

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-SET-02 | The system recalculates options, remaining. | User with budget and workspace write access | POST /api/v1/settings/models/{role}/test | inferred [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |

> Note: +1 more in the rule catalogue [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
> Note: flow may be incomplete [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

```mermaid
sequenceDiagram
  participant a1 as User with budget and workspace write ac…
  participant s1 as System
  a1->>s1: Test a model role connection
  s1->>s1: validates the request
  s1->>s1: checks provider id, model
  s1->>s1: validates the request
  s1-->>a1: result
  break rejected
  s1-->>a1: provider_id and model must be provided…
  end
  break rejected
  s1-->>a1: Configure this model role first
  end
  break rejected
  s1-->>a1: Probe denied by privacy policy
  end
  break rejected
  s1-->>a1: Probe denied by current settings
  end
  Note over s1: 21 more exceptions: see table
```

[model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Preconditions

- Requires budget, workspace write. [model_gateway/routes.py:556-556](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L556) [model_gateway/routes.py:560-560](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L560-L560)

## Main Flow

1. A user with budget and workspace write access submits a connection test request for a chosen model role. [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
2. The system checks that the submitted role identifier and the test identifier are in the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [model_gateway/routes.py:561-561](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L561-L561)
3. The system checks that the request does not break this rule: provider id and model must be provided together. [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371)
4. The system prepares the test request for the selected model role. [model_gateway/schemas.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L365-L365) [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
5. The system checks that the request does not break this rule: Configure this model role first. [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577)
6. The system checks the workspace's model access policy for the request. [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
7. The system determines whether the test will run against a local destination. [model_gateway/routes.py:580-580](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L580-L580)
8. The system checks that the request does not break this rule: Probe denied by privacy policy. [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586)
9. The system requires a valid session digest before continuing. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
10. The system calculates the remaining probe options for the test. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [model_gateway/routes.py:359-363](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L359-L363)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "provider id and model must be provided together" when exactly one of the provider ID and the model is missing [model_gateway/schemas.py:370-371](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L370-L371) | provider id and model must be provided together |  | [BR-SET-06](fn-rules--cap-cb91648b) |
| E2 | Rejected with "Configure this model role first" when no model mapping is configured for the requested role [model_gateway/routes.py:576-577](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L576-L577) | Configure this model role first |  | [BR-SET-18](fn-rules--cap-cb91648b) |
| E3 | Rejected with "Probe denied by privacy policy" when the probe is for embeddings or reranking, the privacy policy does not allow embeddings, and the destination is not a local provider [model_gateway/routes.py:581-586](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L581-L586) | Probe denied by privacy policy |  | [BR-SET-08](fn-rules--cap-cb91648b) |
| E4 | Rejected with "Probe denied by privacy policy" when the probe is not for embeddings or reranking, the privacy policy does not allow reasoning, and the destination is not a local provider [model_gateway/routes.py:587-592](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L587-L592) | Probe denied by privacy policy |  | [BR-SET-09](fn-rules--cap-cb91648b) |
| E5 | Rejected with "Probe denied by current settings" when the current privacy settings do not allow the probe for the requested capability to the destination (or 'remote' when none is set) given the role and mapping [model_gateway/routes.py:609-617](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L609-L617) | Probe denied by current settings |  | [BR-SET-22](fn-rules--cap-cb91648b) |
| E6 | Rejected with "Authentication required" when the current session is not an authentication session, the account is not an account record, the session identifiers are missing, or the session owner does not match the account ID [auth/public.py:197-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L197-L203) | Authentication required |  | [BR-GEN-2488](fn-rules--cap-gen) |
| E7 | Rejected when the call is not a probe and no per-call fence is provided (code before_send_required) [model_gateway/client.py:800-803](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L800-L803) | value error |  | [BR-OTH-206](fn-rules--cap-d0941e68) |
| E8 | Rejected with "Model request denied by privacy policy" when the privacy policy does not match or the model request is not allowed by the privacy policy [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)  | 403: Probe denied by privacy policy |  | [BR-OTH-211](fn-rules--cap-d0941e68) |
| E9 | Rejected with "Model gateway is not configured" when the base URL is missing or the model mapping is missing [model_gateway/client.py:808-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L808-L809) | Model gateway is not configured |  | [BR-OTH-281](fn-rules--cap-d0941e68) |
| E10 | Rejected with "{self.protocol.display_name} does not offer {capability}" when the model protocol does not support the requested path [model_gateway/client.py:810-812](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L810-L812) | {self.protocol.display_name} does not offer {capability} |  | [BR-OTH-215](fn-rules--cap-d0941e68) |
| E11 | Rejected with "Tool calling is recorded as unsupported for this model" when the call is not a probe, requests tool calling, and tool calling is recorded as unsupported for this model [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) | Tool calling is recorded as unsupported for this model |  | [BR-OTH-207](fn-rules--cap-d0941e68) |
| E12 | Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) | Model capacity is unavailable |  | [BR-OTH-61](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role, or the model base address or model mapping is missing [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) | Model request denied by privacy policy |  | [BR-OTH-213](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Model request denied by privacy policy" when the privacy policy denies the model request for this role [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) | Model request denied by privacy policy |  | [BR-OTH-214](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Model gateway network policy denied the destination" when the underlying cause of the wrapped transport error is an endpoint network-policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) | Model gateway network policy denied the destination |  | [BR-OTH-97](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Model gateway stream failed" when the stream attempt is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) | Model gateway stream failed |  | [BR-OTH-307](fn-rules--cap-d0941e68) |
| E17 | Rejected with "Model gateway error ({upstream reason(exc)})" when the upstream gateway returns a 400 rejection of the max tokens parameter from a protocol that requires it [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) | Model gateway error ({upstream reason(exc)}) |  | [BR-OTH-280](fn-rules--cap-d0941e68) |
| E18 | Rejected with "Gateway rejected capability" when the gateway responds with HTTP status 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) | Gateway rejected capability |  | [BR-OTH-86](fn-rules--cap-d0941e68) |
| E19 | If Config ha entity ids is invalid, the system shows "Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers". [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) | Home Assistant entity IDs must be unique entity identifiers; Home Assistant entity IDs must be unique entity identifiers |  | [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen) |
| E20 | If Models id is invalid, the system shows "Duplicate model id; Duplicate provider id". [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124) | Duplicate model id; Duplicate provider id |  | [BR-GEN-259](fn-rules--cap-gen), [BR-GEN-260](fn-rules--cap-gen) |
| E21 | Rejected with "Provider model probes support the chat role only" when the role being tested is not "chat" (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390) | Provider model probes support the chat role only |  | [BR-SET-26](fn-rules--cap-cb91648b) |
| E22 | Rejected with "Model is not configured on this provider" when the chosen model is not configured on the provider (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394) | Model is not configured on this provider |  | [BR-SET-13](fn-rules--cap-cb91648b) |
| E23 | Rejected with "Only chat (llm) models can be probed for chat" when the configured model's type is not "llm" (only when `body.provider_id is not None and body.model is not None`) [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398) | Only chat (llm) models can be probed for chat |  | [BR-SET-14](fn-rules--cap-cb91648b) |
| E24 | Rejected when the provider's rate-limit wait is present and at least the inline retry threshold (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) | model gateway unavailable |  | [BR-OTH-305](fn-rules--cap-d0941e68) |
| E25 | Rejected when the embedding model returns a different number of dimensions than requested (only when `mapping.requested_dimensions is not None`) [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) | model gateway error |  | [BR-SET-15](fn-rules--cap-cb91648b) |


## Business Rules

[BR-GEN-196](fn-rules--cap-gen), [BR-GEN-242](fn-rules--cap-gen), [BR-GEN-243](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-259](fn-rules--cap-gen), [BR-GEN-260](fn-rules--cap-gen), [BR-GEN-393](fn-rules--cap-gen), [BR-GEN-397](fn-rules--cap-gen), [BR-GEN-4314](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-484](fn-rules--cap-gen), [BR-GEN-485](fn-rules--cap-gen), [BR-GEN-486](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OTH-136](fn-rules--cap-d0941e68), [BR-OTH-158](fn-rules--cap-d0941e68), [BR-OTH-18](fn-rules--cap-d0941e68), [BR-OTH-206](fn-rules--cap-d0941e68), [BR-OTH-207](fn-rules--cap-d0941e68), [BR-OTH-211](fn-rules--cap-d0941e68), [BR-OTH-213](fn-rules--cap-d0941e68), [BR-OTH-214](fn-rules--cap-d0941e68), [BR-OTH-215](fn-rules--cap-d0941e68), [BR-OTH-247](fn-rules--cap-d0941e68), [BR-OTH-280](fn-rules--cap-d0941e68), [BR-OTH-281](fn-rules--cap-d0941e68), [BR-OTH-305](fn-rules--cap-d0941e68), [BR-OTH-307](fn-rules--cap-d0941e68), [BR-OTH-61](fn-rules--cap-d0941e68), [BR-OTH-86](fn-rules--cap-d0941e68), [BR-OTH-97](fn-rules--cap-d0941e68), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-SET-03](fn-rules--cap-cb91648b), [BR-SET-04](fn-rules--cap-cb91648b), [BR-SET-06](fn-rules--cap-cb91648b), [BR-SET-07](fn-rules--cap-cb91648b), [BR-SET-08](fn-rules--cap-cb91648b), [BR-SET-09](fn-rules--cap-cb91648b), [BR-SET-13](fn-rules--cap-cb91648b), [BR-SET-14](fn-rules--cap-cb91648b), [BR-SET-15](fn-rules--cap-cb91648b), [BR-SET-18](fn-rules--cap-cb91648b), [BR-SET-22](fn-rules--cap-cb91648b), [BR-SET-26](fn-rules--cap-cb91648b), [BR-SET-27](fn-rules--cap-cb91648b), [BR-SET-28](fn-rules--cap-cb91648b), [BR-WOR-01](fn-rules--cap-eeecd959) [service/schemas.py:942-942](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L942-L942) [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949)

## Test Scenarios

- [Test Scenarios: AI Settings, Integrations and Privacy Configuration](fn-tests--cap-cb91648b) [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)

## Open Questions

- +1 more in the rule catalogue [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557)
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
| E8 | `_check_request` [model_gateway/client.py:804-807](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L804-L807)  |
| E9 | `_check_request` [model_gateway/client.py:808-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L808-L809) |
| E10 | `_check_request` [model_gateway/client.py:810-812](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L810-L812) |
| E11 | `_check_request` [model_gateway/client.py:813-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L813-L818) |
| E12 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E13 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E14 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E15 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E16 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E17 | `_raise_status_error` [model_gateway/client.py:775-776](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L775-L776) |
| E18 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E19 | `_check_local_service_scope` [service/schemas.py:945-949](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L945-L949) |
| E20 | `_build_provider_records` [_settings/ai_save.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L138-L139) [_settings/ai_save.py:123-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/ai_save.py#L123-L124) |
| E21 | `_resolve_probe_target` [model_gateway/routes.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L387-L390) |
| E22 | `_resolve_probe_target` [model_gateway/routes.py:393-394](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L393-L394) |
| E23 | `_resolve_probe_target` [model_gateway/routes.py:395-398](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L395-L398) |
| E24 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| E25 | `_probe_embedding_dimensions` [model_gateway/routes.py:322-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L322-L325) |
| UC-SET-02 | `probe_model` [model_gateway/routes.py:556-557](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/model_gateway/routes.py#L556-L557) |

> Coverage: the analysed code path for this use case is incomplete.
