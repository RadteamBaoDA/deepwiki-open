# UC-AUT2-07: Record browser job event

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-AUT2-07 | Allow an authenticated browser service to report an event for a queued browser read job, so the job can move into running only when the request and its authority checks pass. | Signed-in user | POST /api/v1/browser-control/jobs/{job_id}/event | inferred [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |

- Side effects (conditional): RemoteHeavyGuard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , Owner , RemoteHeavyG…
  participant d2 as Data RemoteHeavyGuard
  participant d3 as Data BrowserReadJob
  a1->>s1: Record browser job event
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  opt may create RemoteHeavyGuard
  s1->>d2: creates
  end
  Note over d2: status: any -> active
  s1->>d3: updates
  Note over d3: status: queued -> running
  s1->>d2: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: Browser service authentication required
  end
  break rejected
  s1-->>a1: Browser job authentication required
  end
  break rejected
  s1-->>a1: Browser job authority is stale
  end
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  Note over s1: 16 more exceptions: see table
```

[tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Preconditions

- BrowserReadJob status is one of: queued. [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Main Flow

1. A signed-in user submits an event for a browser control job. [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)
2. The system validates the event input, including that max pages is between 1 and 3, that claim generation and source generation are at least 1, and that the actual pages, request ordinal, result hash, terms version, and identifiers are within their allowed limits and required formats. [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44)
3. The system checks that the request does not break this rule: Browser service authentication required; Browser job authentication required; Browser job authority is stale. [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44)
4. The system reads Login session, Account owner, RemoteHeavyGuard. [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system may create a remote heavy guard for the browser job. [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82)
6. The system sets the remote heavy guard to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80)
7. The system updates the browser read job. [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249)
8. The system moves the browser read job from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248)
9. The system reads the remote heavy guard again to confirm its state. [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Browser service authentication required" when the settings are not valid application settings or the browser service shared-secret authorization check fails [tools/browser_control.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L387-L390) | Browser service authentication required |  | [BR-AUT2-25](fn-rules--cap-262f19d2) |
| E2 | Rejected with "Browser job authentication required" when the job token is missing, is not 64 characters long, or contains characters other than lowercase hexadecimal digits [tools/browser_control.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L391-L392) | Browser job authentication required |  | [BR-AUT2-27](fn-rules--cap-262f19d2) |
| E3 | Rejected with "Browser job authority is stale" when the browser job is not found [tools/browser_control.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L402-L403) | Browser job authority is stale |  | [BR-AUT2-13](fn-rules--cap-262f19d2) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E9 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E10 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the configured multi-workspace feature flag is not a boolean value [tools/browser_public.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L64-L65) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-3806](fn-rules--cap-gen) |
| E11 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E13 | Rejected with "An explicit Agents workspace scope is required" when the agents workspace scope is neither a workspace context nor an internal job scope [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) | An explicit Agents workspace scope is required |  | [BR-GEN-1755](fn-rules--cap-gen) |
| E14 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E15 | Rejected with "Browser job was already claimed" when job cancellation has been requested, the job status is not "queued", the job already has a service instance, the request ordinal is not 0, a target URL is already set, actual pages or actual bytes are not 0, or a result hash is already set [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230) | Browser job was already claimed |  | [BR-AUT2-38](fn-rules--cap-262f19d2) |
| E16 | Rejected with "Browser network capability is unverified" when the browser network capability is unverified [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232) | Browser network capability is unverified |  | [BR-AUT2-18](fn-rules--cap-262f19d2) |
| E17 | Rejected with "Browser job authority was revoked" when the browser job authority is not currently valid [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236) | Browser job authority was revoked |  | [BR-AUT2-39](fn-rules--cap-262f19d2) |
| E18 | Rejected with "Remote heavy operation identity conflict" when the remote job's service instance, remote job reference, or nonce hash differs from the stored identity [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88) | Remote heavy operation identity conflict |  | [BR-AUT2-37](fn-rules--cap-262f19d2) |
| E19 | Rejected with "Browser remote guard is not active" when the browser remote guard does not accept this event for the job [tools/browser_control.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L372-L373) | Browser remote guard is not active |  | [BR-AUT2-19](fn-rules--cap-262f19d2) |
| E20 | If Browser job max pages is invalid, the system shows "Browser request arguments are invalid". [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) | Browser request arguments are invalid |  | [BR-GEN-374](fn-rules--cap-gen) |


## Postconditions

- The system may create a remote heavy guard for the browser job. [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82)
- The system sets the remote heavy guard to active. [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80)
- The system updates the browser read job. [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249)
- The system moves the browser read job from queued to running. [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248)

## Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-AUT-209](fn-rules--cap-5fb87755), [BR-AUT2-01](fn-rules--cap-262f19d2), [BR-AUT2-02](fn-rules--cap-262f19d2), [BR-AUT2-05](fn-rules--cap-262f19d2), [BR-AUT2-06](fn-rules--cap-262f19d2), [BR-AUT2-13](fn-rules--cap-262f19d2), [BR-AUT2-18](fn-rules--cap-262f19d2), [BR-AUT2-19](fn-rules--cap-262f19d2), [BR-AUT2-25](fn-rules--cap-262f19d2), [BR-AUT2-27](fn-rules--cap-262f19d2), [BR-AUT2-37](fn-rules--cap-262f19d2), [BR-AUT2-38](fn-rules--cap-262f19d2), [BR-AUT2-39](fn-rules--cap-262f19d2), [BR-AUT2-45](fn-rules--cap-262f19d2), [BR-AUT2-46](fn-rules--cap-262f19d2), [BR-CONN-71](fn-rules--cap-6ca3832b), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1755](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-368](fn-rules--cap-gen), [BR-GEN-371](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-3806](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-4325](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-626](fn-rules--cap-gen), [BR-GEN-667](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GOA-04](fn-rules--cap-3f0d8680), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-165](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-REP-377](fn-rules--cap-323e93ee) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

## Test Scenarios

- [Test Scenarios: Manage connected sources and knowledge workspace](fn-tests--cap-262f19d2) [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378)

## Traceability

| Item | Code |
|---|---|
| S1 | `browser_control_event` [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| S2 | — [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) [tools/browser.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L367-L367) [settings/provider-review.tsx:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/provider-review.tsx#L91-L91) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) |
| S3 | — [tools/browser_control.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L48-L48) [tools/browser_control.py:44-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L44-L44) [tools/browser_control.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L46-L46) [tools/browser_control.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L50-L50) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [tools/browser_control.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L387-L390) [tools/browser_control.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L391-L392) [tools/browser_control.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L402-L403) |
| S4 | `revalidate_account_session` [auth/public.py:141-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L141-L147) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [heavy_work/remote.py:72-72](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L72-L72) |
| S5 | `register_remote_heavy_in_uow` [heavy_work/remote.py:74-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L74-L82) |
| S6 | `register_remote_heavy_in_uow` [heavy_work/remote.py:80-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L80-L80) |
| S7 | `_event_register` [tools/browser_control.py:247-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L247-L249) |
| S8 | `_event_register` [tools/browser_control.py:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L248-L248) |
| S9 | `get_remote_heavy_guard` [heavy_work/remote.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L110-L110) |
| E1 | `browser_control_event` [tools/browser_control.py:387-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L387-L390) |
| E2 | `browser_control_event` [tools/browser_control.py:391-392](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L391-L392) |
| E3 | `browser_control_event` [tools/browser_control.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L402-L403) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E7 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E8 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E9 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E10 | `_job_authority` [tools/browser_public.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L64-L65) |
| E11 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E12 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E13 | `admit` [agents/access.py:46-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L46-L47) |
| E14 | `admit` [agents/access.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/access.py#L48-L49) |
| E15 | `_event_register` [tools/browser_control.py:220-230](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L220-L230) |
| E16 | `_event_register` [tools/browser_control.py:231-232](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L231-L232) |
| E17 | `_event_register` [tools/browser_control.py:233-236](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L233-L236) |
| E18 | `register_remote_heavy_in_uow` [heavy_work/remote.py:83-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/heavy_work/remote.py#L83-L88) |
| E19 | `_dispatch_control_event` [tools/browser_control.py:372-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L372-L373) |
| E20 | — [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) |
| UC-AUT2-07 | `browser_control_event` [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
