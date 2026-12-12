# UC-OTH-06: Call browser service

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-06 [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Goal: The system checks that the request does not break this rule: A browser job is already running. [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Actors: Any authenticated user [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Trigger: Any authenticated user starts "Call browser service" on Execute browser read [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Confidence: inferred [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Main Flow

1. Any authenticated user starts a browser read by calling the browser service. [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
2. The system checks whether the browser service identity is invalid. [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
3. The system checks that the maximum output tokens stays within its value limit and that the gateway identity matches the required format. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining time, using the remaining time reported by the cache when it is a positive whole number and otherwise a fixed open-breaker duration. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system checks that the claim generation is at least 1, the job token matches the required format, the maximum pages is between 1 and 3, the origin is at least 9 characters long, the target URL is at most 2048 characters long, and the timeout seconds stays within its value limit. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
6. The system checks whether the browser service instance has changed. [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
7. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)

## Alternative and Exception Flows

- Browser service identity is invalid when the service identity is not a text value, is empty, or is longer than 128 characters. [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- Tool calling is recorded as unsupported for this model when tools are requested, this is not a probe, and the model is already recorded as not supporting tools. [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- If the condition is not met, the system shows "Model capacity is unavailable". [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- If the condition is not met, the system shows "Model request denied by privacy policy". [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- If the condition is not met, the system shows "Model gateway network policy denied the destination". [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- If the condition is not met, the system shows "Model gateway stream failed". [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- If the condition is not met, the request is rejected (model gateway unavailable). [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- If the condition is not met, the system shows "Gateway rejected capability". [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- Browser service instance changed when the instance identity in the payload differs from the current browser service instance. [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
- If the condition is not met, the system shows "A browser job is already running". [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
- Browser service envelope exceeds its limit when the declared content length is larger than 8 * 1024 * 1024 bytes (8 MiB). [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685)
- Browser service envelope exceeds its limit when the streamed response body grows beyond 8 * 1024 * 1024 bytes (8 MiB). [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689)
- If the condition is not met, the system shows "Browser service rejected operation". [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694)
- Browser service response is invalid when the response content is not an object. [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697)

## Business Rules

- BR-GEN-1358: Rejected with "Gateway rejected capability" when the exception status code is 400, 404, 405 or 422, with states rejected and status [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-GEN-1520: Rejected with "Model gateway network policy denied the destination" when the underlying cause of the failure is an endpoint network policy error and the state is denied [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)
- BR-GEN-1863: Rejected when the mapping is None or its model is blank after trimming whitespace; the state is None [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-GEN-2037: The condition of this rule could not be worded in business terms. [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-GEN-219: Gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-GEN-2366: Rejected with "Model request denied by privacy policy" when the stream is not allowed, the base URL is missing, or the mapping is missing (states: None, denied) [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-GEN-2367: Rejected with "Model request denied by privacy policy" when the stream is allowed for the policy, role, mapping and capabilities (states: denied) [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-GEN-2585: Rejected when the policy is local-only, or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-GEN-3114: Rejected with "Tool calling is recorded as unsupported for this model" [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-GEN-3244: Rejected when the wait time is not None and is at least the inline retry-after limit in seconds [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-GEN-3371: Rejected with "Model gateway stream failed" when the state attempt is 1 or the state has already emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-GEN-3602: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-380: Chat model must be at most 1000000 [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-GEN-874: Rejected with "A browser job is already running" [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85) [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
- BR-GEN-989: Rejected with "Model capacity is unavailable" when the lease acquisition wait runs out before a lease is obtained, leaving the state unavailable [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-06: Claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
- BR-OTH-113: Rejected with "Browser service envelope exceeds its limit" when the combined size of the body and the chunk is greater than 8 * 1024 * 1024 [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689)
- BR-OTH-132: Rejected with "Browser service envelope exceeds its limit" when the declared content length is present, consists only of digits, and its integer value exceeds 8 * 1024 * 1024 [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685)
- BR-OTH-14: Job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-OTH-15: Job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-OTH-164: Rejected with "Browser service identity is invalid" when the service instance identifier is not text, is empty, or is longer than 128 characters [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
- BR-OTH-167: Rejected with "Browser service response is invalid" when the value is not an object [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697)
- BR-OTH-192: Rejected with "Browser service instance changed" [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
- BR-OTH-210: Rejected with "Browser service rejected operation" when the status code of the call browser service response is 400 or higher, leaving the request in the rejected state with a status [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694)
- BR-OTH-22: Max pages must be between 1 and 10 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-OTH-23: Max pages must be between 1 and 10 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-OTH-29: Origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-OTH-43: Target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-OTH-44: Timeout seconds must be between 1 and 60 [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)

## Screens

- Execute browser read [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Traceability

| Item | Code |
|---|---|
| S1 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
| S2 | `_call_browser_service` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| S3 | — [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68) |
| S4 | `_breaker_check` [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) |
| S5 | — [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53) [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51) [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50) [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54) [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) |
| S6 | `agent_read` [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) |
| S7 | `agent_read` [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730) |
| E1 | `_call_browser_service` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| E2 | `_stream_preflight` [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238) |
| E3 | `_stream_preflight` [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240) |
| E4 | `_lease` [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615) |
| E5 | `Client._stream_inner` [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414) |
| E6 | `_raise_if_policy_denied` [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141) |
| E7 | `_on_stream_transport_error` [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309) |
| E8 | `_on_retryable_status` [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746) |
| E9 | `_raise_status_error` [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780) |
| E10 | `agent_read` [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) |
| E11 | `agent_read` [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730) |
| E12 | `_read_service_envelope` [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685) |
| E13 | `_read_service_envelope` [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689) |
| E14 | `_read_service_envelope` [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694) |
| E15 | `_read_service_envelope` [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697) |
| UC-OTH-06 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
