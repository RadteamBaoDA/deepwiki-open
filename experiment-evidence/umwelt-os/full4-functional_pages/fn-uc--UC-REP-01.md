# UC-REP-01: Resume ConnectorProviderTerms

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-01 | The system creates/updates ConnectorProviderTerms. | OwnerWrite | OwnerWrite chooses "Resume" on Builtin pick step | inferred [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |

- Side effects (conditional): test source read and connector projection carry flags, replay head, ReplayRecord, ConnectorProviderTerms, ConnectorSchedule, connector provisioning [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

> Note: +51 more in the rule catalogue [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)
> Note: flow may be incomplete [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

```mermaid
sequenceDiagram
  participant a1 as OwnerWrite
  participant u1 as UI Builtin pick step
  participant s1 as System
  participant d1 as Data AuthSession , ConnectorSource , Ow…
  participant d2 as Data ConnectorSource
  participant d3 as Data ReplayHead , ReplayRecord
  participant d4 as Data
  a1->>u1: Resume
  u1->>s1: Resume ConnectorProviderTerms
  s1->>s1: checks
  s1->>d1: reads
  opt may create ConnectorSource
  s1->>d2: creates
  end
  Note over d2: status: paused -> active
  opt may update ConnectorSource
  s1->>d2: updates
  end
  s1->>d2: reads
  opt may writes ReplayHead , Replay…
  s1->>d3: writes
  end
  s1->>d4: writes
  opt may update ConnectorSchedule
  s1->>d4: updates
  end
  s1->>d4: reads
  opt may update ConnectorProvisioni…
  s1->>d4: updates
  end
  Note over d4: status set from request
  opt may writes ConnectorSchedule
  s1->>d4: writes
  end
  Note over d4: status set from request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Built-in source not found
  end
  break http exception
  s1-->>u1: http exception
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 21 more exceptions: see table
```

[sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

## Preconditions

- Only OwnerWrite can run this use case. [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)
- test source read and connector projection carry flags status is one of: paused. [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)
- Requires workspace write. [connectors/builtins.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L616-L616)
- The action is enabled only when: busyId !== null. [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

## Main Flow

1. OwnerWrite opens Builtin pick step and chooses "Resume". [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)
2. The system checks that the request does not break this rule: A session digest is required; unsupported MCP collection interval; timezone must be a valid IANA timezone; No connector provisioning state exists. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads Login session, test source read and connector projection carry flags, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
4. The system may create test source read and connector projection carry flags. [connectors/builtins.py:738-753](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L738-L753)
5. test source read and connector projection carry flags changes from paused to active. [connectors/builtins.py:756-756](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L756-L756)
6. The system may update test source read and connector projection carry flags. [connectors/builtins.py:762-769](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L762-L769)
7. The system reads test source read and connector projection carry flags. [connectors/builtins.py:770-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L770-L772)
8. The system recalculates excess, final sequence, floor, schedule interval minutes. [connectors/builtins.py:813-813](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L813-L813) [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
9. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
10. The system creates/updates ConnectorProviderTerms. [connectors/provider_terms.py:234-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L234-L234) [connectors/provider_terms.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L239-L239)
11. The system may update ConnectorSchedule. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)
12. The system reads ConnectorOAuthGrant. [connectors/activation.py:551-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L551-L551)
13. The system may update connector provisioning. [connectors/activation.py:616-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L621)
14. connector provisioning changes to active, native. [connectors/activation.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L616) [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618)
15. The system recalculates interval, interval minutes. [connectors/activation.py:626-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L626-L626) [connectors/scheduler.py:138-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L138-L138)
16. The system may create/update ConnectorSchedule. [connectors/scheduler.py:161-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L161-L169) [connectors/scheduler.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L171-L172)
17. The state of connector provisioning, ConnectorSchedule changes. [connectors/scheduler.py:173-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L173-L176) [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Built-in source not found" when the provider has no catalog specification or is not a built-in provider [connectors/builtins.py:422-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L422-L423) | Built-in source not found |  | [BR-REP-280](fn-rules--cap-323e93ee) |
| E3 | Rejected when the deployment use does not match the provider's eligibility rules [connectors/builtins.py:711-712](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L711-L712) | http exception |  | [BR-REP-165](fn-rules--cap-323e93ee) |
| E4 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E6 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_routes/common.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L60-L61) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E10 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E11 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E12 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E13 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E14 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E15 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E16 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E17 | Rejected with "A detached access fence is required" when an expected access fence is provided that is not a detached access fence value [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) | A detached access fence is required |  | [BR-GEN-1555](fn-rules--cap-gen) |
| E18 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E19 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E20 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E21 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E22 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |

- Internal checks: BR-GEN-3366, BR-GEN-3413 [dashboard/_common.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L102-L103) [dashboard/_common.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L124-L125)

## Postconditions

- The system may create test source read and connector projection carry flags. [connectors/builtins.py:738-753](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L738-L753)
- test source read and connector projection carry flags changes from paused to active. [connectors/builtins.py:756-756](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L756-L756)
- The system may update test source read and connector projection carry flags. [connectors/builtins.py:762-769](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L762-L769)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
- The system creates/updates ConnectorProviderTerms. [connectors/provider_terms.py:234-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L234-L234) [connectors/provider_terms.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L239-L239)
- The system may update ConnectorSchedule. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)
- The system may update connector provisioning. [connectors/activation.py:616-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L621)
- connector provisioning changes to active, native. [connectors/activation.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L616) [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618)
- The system may create/update ConnectorSchedule. [connectors/scheduler.py:161-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L161-L169) [connectors/scheduler.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L171-L172)
- The state of connector provisioning, ConnectorSchedule changes. [connectors/scheduler.py:173-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L173-L176) [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365)

## Business Rules

[BR-GEN-03](fn-rules--cap-gen), [BR-GEN-1173](fn-rules--cap-gen), [BR-GEN-1242](fn-rules--cap-gen), [BR-GEN-1243](fn-rules--cap-gen), [BR-GEN-1316](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1554](fn-rules--cap-gen), [BR-GEN-1555](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1869](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-2062](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2198](fn-rules--cap-gen), [BR-GEN-223](fn-rules--cap-gen), [BR-GEN-225](fn-rules--cap-gen), [BR-GEN-2265](fn-rules--cap-gen), [BR-GEN-2331](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2408](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-289](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3064](fn-rules--cap-gen), [BR-GEN-3174](fn-rules--cap-gen), [BR-GEN-3175](fn-rules--cap-gen), [BR-GEN-3184](fn-rules--cap-gen), [BR-GEN-3201](fn-rules--cap-gen), [BR-GEN-3285](fn-rules--cap-gen), [BR-GEN-3366](fn-rules--cap-gen), [BR-GEN-3413](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3514](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3577](fn-rules--cap-gen), [BR-GEN-361](fn-rules--cap-gen), [BR-GEN-3664](fn-rules--cap-gen), [BR-GEN-3665](fn-rules--cap-gen), [BR-GEN-3667](fn-rules--cap-gen), [BR-GEN-3669](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3730](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-3759](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3842](fn-rules--cap-gen), [BR-GEN-3922](fn-rules--cap-gen), [BR-GEN-3923](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4052](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-46](fn-rules--cap-gen), [BR-GEN-47](fn-rules--cap-gen), [BR-GEN-539](fn-rules--cap-gen), [BR-GEN-540](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-56](fn-rules--cap-gen), [BR-GEN-566](fn-rules--cap-gen), [BR-GEN-567](fn-rules--cap-gen), [BR-GEN-631](fn-rules--cap-gen), [BR-GEN-635](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-728](fn-rules--cap-gen), [BR-GEN-730](fn-rules--cap-gen), [BR-GEN-835](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-GOA-42](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REP-106](fn-rules--cap-323e93ee), [BR-REP-119](fn-rules--cap-323e93ee), [BR-REP-12](fn-rules--cap-323e93ee), [BR-REP-151](fn-rules--cap-323e93ee), [BR-REP-165](fn-rules--cap-323e93ee), [BR-REP-194](fn-rules--cap-323e93ee), [BR-REP-219](fn-rules--cap-323e93ee), [BR-REP-222](fn-rules--cap-323e93ee), [BR-REP-233](fn-rules--cap-323e93ee), [BR-REP-235](fn-rules--cap-323e93ee), [BR-REP-249](fn-rules--cap-323e93ee), [BR-REP-251](fn-rules--cap-323e93ee), [BR-REP-265](fn-rules--cap-323e93ee), [BR-REP-266](fn-rules--cap-323e93ee), [BR-REP-267](fn-rules--cap-323e93ee), [BR-REP-276](fn-rules--cap-323e93ee), [BR-REP-280](fn-rules--cap-323e93ee), [BR-REP-282](fn-rules--cap-323e93ee), [BR-REP-29](fn-rules--cap-323e93ee), [BR-REP-290](fn-rules--cap-323e93ee), [BR-REP-294](fn-rules--cap-323e93ee), [BR-REP-297](fn-rules--cap-323e93ee), [BR-REP-30](fn-rules--cap-323e93ee), [BR-REP-300](fn-rules--cap-323e93ee), [BR-REP-31](fn-rules--cap-323e93ee), [BR-REP-317](fn-rules--cap-323e93ee), [BR-REP-340](fn-rules--cap-323e93ee), [BR-REP-341](fn-rules--cap-323e93ee), [BR-REP-344](fn-rules--cap-323e93ee), [BR-REP-35](fn-rules--cap-323e93ee), [BR-REP-352](fn-rules--cap-323e93ee), [BR-REP-353](fn-rules--cap-323e93ee), [BR-REP-36](fn-rules--cap-323e93ee), [BR-REP-37](fn-rules--cap-323e93ee), [BR-REP-373](fn-rules--cap-323e93ee), [BR-REP-374](fn-rules--cap-323e93ee), [BR-REP-378](fn-rules--cap-323e93ee), [BR-REP-47](fn-rules--cap-323e93ee), [BR-REP-66](fn-rules--cap-323e93ee), [BR-REP-68](fn-rules--cap-323e93ee), [BR-REP-74](fn-rules--cap-323e93ee), [BR-REP-77](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)

## Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

## Open Questions

- +51 more in the rule catalogue [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)
- flow may be incomplete [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95)

## Traceability

| Item | Code |
|---|---|
| S1 | `BuiltinResumeList` [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [service/schemas.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L253-L253) [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [service/schemas.py:254-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L254-L254) [service/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L262-L262) [service/schemas.py:263-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L263-L263) [connectors/mcp.py:108-108](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L108-L108) [connectors/mcp.py:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L116-L116) [connectors/mcp.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L109-L109) [connectors/mcp.py:125-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L125-L125) [connectors/mcp.py:110-110](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/mcp.py#L110-L110) [github/schemas.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L53-L53) [github/schemas.py:45-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/schemas.py#L45-L47) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49) [connectors/provider_terms.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L39-L39) [connectors/builtins.py:685-686](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L685-L686) |
| S3 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) [connectors/builtins.py:732-732](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L732-L732) |
| S4 | `_ensure_active_source` [connectors/builtins.py:738-753](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L738-L753) |
| S5 | `_ensure_active_source` [connectors/builtins.py:756-756](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L756-L756) |
| S6 | `_ensure_active_source` [connectors/builtins.py:762-769](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L762-L769) |
| S7 | `_ensure_active_source` [connectors/builtins.py:770-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L770-L772) |
| S8 | `_desired_configuration` [connectors/builtins.py:813-813](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L813-L813) [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S9 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| S10 | `acknowledge_terms` [connectors/provider_terms.py:234-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L234-L234) [connectors/provider_terms.py:239-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L239-L239) [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287) |
| S11 | `clear_collection_block` [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986) |
| S12 | `_native_credential_error` [connectors/activation.py:551-551](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L551-L551) |
| S13 | `activate_native_in_uow` [connectors/activation.py:616-621](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L621) |
| S14 | `activate_native_in_uow` [connectors/activation.py:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L616-L616) [connectors/activation.py:618-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L618-L618) |
| S15 | `activate_native_in_uow` [connectors/activation.py:626-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/activation.py#L626-L626) [connectors/scheduler.py:138-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L138-L138) |
| S16 | `upsert_schedule` [connectors/scheduler.py:161-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L161-L169) [connectors/scheduler.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L171-L172) |
| S17 | `upsert_schedule` [connectors/scheduler.py:173-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L173-L176) [_routes/common.py:365-365](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L365-L365) |
| E1 | `sendApiRequest` [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) |
| E2 | `_spec` [connectors/builtins.py:422-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L422-L423) |
| E3 | `_require_eligible_use` [connectors/builtins.py:711-712](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/builtins.py#L711-L712) |
| E4 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E5 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E6 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E9 | `_owner_access` [_routes/common.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L60-L61) |
| E10 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E12 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E13 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E14 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E15 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E16 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E17 | `_prepare_access` [workspaces/access.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L260-L261) |
| E18 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E19 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E20 | `lock_account_admission` [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) |
| E21 | `lock_account_admission` [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) |
| E22 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E23 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E24 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E25 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| UC-REP-01 | `BuiltinResumeList.resume` [sources/builtin-sources.tsx:93-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/builtin-sources.tsx#L93-L95) |

> Coverage: the analysed code path for this use case is incomplete.
