# UC-REP-04: POST /github/oauth/callback/{source_id}/github/reconcile/reconnect GithubOAuthGrant

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-04 | The system updates GithubOAuthGrant. | Signed-in user | POST /github/oauth/callback/{source_id}/github/reconcile/reconnect | inferred [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |

- Side effects: GitHub Authorization Coordinator, github o auth operation [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)
- Side effects (conditional): replay head, ReplayRecord [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

> Note: +24 more in the rule catalogue [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

```mermaid
sequenceDiagram
  participant a1 as Signed-in user
  participant s1 as System
  participant d1 as Data AuthSession , Owner
  participant d2 as Data GithubOAuthGrant
  participant d3 as Data GithubOAuthCoordinator , GithubOAu…
  participant d4 as Data
  a1->>s1: POST /github/oauth/callback/ source_id…
  s1->>s1: validates the request
  s1->>s1: checks
  s1->>d1: reads
  s1->>d2: updates
  Note over d2: status set from request
  s1->>d3: updates
  Note over d4: status: any -> acknowledged
  opt may writes ReplayHead , Replay…
  s1->>d4: writes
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
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 21 more exceptions: see table
```

[_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

## Preconditions

- GithubOAuthGrant state is one of: ready, refreshing. [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

## Main Flow

1. A signed-in user submits a request to reconnect GitHub reconciliation for a source. [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)
2. The system checks the entered data (Id must match the required format; Source generation must be at least 1; Require explicit acknowledgement of one owner-wide authorization or refresh operation tombstone.; Source generation has a value limit). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31)
3. The system checks that the request does not break this rule: Require explicit acknowledgement of one owner-wide authorization or refresh operation tombstone.; A valid workspace ID is required; A valid workspace owner is required; A session digest is required; GitHub recovery operation is unavailable; reload connection status. [connectors/models.py:646-649](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L646-L649) [connectors/models.py:650-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L650-L653)
4. The system reads Login session, Account owner. [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263)
5. The system updates the GitHub OAuth grant for the source. [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503)
6. The state of GithubOAuthGrant changes. [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503)
7. The system updates the GitHub authorization coordinator and the GitHub OAuth operation. [_routes/oauth.py:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L506-L506) [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507)
8. The system marks the GitHub OAuth operation as acknowledged. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507)
9. The system calculates the excess, final sequence, and floor values for the reconciliation. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
10. The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E7 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E11 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E12 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E13 | Rejected with "Explicit boolean multi-workspace gate is required" when the explicit multi-workspace gate is not of type bool [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) | Explicit boolean multi-workspace gate is required |  | [BR-GEN-3805](fn-rules--cap-gen) |
| E14 | Rejected with "Discover actor and workspace owner before account admission" when the actor user id is not a positive integer, the account id list is empty or holds more than two accounts, the actor is not among those accounts, or any account id is not a positive integer [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) | Discover actor and workspace owner before account admission |  | [BR-GEN-3776](fn-rules--cap-gen) |
| E15 | Rejected with "Exact actor session must belong to the initial account set" when the number of auth sessions is above 2, or any auth session is not an account session reference or belongs to an account outside the initial account set, or auth sessions are present and none belongs to the acting user [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) | Exact actor session must belong to the initial account set |  | [BR-GEN-1846](fn-rules--cap-gen) |
| E16 | Rejected with "Authentication required" when the current auth session is None, its owner_id is not equal to ref.account_id, or its expires_at is less than or equal to datetime.now(UTC) [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) | Authentication required |  | [BR-GEN-1329](fn-rules--cap-gen) |
| E17 | Rejected with "Authentication required" when the acting user's account is missing [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) | Authentication required |  | [BR-GEN-943](fn-rules--cap-gen) |
| E18 | Rejected with "Authentication required" when the actor is missing [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) | Authentication required |  | [BR-GEN-949](fn-rules--cap-gen) |
| E19 | Rejected with "Workspace not found" when discovered_owner_id is None and the roles are owner [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) | Workspace not found |  | [BR-GEN-1440](fn-rules--cap-gen) |
| E20 | Rejected with "Workspace not found" when the workspace is not found [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) | Workspace not found |  | [BR-GEN-3947](fn-rules--cap-gen) |
| E21 | Rejected with "Workspace not found" when the requested workspace does not exist [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) | Workspace not found |  | [BR-GEN-1619](fn-rules--cap-gen) |
| E22 | Rejected with "Authentication required" when actor_account is None [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) | Authentication required |  | [BR-GEN-952](fn-rules--cap-gen) |
| E23 | Rejected with "Workspace not found" when the workspace owner user id differs from the discovered owner id, the workspace is not the default, the owner account is None, the owner account default workspace id differs from the workspace id, the owner membership is None, the owner membership role is not "owner", the owner membership owner user id differs from the discovered owner id, the owner membership revision is zero or less, or the actor membership is None [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) | Workspace not found |  | [BR-GEN-3948](fn-rules--cap-gen) |
| E24 | Rejected with "Workspace not found" when the acting user's membership role is neither owner nor member, its revision is not positive, or its owner link is inconsistent with that role [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) | Workspace not found |  | [BR-GEN-957](fn-rules--cap-gen) |
| E25 | Rejected with "Workspace membership changed" when the acting user's membership role differs from the role in the scope [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) | Workspace membership changed |  | [BR-GEN-956](fn-rules--cap-gen) |


## Postconditions

- The system updates the GitHub OAuth grant for the source. [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503)
- The state of GithubOAuthGrant changes. [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503)
- The system updates the GitHub authorization coordinator and the GitHub OAuth operation. [_routes/oauth.py:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L506-L506) [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507)
- The system marks the GitHub OAuth operation as acknowledged. [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507)
- The system may create/delete/update replay head, ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

[BR-AIS-23](fn-rules--cap-f165507e), [BR-GEN-07](fn-rules--cap-gen), [BR-GEN-1329](fn-rules--cap-gen), [BR-GEN-1440](fn-rules--cap-gen), [BR-GEN-1533](fn-rules--cap-gen), [BR-GEN-1605](fn-rules--cap-gen), [BR-GEN-1606](fn-rules--cap-gen), [BR-GEN-1619](fn-rules--cap-gen), [BR-GEN-1674](fn-rules--cap-gen), [BR-GEN-1754](fn-rules--cap-gen), [BR-GEN-1763](fn-rules--cap-gen), [BR-GEN-1765](fn-rules--cap-gen), [BR-GEN-1846](fn-rules--cap-gen), [BR-GEN-1897](fn-rules--cap-gen), [BR-GEN-2050](fn-rules--cap-gen), [BR-GEN-214](fn-rules--cap-gen), [BR-GEN-2340](fn-rules--cap-gen), [BR-GEN-2488](fn-rules--cap-gen), [BR-GEN-2505](fn-rules--cap-gen), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-2997](fn-rules--cap-gen), [BR-GEN-3027](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3776](fn-rules--cap-gen), [BR-GEN-3803](fn-rules--cap-gen), [BR-GEN-3805](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3931](fn-rules--cap-gen), [BR-GEN-3947](fn-rules--cap-gen), [BR-GEN-3948](fn-rules--cap-gen), [BR-GEN-3961](fn-rules--cap-gen), [BR-GEN-4245](fn-rules--cap-gen), [BR-GEN-4249](fn-rules--cap-gen), [BR-GEN-4251](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4396](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-4425](fn-rules--cap-gen), [BR-GEN-558](fn-rules--cap-gen), [BR-GEN-586](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-84](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-GEN-857](fn-rules--cap-gen), [BR-GEN-937](fn-rules--cap-gen), [BR-GEN-941](fn-rules--cap-gen), [BR-GEN-943](fn-rules--cap-gen), [BR-GEN-949](fn-rules--cap-gen), [BR-GEN-952](fn-rules--cap-gen), [BR-GEN-954](fn-rules--cap-gen), [BR-GEN-955](fn-rules--cap-gen), [BR-GEN-956](fn-rules--cap-gen), [BR-GEN-957](fn-rules--cap-gen), [BR-GEN-958](fn-rules--cap-gen), [BR-GEN-963](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-OWN-25](fn-rules--cap-9056fbe1), [BR-REP-01](fn-rules--cap-323e93ee), [BR-REP-188](fn-rules--cap-323e93ee), [BR-REP-195](fn-rules--cap-323e93ee), [BR-REP-196](fn-rules--cap-323e93ee), [BR-REP-296](fn-rules--cap-323e93ee), [BR-REP-305](fn-rules--cap-323e93ee), [BR-REP-361](fn-rules--cap-323e93ee), [BR-REP-362](fn-rules--cap-323e93ee), [BR-REP-383](fn-rules--cap-323e93ee), [BR-REP-80](fn-rules--cap-323e93ee), [BR-WOR-01](fn-rules--cap-eeecd959) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70)

## Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

## Open Questions

- +24 more in the rule catalogue [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417)

## Traceability

| Item | Code |
|---|---|
| S1 | `acknowledge_github_reconnect` [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
| S2 | — [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [connectors/collection_schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/collection_schemas.py#L31-L31) [connectors/native_fetch.py:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/native_fetch.py#L70-L70) [_routes/common.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L131-L131) [ingestion/_event_handlers.py:235-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_event_handlers.py#L235-L235) |
| S3 | — [connectors/models.py:646-649](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L646-L649) [connectors/models.py:650-653](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/models.py#L650-L653) [_routes/common.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L131-L131) [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [_routes/oauth.py:441-451](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L441-L451) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S4 | `lock_account_admission` [auth/public.py:250-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L250-L256) [auth/public.py:258-263](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L258-L263) [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `acknowledge_github_reconnect` [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503) |
| S6 | `acknowledge_github_reconnect` [_routes/oauth.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L503-L503) |
| S7 | `acknowledge_github_reconnect` [_routes/oauth.py:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L506-L506) [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| S8 | `acknowledge_github_reconnect` [_routes/oauth.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L507-L507) |
| S9 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S10 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| E1 | `AccessFence.__post_init__` [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) |
| E2 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E3 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E4 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E5 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) |
| E6 | `_admit` [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70) |
| E7 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E8 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E9 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| E10 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E11 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E12 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E13 | `_prepare_access` [workspaces/access.py:258-259](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L258-L259) |
| E14 | `lock_account_admission` [auth/public.py:232-240](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L232-L240) |
| E15 | `lock_account_admission` [auth/public.py:241-249](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L241-L249) |
| E16 | `lock_account_admission` [auth/public.py:264-269](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L264-L269) |
| E17 | `lock_account_admission` [auth/public.py:278-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L278-L279) |
| E18 | `_prepare_access` [workspaces/access.py:299-300](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L299-L300) |
| E19 | `_prepare_access` [workspaces/access.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L310-L311) |
| E20 | `lock_workspace_memberships` [workspaces/access.py:51-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L51-L52) |
| E21 | `_prepare_access` [workspaces/access.py:332-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L332-L333) |
| E22 | `_check_access` [workspaces/access.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L160-L161) |
| E23 | `_check_access` [workspaces/access.py:192-203](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L192-L203) |
| E24 | `_check_access` [workspaces/access.py:204-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L204-L216) |
| E25 | `_check_access` [workspaces/access.py:224-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/access.py#L224-L225) |
| UC-REP-04 | `acknowledge_github_reconnect` [_routes/oauth.py:416-417](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L416-L417) |
