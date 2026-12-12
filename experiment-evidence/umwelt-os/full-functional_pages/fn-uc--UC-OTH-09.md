# UC-OTH-09: Recover failed dispatch of remote heavy guard

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-09 [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Goal: Any authenticated user recovers a failed browser read dispatch so that the remote heavy guard keeps its admission block until cleanup is proven. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Actors: Any authenticated user [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Trigger: Any authenticated user starts "Recover failed dispatch of remote heavy guard" on Execute browser read [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Side effects (conditional): RemoteHeavyGuard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Confidence: inferred [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Preconditions

- RemoteHeavyGuard state is one of: active, uncertain. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Main Flow

1. Any authenticated user starts "recover failed dispatch RemoteHeavyGuard" on Execute browser read. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
2. The system checks the request against the limits for maximum pages (at least 1 and at most 3), tool slot, and timeout seconds, the job token format, claim generation (at least 1), origin length (at least 9 characters), and target URL length (at most 2048 characters). [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
3. The system checks that the request does not break this rule: cancel agent read requires active agent-read job. [connectors/crawl.py:824-824](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L824-L824)
4. The browser read job is marked as failed and uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
5. The system checks whether the remote heavy guard for this operation exists. [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99)
6. The system updates the remote heavy guard record for this operation. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
7. The remote heavy guard moves from active or uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Alternative and Exception Flows

- If no remote heavy guard exists for the operation, the recovery stops with the message "Remote heavy guard does not exist". [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99)

## Postconditions

- The browser read job is marked as failed and uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
- The system updates the remote heavy guard record for this operation. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
- The remote heavy guard moves from active or uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Business Rules

- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-385: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-679: Tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-OTH-06: Claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)
- BR-OTH-14: Job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-OTH-15: Job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-OTH-215: Rejected with "Remote heavy guard does not exist" when the dispatch record cannot be found [heavy_work/remote.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L119-L120) [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99)
- BR-OTH-22: Max pages must be between 1 and 10 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-OTH-23: Max pages must be between 1 and 10 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-OTH-262: BrowserReadJob can change from any state to failed. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L503-L503)
- BR-OTH-263: BrowserReadJob can change from any state to uncertain. [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
- BR-OTH-279: RemoteHeavyGuard can change from active, uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)
- BR-OTH-29: Origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-OTH-43: Target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-OTH-44: Timeout seconds must be between 1 and 60 [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)

## Screens

- Execute browser read [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Traceability

| Item | Code |
|---|---|
| S1 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
| S2 | — [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53) [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51) [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50) [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54) |
| S3 | `cancel_agent_read` [connectors/crawl.py:824-824](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L824-L824) |
| S4 | `_recover_failed_dispatch` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774) |
| S5 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) |
| S6 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102) |
| S7 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101) |
| E1 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) |
| UC-OTH-09 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
