# UC-AUT2-02: Recover failed browser read job dispatch

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-02 | Bring a browser read job whose dispatch failed into a recorded failed, uncertain state so its outcome is clear. | User (not determined) | User (not determined) starts "Recover failed browser read job dispatch" on Handle browser read | inferred [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |

- Side effects (conditional): RemoteHeavyGuard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Handle browser read
  participant s1 as System
  participant d1 as Data RemoteHeavyGuard
  participant d2 as Data BrowserReadJob
  participant d3 as Data BrowserReadJob
  participant x1 as POST /jobs/ payload.job_id /event
  a1->>u1: Recover failed browser read job dispatch
  u1->>s1: Recover failed browser read job dispatch
  s1->>s1: checks
  s1->>x1: POST /jobs/ payload.job_id /event
  s1->>d1: reads
  s1->>d2: updates
  Note over d3: status set from request
  opt may update RemoteHeavyGuard
  s1->>d1: updates
  end
  Note over d1: status: active -> uncertain
  s1-->>u1: result
  break rejected
  s1-->>u1: Browser cleanup could not be acknowledg…
  end
  break rejected
  s1-->>u1: Browser job not found
  end
```

[tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Preconditions

- RemoteHeavyGuard state is one of: active, uncertain. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Main Flow

1. User (not determined) starts "recover failed dispatch BrowserReadJob" on Handle browser read. [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)
2. The system checks that the request does not break this rule: Browser cleanup could not be acknowledged; Browser job not found. [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
3. The system sends a job event to the browser service for the job named in the payload. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
4. The system reads the remote heavy job guard. [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110)
5. The system updates the browser read job. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763)
6. The browser read job is set to failed, uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
7. The system may update the remote heavy job guard. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
8. The remote heavy job guard is moved from active, uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Browser cleanup could not be acknowledged" when the browser service does not acknowledge the cancellation cleanup [connectors/crawl.py:835-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L835-L836) | Browser cleanup could not be acknowledged |  | [BR-GEN-2342](fn-rules--cap-gen) |
| E2 | Rejected with "Browser job not found" when the browser job is not found [tools/browser_public.py:760-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L760-L761) | Browser job not found |  | [BR-GEN-3369](fn-rules--cap-gen) |


## Postconditions

- The system sends a job event to the browser service for the job named in the payload. [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490)
- The system updates the browser read job. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763)
- The browser read job is set to failed, uncertain. [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774)
- The system may update the remote heavy job guard. [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102)
- The remote heavy job guard is moved from active, uncertain to uncertain. [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101)

## Business Rules

[BR-AUT2-43](fn-rules--cap-262f19d2), [BR-AUT2-44](fn-rules--cap-262f19d2), [BR-AUT2-47](fn-rules--cap-262f19d2), [BR-GEN-2342](fn-rules--cap-gen), [BR-GEN-292](fn-rules--cap-gen), [BR-GEN-293](fn-rules--cap-gen), [BR-GEN-3369](fn-rules--cap-gen), [BR-GEN-369](fn-rules--cap-gen), [BR-GEN-372](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-432](fn-rules--cap-gen), [BR-GEN-619](fn-rules--cap-gen), [BR-GEN-632](fn-rules--cap-gen), [BR-GEN-667](fn-rules--cap-gen), [BR-GEN-67](fn-rules--cap-gen) [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L503-L503)

## Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729)

## Traceability

| Item | Code |
|---|---|
| S1 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
| S2 | — [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [connectors/crawl.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L65-L65) [connectors/crawl.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L47-L47) [connectors/crawl.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L49-L49) [connectors/crawl.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L53-L53) [connectors/crawl.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L51-L51) [connectors/crawl.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L50-L50) [connectors/crawl.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L54-L54) [connectors/crawl.py:824-824](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L824-L824) [connectors/crawl.py:835-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L835-L836) [tools/browser_public.py:760-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L760-L761) |
| S3 | `_browser_control_callback` [connectors/crawl.py:489-490](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L489-L490) |
| S4 | `get_remote_heavy_guard` [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110) |
| S5 | `_recover_failed_dispatch` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) |
| S6 | `_recover_failed_dispatch` [tools/browser_public.py:763-763](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L763-L763) [tools/browser_public.py:774-774](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L774-L774) |
| S7 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L102) |
| S8 | `mark_remote_heavy_uncertain_in_uow` [heavy_work/remote.py:100-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L100-L101) |
| E1 | `cancel_agent_read` [connectors/crawl.py:835-836](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L835-L836) |
| E2 | `_recover_failed_dispatch` [tools/browser_public.py:760-761](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L760-L761) |
| UC-AUT2-02 | `_recover_failed_dispatch` [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) |
