# UC-AUT2-02: Recover failed browser read dispatch

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUT2-02 [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Goal: Mark a failed browser read dispatch as failed and uncertain so that its admission block is kept until cleanup is proven. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Actors: Any authenticated user [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Trigger: Any authenticated user starts "Recover failed browser read dispatch" on Handle browser read [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Side effects (conditional): RemoteHeavyGuard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
- Confidence: inferred [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Preconditions

- RemoteHeavyGuard state is one of: active, uncertain. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Main Flow

1. Any authenticated user starts "recover failed dispatch BrowserReadJob" on Handle browser read. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
2. The system checks whether the remote heavy guard does not exist. [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
3. The system sends an event for the job to the external system, using the job identifier from the payload. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
4. The system reads the remote heavy guard. [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110)
5. The system updates the browser read job. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763)
6. The browser read job moves to failed and uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
7. The system may update the remote heavy guard. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
8. The remote heavy guard moves from active or uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Alternative and Exception Flows

- If the remote heavy guard does not exist, the recovery stops with the message "Remote heavy guard does not exist". [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99)

## Postconditions

- The system sends an event for the job to the external system, using the job identifier from the payload. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- The system updates the browser read job. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763)
- The browser read job moves to failed and uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
- The system may update the remote heavy guard. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
- The remote heavy guard moves from active or uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Business Rules

- BR-AUT2-25: Rejected with "Remote heavy guard does not exist" when no remote heavy guard exists for the given operation id [heavy_work/remote.py:119-120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L119-L120) [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99)
- BR-AUT2-33: BrowserReadJob can change from any state to failed. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L503-L503)
- BR-AUT2-34: BrowserReadJob can change from any state to uncertain. [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
- BR-AUT2-37: RemoteHeavyGuard can change from active, uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)
- BR-GEN-292: Agent cancel job token must match the required format [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65)
- BR-GEN-293: Agent job token must match the required format [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49)
- BR-GEN-3235: Rejected (condition: ) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-369: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-372: Agent max pages must be between 1 and 3 [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53)
- BR-GEN-374: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-432: Agent origin must be at least 9 characters long [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51)
- BR-GEN-619: Agent target url must be at most 2048 characters long [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50)
- BR-GEN-632: Agent timeout seconds has a value limit [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54)
- BR-GEN-667: Browser job tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-67: Agent claim generation must be at least 1 [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47)

## Screens

- Handle browser read [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and AI Assistant](fn-tests--cap-262f19d2) [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Traceability

| Item | Code |
|---|---|
| S1 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
| S2 | — [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53) [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51) [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50) [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54) [connectors/crawl.py:824-824](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L824-L824) [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) |
| S3 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| S4 | `get_remote_heavy_guard` [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110) |
| S5 | `_recover_failed_dispatch` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) |
| S6 | `_recover_failed_dispatch` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774) |
| S7 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102) |
| S8 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101) |
| E1 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L98-L99) |
| UC-AUT2-02 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
