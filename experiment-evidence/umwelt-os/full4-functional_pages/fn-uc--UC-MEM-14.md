# UC-MEM-14: POST /api/v1/memories/{memory_id}/supersede Memory

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-MEM-14 | The system creates/updates Memory. | User with account write and default workspace write access | POST /api/v1/memories/{memory_id}/supersede | inferred [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |

- Side effects (conditional): replay head, ReplayRecord [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)

> Note: +26 more in the rule catalogue [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)

```mermaid
sequenceDiagram
  participant a1 as User with account write and default wor…
  participant s1 as System
  participant d1 as Data Memory
  participant d2 as Data Memory
  participant d3 as Data ReplayHead , ReplayRecord
  a1->>s1: POST /api/v1/memories/ memory_id /super…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: writes
  Note over d2: status: any -> superseded
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  Note over s1: 21 more exceptions: see table
```

[memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)

## Preconditions

- Requires account write, default workspace write. [memory/routes.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L257-L257) [memory/routes.py:259-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L259-L259)

## Main Flow

1. User with account write and default workspace write access calls POST /api/v1/memories/{memory_id}/supersede. [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)
2. The system checks the entered data (Id must match the required format; Confidence has a value limit; New content must be at least 1 characters long; Reason must be at least 1 characters long; Reason must be at most 300; Reason must be at least 1; correctionReasonRequired; Reason must be at most 300 characters long; reason cannot be blank; Reason is required; Extraction membership values are invalid; score must be finite and between 0 and 1; Owner action reason must contain 1 to 300 characters). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [memory/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L71-L71)
3. The system checks that the request does not break this rule: Memory evidence changed while it was being superseded; Memory evidence is removed or unavailable; Memory not found. [memory/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L71-L71) [memory/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L68-L68)
4. The system creates/updates Memory. [memory/_service.py:638-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L638-L639) [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)
5. Memory changes to superseded. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)
6. The system recalculates excess, final sequence, floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
7. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E4 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E5 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E6 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E10 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E12 | Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope types for the owning domain [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) | An explicit &lt;label&gt; scope is required |  | [BR-GEN-1759](fn-rules--cap-gen) |
| E13 | Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag is checked and its configured value is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) | The configured multi-workspace feature flag must be a boolean |  | [BR-GEN-1194](fn-rules--cap-gen) |
| E15 | Rejected with "Memory provenance is not verifiable" when the memory provenance is not a dictionary [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) | Memory provenance is not verifiable |  | [BR-MEM-67](fn-rules--cap-76e1076d) |
| E16 | Rejected with "Memory provenance contains unsupported copied fields" when copy evidence is required and the memory provenance contains fields beyond the allowed conversation, message, source, document, document version, chunk and origin references [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) | Memory provenance contains unsupported copied fields |  | [BR-MEM-116](fn-rules--cap-76e1076d) |
| E17 | Rejected with "Memory source provenance is not verifiable" when a source identifier is supplied but cannot be verified as a valid source identifier [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) | Memory source provenance is not verifiable |  | [BR-MEM-129](fn-rules--cap-76e1076d) |
| E18 | Rejected with "Memory copied-content evidence is not verifiable" when copied-content evidence is required and neither the document nor the chat evidence is verifiable [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) | Memory copied-content evidence is not verifiable |  | [BR-MEM-115](fn-rules--cap-76e1076d) |
| E19 | Rejected with "Memory evidence changed while it was being superseded" when the memory evidence provenance differs from the hinted provenance [memory/_service.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L634-L635) | Memory evidence changed while it was being superseded |  | [BR-MEM-98](fn-rules--cap-76e1076d) |
| E20 | Rejected with "A typed replay scope is required" when the access scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) | A typed replay scope is required |  | [BR-GEN-1754](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace owner required" when the caller is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) | Workspace owner required |  | [BR-GEN-1763](fn-rules--cap-gen) |
| E22 | Rejected with "Actual configured flag and original access fence are required" when the configured multi-workspace flag is not of type bool or the access fence is not an access fence instance [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) | Actual configured flag and original access fence are required |  | [BR-GEN-3803](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace access fence changed" when the access fence's workspace, user, or membership revision does not match the scope or the acting user [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) | Workspace access fence changed |  | [BR-GEN-937](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace access fence changed" when the workspace access fence read now differs from the access fence held by the request [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) | Workspace access fence changed |  | [BR-GEN-963](fn-rules--cap-gen) |
| E25 | Rejected with "Replay batch exceeds its event limit" when the replay batch contains more drafts than the maximum replay batch size [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) | Replay batch exceeds its event limit |  | [BR-GEN-1897](fn-rules--cap-gen) |


## Postconditions

- The system creates/updates Memory. [memory/_service.py:638-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L638-L639) [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)
- Memory changes to superseded. [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

[BR-AUT-03](fn-rules--cap-5fb87755), [BR-AUT-36](fn-rules--cap-5fb87755), [BR-GEN-1194](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1759](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2521](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-504](fn-rules--cap-gen), [BR-GEN-506](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-MEM-05](fn-rules--cap-76e1076d), [BR-MEM-108](fn-rules--cap-76e1076d), [BR-MEM-109](fn-rules--cap-76e1076d), [BR-MEM-112](fn-rules--cap-76e1076d), [BR-MEM-115](fn-rules--cap-76e1076d), [BR-MEM-116](fn-rules--cap-76e1076d), [BR-MEM-117](fn-rules--cap-76e1076d), [BR-MEM-126](fn-rules--cap-76e1076d), [BR-MEM-129](fn-rules--cap-76e1076d), [BR-MEM-137](fn-rules--cap-76e1076d), [BR-MEM-23](fn-rules--cap-76e1076d), [BR-MEM-29](fn-rules--cap-76e1076d), [BR-MEM-51](fn-rules--cap-76e1076d), [BR-MEM-53](fn-rules--cap-76e1076d), [BR-MEM-58](fn-rules--cap-76e1076d), [BR-MEM-67](fn-rules--cap-76e1076d), [BR-MEM-84](fn-rules--cap-76e1076d), [BR-MEM-90](fn-rules--cap-76e1076d), [BR-MEM-91](fn-rules--cap-76e1076d), [BR-MEM-92](fn-rules--cap-76e1076d), [BR-MEM-93](fn-rules--cap-76e1076d), [BR-MEM-94](fn-rules--cap-76e1076d), [BR-MEM-95](fn-rules--cap-76e1076d), [BR-MEM-96](fn-rules--cap-76e1076d), [BR-MEM-98](fn-rules--cap-76e1076d), [BR-MEM-99](fn-rules--cap-76e1076d), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-04](fn-rules--cap-5762cd69), [BR-REL-06](fn-rules--cap-5762cd69) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)

## Test Scenarios

- [Test Scenarios: Owner-scoped selective memory and privacy management](fn-tests--cap-76e1076d) [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)

## Open Questions

- +26 more in the rule catalogue [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253)

## Traceability

| Item | Code |
|---|---|
| S1 | — [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [memory/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L71-L71) [memory/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L68-L68) [memory/schemas.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L70-L70) [knowledge/entity-detail-schemas.ts:10-10](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-schemas.ts#L10-L10) [knowledge/entity-detail-schemas.ts:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-schemas.ts#L14-L14) [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-review-card.tsx:23-23](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L23-L23) [knowledge/entity-detail-schemas.ts:7-7](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-schemas.ts#L7-L7) [knowledge/entity-detail-schemas.ts:16-16](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-schemas.ts#L16-L16) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120) [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [knowledge/entity-review-card.tsx:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L321-L321) [knowledge/entity-detail-schemas.ts:19-19](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-schemas.ts#L19-L19) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257) [knowledge/entity-list.tsx:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L40-L40) [knowledge/entity-detail-view.tsx:1080-1080](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1080-L1080) [entities/_reads.py:151-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_reads.py#L151-L152) |
| S3 | — [memory/schemas.py:71-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L71-L71) [memory/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L68-L68) [memory/schemas.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L70-L70) [memory/_service.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L634-L635) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) [memory/_service.py:663-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L663-L664) [memory/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L279-L280) |
| S4 | `supersede_memory` [memory/_service.py:638-639](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L638-L639) [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
| S5 | `supersede_memory` [memory/_service.py:642-642](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L642-L642) |
| S6 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S7 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E12 | `require_owner_scope` [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50) |
| E13 | `admit_scope` [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) |
| E14 | `admit_scope` [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99) |
| E15 | `_lock_live_provenance_evidence` [memory/_privacy_cleanup.py:287-288](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L287-L288) |
| E16 | `_lock_live_provenance_evidence` [memory/_privacy_cleanup.py:290-299](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L290-L299) |
| E17 | `_lock_source_or_document_evidence` [memory/_privacy_cleanup.py:175-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L175-L176) |
| E18 | `_lock_live_provenance_evidence` [memory/_privacy_cleanup.py:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_privacy_cleanup.py#L308-L309) |
| E19 | `supersede_memory` [memory/_service.py:634-635](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/_service.py#L634-L635) |
| E20 | `_validate_replay_fence` [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523) |
| E21 | `_validate_replay_fence` [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525) |
| E22 | `_validate_replay_fence` [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) |
| E23 | `_validate_replay_fence` [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534) |
| E24 | `_validate_replay_fence` [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541) |
| E25 | `commit_with_replay` [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932) |
| UC-MEM-14 | `supersede_memory` [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
