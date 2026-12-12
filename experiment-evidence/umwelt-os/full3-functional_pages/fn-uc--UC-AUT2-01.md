# UC-AUT2-01: Handle browser read request

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT2-01 [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Goal: The system calls POST /jobs/{payload.job_id}/event. [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Actors: Any authenticated user [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Trigger: Any authenticated user starts "Handle browser read request" on Handle browser read [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
- Confidence: inferred [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

> Note: +1 more in the rule catalogue [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Main Flow

1. Any authenticated user starts a browser read by calling the browser service. [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)
2. The system checks that the browser service identity is valid. [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
3. The system validates the incoming browser read request. [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
4. The system calculates the remaining request allowance for the read. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682)
5. The system validates the request payload for the read. [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
6. The system checks that the browser service instance has not changed since the request was made. [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
7. The system checks that the request does not break this rule: A browser job is already running. [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
8. The system sends the job event back to the job service. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

## Alternative and Exception Flows

- Browser service identity is invalid: the service identity is missing, is not text, or is longer than 128 characters. [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
- If the condition is not met, the system shows "Browser service instance changed". [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
- If the condition is not met, the system shows "A browser job is already running". [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
- If the condition is not met, the system shows "Browser target is outside the service instance or source scope". [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645)
- If the condition is not met, the system shows "Browser network capability or authority is unavailable". [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647)
- Browser request limit exceeded: the read has already used more than 6 requests. [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544)
- If the condition is not met, the system shows "Browser redirect left the granted source scope". [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546)
- Browser response byte budget exceeded: the total response bytes exceed the 5 * 1024 * 1024 byte budget. [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579)
- If the condition is not met, the system shows "Browser source returned an unsuccessful status". [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591)
- Browser source did not return a static HTML page: the response content type is not text/html or application/xhtml+xml. [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596)
- Browser service envelope exceeds its limit: the declared response length is larger than 8 * 1024 * 1024 bytes. [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685)
- Browser service envelope exceeds its limit: the received response body grows beyond 8 * 1024 * 1024 bytes. [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689)
- If the condition is not met, the system shows "Browser service rejected operation". [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694)
- Browser service response is invalid: the browser service response is not a structured object. [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697)
- If the condition is not met, the system shows "Browser redirect limit exceeded". (only when `status in {301, 302, 303, 307, 308}`) [connectors/crawl.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L583-L584)
- Internal checks: BR-GEN-1111, BR-GEN-2674, BR-OTH-116, BR-OTH-132, BR-OTH-160, BR-OTH-161, BR-OTH-181, BR-OTH-220, BR-OTH-224, BR-OTH-226, BR-OTH-59, BR-OTH-78, BR-OTH-87 [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274) [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93)

## Postconditions

- The system sends the job event back to the job service. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)

## Business Rules

- BR-AUT2-11: Rejected with "Browser redirect left the granted source scope" when the current target is not allowed for the payload origin and path prefix [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546)
- BR-AUT2-12: Rejected with "Browser source did not return a static HTML page" when the browser source's content type, ignoring parameters and letter case, is not text/html or application/xhtml+xml [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596)
- BR-AUT2-13: Rejected with "Browser service envelope exceeds its limit" [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689)
- BR-AUT2-15: Rejected with "Browser service envelope exceeds its limit" when the declared content length is present, numeric, and greater than 8 * 1024 * 1024 [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685)
- BR-AUT2-17: Rejected with "Browser network capability or authority is unavailable" when the browser control registration is refused [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647)
- BR-AUT2-18: Rejected with "Browser service identity is invalid" when the browser service instance identity returned is not a text value, is empty, or is longer than 128 characters [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648)
- BR-AUT2-19: Rejected with "Browser service response is invalid" when the value is not a dictionary [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697)
- BR-AUT2-20: Rejected with "Browser redirect has no location" when no redirect location is provided by the browser source response (only when `status in {301, 302, 303, 307, 308}`) [connectors/crawl.py:586-587](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L586-L587)
- BR-AUT2-21: Rejected with "Browser target is outside the service instance or source scope" when the service instance ID differs from the browser service instance, or the target URL, origin and path prefix are not allowed by the agent's source scope [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645)
- BR-AUT2-22: Rejected with "Browser service instance changed" when the service instance ID differs from the browser service instance [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728)
- BR-AUT2-23: Rejected with "Browser redirect limit exceeded" when the browser redirect count is greater than 2 (only when `status in {301, 302, 303, 307, 308}`) [connectors/crawl.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L583-L584)
- BR-AUT2-24: Rejected with "Browser service rejected operation" when the browser service responds with an HTTP status of 400 or higher [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694)
- BR-AUT2-30: Rejected with "Browser request limit exceeded" when the browser request count exceeds 6 [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544)
- BR-AUT2-31: Rejected with "Browser response byte budget exceeded" when the accumulated browser response bytes exceed 5 * 1024 * 1024 [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579)
- BR-AUT2-32: Rejected with "Browser source returned an unsuccessful status" when the status is 400 or higher [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591)
- BR-GEN-1111: Rejected with "asyncio reported process exit without a return code" when the returned code is absent [tools/mcp_stdio.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_stdio.py#L273-L274)
- BR-GEN-2674: Rejected with "MCP operation deadline expired" when the time remaining before the shared operation deadline is zero or less [tools/mcp_transport.py:92-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_transport.py#L92-L93)
- BR-GEN-292: Agent cancel job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-3590: The condition of this rule could not be worded in business terms. [model_gateway/client.py:682-682](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L682-L682) [tools/browser.py:97-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L97-L99)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
- BR-GEN-873: Rejected with "A browser job is already running" when a browser job lock is already held [connectors/crawl.py:84-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L84-L85) [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OTH-116: Rejected when the mapping is absent (None), or the mapping's model is blank after trimming whitespace [model_gateway/policy.py:22-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L22-L23)
- BR-OTH-132: Rejected when the credential is not configured or the mapping destination is not remote [model_gateway/policy.py:28-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L28-L29)
- BR-OTH-160: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1233-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1233-L1238)
- BR-OTH-161: Rejected with "Model request denied by privacy policy" [model_gateway/client.py:1413-1414](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1413-L1414)
- BR-OTH-18: Mapping max output tokens has a value limit [model_gateway/schemas.py:99-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L99-L99)
- BR-OTH-181: Rejected when the policy is local-only or the destination is not among the permitted destinations [model_gateway/policy.py:24-25](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/policy.py#L24-L25)
- BR-OTH-220: Rejected with "Tool calling is recorded as unsupported for this model" when tools are requested, this is not a probe, and tool calling is recorded as unsupported for this model [model_gateway/client.py:1239-1240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1239-L1240)
- BR-OTH-224: The condition of this rule could not be worded in business terms. (only when `exc.status_code == 429`) [model_gateway/client.py:742-746](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L742-L746)
- BR-OTH-226: Rejected with "Model gateway stream failed" when this is the first attempt or output has already been emitted [model_gateway/client.py:1306-1309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L1306-L1309)
- BR-OTH-59: Rejected with "Model capacity is unavailable" (condition: asyncio.timeout(wait_seconds) expires during lease acquisition) [model_gateway/client.py:614-615](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L614-L615)
- BR-OTH-78: Rejected with "Gateway rejected capability" when the error's status code is 400, 404, 405 or 422 [model_gateway/client.py:777-780](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L777-L780)
- BR-OTH-87: Rejected with "Model gateway network policy denied the destination" when the exception's underlying cause is an endpoint network policy denial [model_gateway/client.py:140-141](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/client.py#L140-L141)

## Screens

- Handle browser read [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and AI Assistant](fn-tests--cap-262f19d2) [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

## Open Questions

- +1 more in the rule catalogue [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656)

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
| S8 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| E1 | `_call_browser_service` [tools/browser_public.py:643-648](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L643-L648) |
| E2 | `agent_read` [connectors/crawl.py:727-728](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L727-L728) |
| E3 | `agent_read` [connectors/crawl.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L729-L730) |
| E4 | `_execute_static_agent_read` [connectors/crawl.py:642-645](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L642-L645) |
| E5 | `_execute_static_agent_read` [connectors/crawl.py:646-647](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L646-L647) |
| E6 | `_fetch_static_target` [connectors/crawl.py:543-544](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L543-L544) |
| E7 | `_fetch_static_target` [connectors/crawl.py:545-546](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L545-L546) |
| E8 | `_fetch_static_target` [connectors/crawl.py:578-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L578-L579) |
| E9 | `_fetch_static_target` [connectors/crawl.py:590-591](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L590-L591) |
| E10 | `_fetch_static_target` [connectors/crawl.py:592-596](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L592-L596) |
| E11 | `_read_service_envelope` [tools/browser_public.py:684-685](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L684-L685) |
| E12 | `_read_service_envelope` [tools/browser_public.py:688-689](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L688-L689) |
| E13 | `_read_service_envelope` [tools/browser_public.py:691-694](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L691-L694) |
| E14 | `_read_service_envelope` [tools/browser_public.py:696-697](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L696-L697) |
| E15 | `_fetch_static_target` [connectors/crawl.py:583-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L583-L584) |
| UC-AUT2-01 | `_call_browser_service` [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) |
