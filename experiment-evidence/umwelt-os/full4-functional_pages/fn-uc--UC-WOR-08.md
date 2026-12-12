# UC-WOR-08: every thirty seconds Account Deletion Request

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-WOR-08 | The system deletes Account Deletion Request. | Timer | every thirty seconds | inferred [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |

- Side effects: Account owner, Login session, Linked Google Account [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- Side effects (conditional): GithubOAuthGrant, RemoteHeavyGuard, table_name, TranslationSettingsRecord, WorkspaceShare, WorkspaceMembership, WorkspaceInvitation, Workspace [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

> Note: +25 more in the rule catalogue [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
> Note: flow may be incomplete [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data AccountDeletionOperation
  participant d2 as Data Owner
  participant d3 as Data AISettingsRecord , GithubOAuthGran…
  participant d4 as Data
  participant x1 as DELETE /applications/ client_id /grant…
  a1->>s1: every thirty seconds Account Deletion R…
  s1->>d1: deletes
  s1->>s1: checks
  s1->>d2: reads
  Note over d1: status: any -> running
  s1->>d3: reads
  s1->>x1: DELETE /applications/ client_id /grant…
  opt may update GithubOAuthGrant
  s1->>d4: updates
  end
  s1->>d4: reads
  opt may writes RemoteHeavyGuard ,…
  s1->>d4: writes
  end
  Note over d4: status set from request
  s1->>d2: reads
  opt may delete WorkspaceInvitation…
  s1->>d4: deletes
  end
  s1->>d4: reads
  s1->>d2: updates
  opt may delete Workspace , Workspa…
  s1->>d4: deletes
  end
  s1->>d4: deletes
  Note over d4: status set from request
  s1->>d1: updates
  Note over d1: status: queued -> failed
  s1->>d1: updates
  s1-->>a1: result
  break rejected
  s1-->>a1: invariant violated operation.account_id…
  end
  break rejected
  s1-->>a1: Account erasure scope is not authorized
  end
  break http exception
  s1-->>a1: http exception
  end
  break rejected
  s1-->>a1: Browser download limit exceeded
  end
  Note over s1: 21 more exceptions: see table
```

[auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Preconditions

- Account Deletion Request status is one of: queued, running. [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Main Flow

1. The system runs the scheduled job (every thirty seconds). [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
2. The system deletes Account Deletion Request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
3. The system checks that the request does not break this rule: invariant violated: operation.account_id and operation.workspace_id must not be None; Account erasure scope is not authorized; Account deletion lock connection changed. [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36)
4. The system reads Account owner. [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34)
5. Account Deletion Request changes to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
6. The system reads AISettingsRecord, GithubOAuthGrant, Linked Google Account, Account owner. [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76)
7. The system calls DELETE /applications/{client_id}/grant, GET /api/v1/workflows, GET /api/v1/workflows/{workflow_id}. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
8. The system may update GithubOAuthGrant. [connectors/erasure.py:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L457-L457)
9. The system reads BrowserReadJob, Document, DocumentCleanupOperation, RemoteHeavyGuard. [documents/erasure.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/erasure.py#L52-L59) [documents/erasure.py:60-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/erasure.py#L60-L67)
10. The system may delete/update RemoteHeavyGuard, TranslationSettingsRecord, table_name. [tools/erasure.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/erasure.py#L59-L63) [core/erasure_sql.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/erasure_sql.py#L102-L102)
11. The state of TranslationSettingsRecord changes. [settings/erasure.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/erasure.py#L46-L46)
12. The system reads Account owner. [workspaces/erasure.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L30-L30)
13. The system may delete WorkspaceInvitation, WorkspaceMembership, WorkspaceShare. [workspaces/erasure.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L31-L33) [workspaces/erasure.py:34-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L34-L39)
14. The system reads Translation Admission Slot, TranslationSettingsRecord, table. [core/erasure_sql.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/erasure_sql.py#L147-L148) [translations/erasure.py:58-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L58-L71)
15. The system updates Account owner. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37)
16. The system may delete Workspace, WorkspaceInvitation, WorkspaceMembership, WorkspaceShare. [workspaces/erasure.py:60-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L60-L62) [workspaces/erasure.py:63-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L63-L65)
17. The system deletes Login session, Linked Google Account, Account owner. [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40) [auth/deletion_worker.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L41-L41)
18. Account Deletion Request changes to complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
19. The system updates Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
20. Account Deletion Request changes from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
21. The system updates Account Deletion Request. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)
22. The system recalculates operation next attempt at. [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "invariant violated: operation.account_id and operation.workspace_id must not be None" when the account deletion operation has no account identifier or no workspace identifier [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) | invariant violated: operation.account_id and operation.workspace_id must not be None |  | [BR-WOR-50](fn-rules--cap-eeecd959) |
| E2 | Rejected with "Account erasure scope is not authorized" when the account erasure operation or owner is missing, or the owner's account state is not disabled [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) | Account erasure scope is not authorized |  | [BR-WOR-48](fn-rules--cap-eeecd959) |
| E3 | Rejected when no workspace is found for the account [workspaces/public.py:1085-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1085-L1086) | http exception |  | [BR-WOR-80](fn-rules--cap-eeecd959) |
| E4 | Rejected with "Browser download limit exceeded" when the accumulated byte count is greater than the maximum allowed [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E5 | Rejected with "Account erasure scope is not authorized" when the workspace differs from the account erasure scope's workspace [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) | Account erasure scope is not authorized |  | [BR-WOR-81](fn-rules--cap-eeecd959) |
| E6 | Rejected with "GitHub grant revocation requires original app/token proof" when the grant has no app identifier, its app identifier differs from the configured GitHub app, or it has no encrypted tokens [connectors/erasure.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L181-L182) | GitHub grant revocation requires original app/token proof |  | [BR-WOR-38](fn-rules--cap-eeecd959) |
| E7 | Rejected with "Stored GitHub grant binding is invalid" when the stored binding does not match the source, operation, generation and revision, or the stored tokens are not a dictionary [github/oauth.py:78-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L78-L86) | Stored GitHub grant binding is invalid |  | [BR-GEN-834](fn-rules--cap-gen) |
| E8 | Rejected with "GitHub revoke token is unavailable" when the GitHub revoke token is missing, is not text, or is empty [connectors/erasure.py:192-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L192-L193) | GitHub revoke token is unavailable |  | [BR-WOR-16](fn-rules--cap-eeecd959) |
| E9 | Rejected with "Unsettled n8n transport prevents account erasure" when the step is not a lookup and its retained effect result is missing, lacks the "retained_effect_access_revoked" disposition, or has an outcome other than "known_success", "known_rejection", or "not_sent" [connectors/erasure.py:90-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L90-L95) | Unsettled n8n transport prevents account erasure |  | [BR-WOR-64](fn-rules--cap-eeecd959) |
| E10 | Rejected with "Settled n8n creation requires its exact remote ID" when the outcome is a known success for a create step but no remote ID is returned [connectors/erasure.py:97-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L97-L103) | Settled n8n creation requires its exact remote ID |  | [BR-WOR-60](fn-rules--cap-eeecd959) |
| E11 | Rejected with "Invalid n8n cleanup result ID" when the remote ID is present and is not a non-empty text value of at most 128 characters [connectors/erasure.py:104-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L104-L107) | Invalid n8n cleanup result ID |  | [BR-WOR-58](fn-rules--cap-eeecd959) |
| E12 | Rejected with "n8n credential endpoint lineage requires operator reconciliation" when the row has liability from a credential, target, or settled remote ID and its n8n service URL is missing or its endpoint identity does not match the endpoint [connectors/erasure.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L281-L284) | n8n credential endpoint lineage requires operator reconciliation |  | [BR-WOR-23](fn-rules--cap-eeecd959) |
| E13 | Rejected with "n8n cleanup requires its API key" when the n8n API key is missing [connectors/erasure.py:354-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L354-L355) | n8n cleanup requires its API key |  | [BR-WOR-42](fn-rules--cap-eeecd959) |
| E14 | Rejected with "n8n workflow lookup returned an invalid list" when the workflow list returned by the n8n lookup is not a list [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325) | n8n workflow lookup returned an invalid list |  | [BR-GEN-2767](fn-rules--cap-gen) |
| E15 | Rejected with "n8n workflow lookup exceeded its pagination bound" when the page number equals 19 [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335) | n8n workflow lookup exceeded its pagination bound |  | [BR-GEN-3032](fn-rules--cap-gen) |
| E16 | Rejected with "n8n workflow response is invalid" when the workflow response is not a JSON object [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) | n8n workflow response is invalid |  | [BR-GEN-2601](fn-rules--cap-gen) |
| E17 | Rejected with "Peer n8n endpoint lineage requires operator reconciliation" when the endpoints list has more than 100 entries or any endpoint value is None [connectors/erasure.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L117-L118) | Peer n8n endpoint lineage requires operator reconciliation |  | [BR-WOR-28](fn-rules--cap-eeecd959) |
| E18 | Rejected with "GitHub grant revocation was not confirmed" when the response status code is not 204 [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193) | GitHub grant revocation was not confirmed |  | [BR-GEN-3297](fn-rules--cap-gen) |
| E19 | Rejected with "Graph erasure requires graph connection settings" when the graph host or graph username is missing [temporal/erasure.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L122-L123) | Graph erasure requires graph connection settings |  | [BR-WOR-46](fn-rules--cap-eeecd959) |
| E20 | Rejected with "Graph partition erasure uniqueness is not confirmed" when the partition erasure uniqueness check does not return exactly one row or its found count is not an integer of at least 1 [temporal/graph_fence.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/graph_fence.py#L40-L41) | Graph partition erasure uniqueness is not confirmed |  | [BR-WOR-30](fn-rules--cap-eeecd959) |
| E21 | Rejected with "Graph erasure fence was not confirmed" when the graph erasure fence result is missing or is not confirmed as erased [temporal/erasure.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L148-L149) | Graph erasure fence was not confirmed |  | [BR-WOR-21](fn-rules--cap-eeecd959) |
| E22 | Rejected with "Graph edge deletion omitted its count" when the edge deletion returns no removal count [temporal/erasure.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L65-L66) | Graph edge deletion omitted its count |  | [BR-WOR-19](fn-rules--cap-eeecd959) |
| E23 | Rejected with "Graph partition has a foreign relationship" when a foreign relationship is found in the graph partition [temporal/erasure.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L162-L163) | Graph partition has a foreign relationship |  | [BR-WOR-12](fn-rules--cap-eeecd959) |
| E24 | Rejected with "Graph node deletion omitted its count" when the node deletion result has no count record [temporal/erasure.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L87-L88) | Graph node deletion omitted its count |  | [BR-WOR-32](fn-rules--cap-eeecd959) |
| E25 | Rejected with "Graph partition erasure not confirmed" when the post-erasure check returns no record or reports the partition as still found [temporal/erasure.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L176-L177) | Graph partition erasure not confirmed |  | [BR-WOR-57](fn-rules--cap-eeecd959) |

- Internal checks: BR-WOR-29, BR-WOR-40, BR-WOR-54, BR-WOR-67, BR-WOR-75, BR-WOR-77, BR-WOR-83 [auth/deletion_auxiliary.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L94-L95) [connectors/n8n.py:39-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L39-L40)

## Postconditions

- The system deletes Account Deletion Request. [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184)
- Account Deletion Request changes to running. [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96)
- The system calls DELETE /applications/{client_id}/grant, GET /api/v1/workflows, GET /api/v1/workflows/{workflow_id}. [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344)
- The system may update GithubOAuthGrant. [connectors/erasure.py:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L457-L457)
- The system may delete/update RemoteHeavyGuard, TranslationSettingsRecord, table_name. [tools/erasure.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/erasure.py#L59-L63) [core/erasure_sql.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/erasure_sql.py#L102-L102)
- The state of TranslationSettingsRecord changes. [settings/erasure.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/erasure.py#L46-L46)
- The system may delete WorkspaceInvitation, WorkspaceMembership, WorkspaceShare. [workspaces/erasure.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L31-L33) [workspaces/erasure.py:34-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L34-L39)
- The system updates Account owner. [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37)
- The system may delete Workspace, WorkspaceInvitation, WorkspaceMembership, WorkspaceShare. [workspaces/erasure.py:60-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L60-L62) [workspaces/erasure.py:63-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L63-L65)
- The system deletes Login session, Linked Google Account, Account owner. [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40) [auth/deletion_worker.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L41-L41)
- Account Deletion Request changes to complete, succeeded. [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54)
- The system updates Account Deletion Request. [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125)
- Account Deletion Request changes from queued, running to failed. [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136)
- The system updates Account Deletion Request. [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152)

## Business Rules

[BR-GEN-1810](fn-rules--cap-gen), [BR-GEN-2601](fn-rules--cap-gen), [BR-GEN-2767](fn-rules--cap-gen), [BR-GEN-3032](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3297](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-374](fn-rules--cap-gen), [BR-GEN-4415](fn-rules--cap-gen), [BR-GEN-4422](fn-rules--cap-gen), [BR-GEN-667](fn-rules--cap-gen), [BR-GEN-834](fn-rules--cap-gen), [BR-WOR-10](fn-rules--cap-eeecd959), [BR-WOR-106](fn-rules--cap-eeecd959), [BR-WOR-108](fn-rules--cap-eeecd959), [BR-WOR-11](fn-rules--cap-eeecd959), [BR-WOR-12](fn-rules--cap-eeecd959), [BR-WOR-13](fn-rules--cap-eeecd959), [BR-WOR-14](fn-rules--cap-eeecd959), [BR-WOR-16](fn-rules--cap-eeecd959), [BR-WOR-17](fn-rules--cap-eeecd959), [BR-WOR-18](fn-rules--cap-eeecd959), [BR-WOR-19](fn-rules--cap-eeecd959), [BR-WOR-21](fn-rules--cap-eeecd959), [BR-WOR-23](fn-rules--cap-eeecd959), [BR-WOR-26](fn-rules--cap-eeecd959), [BR-WOR-27](fn-rules--cap-eeecd959), [BR-WOR-28](fn-rules--cap-eeecd959), [BR-WOR-29](fn-rules--cap-eeecd959), [BR-WOR-30](fn-rules--cap-eeecd959), [BR-WOR-32](fn-rules--cap-eeecd959), [BR-WOR-37](fn-rules--cap-eeecd959), [BR-WOR-38](fn-rules--cap-eeecd959), [BR-WOR-39](fn-rules--cap-eeecd959), [BR-WOR-40](fn-rules--cap-eeecd959), [BR-WOR-41](fn-rules--cap-eeecd959), [BR-WOR-42](fn-rules--cap-eeecd959), [BR-WOR-43](fn-rules--cap-eeecd959), [BR-WOR-44](fn-rules--cap-eeecd959), [BR-WOR-45](fn-rules--cap-eeecd959), [BR-WOR-46](fn-rules--cap-eeecd959), [BR-WOR-47](fn-rules--cap-eeecd959), [BR-WOR-48](fn-rules--cap-eeecd959), [BR-WOR-50](fn-rules--cap-eeecd959), [BR-WOR-53](fn-rules--cap-eeecd959), [BR-WOR-54](fn-rules--cap-eeecd959), [BR-WOR-55](fn-rules--cap-eeecd959), [BR-WOR-56](fn-rules--cap-eeecd959), [BR-WOR-57](fn-rules--cap-eeecd959), [BR-WOR-58](fn-rules--cap-eeecd959), [BR-WOR-60](fn-rules--cap-eeecd959), [BR-WOR-62](fn-rules--cap-eeecd959), [BR-WOR-63](fn-rules--cap-eeecd959), [BR-WOR-64](fn-rules--cap-eeecd959), [BR-WOR-67](fn-rules--cap-eeecd959), [BR-WOR-68](fn-rules--cap-eeecd959), [BR-WOR-69](fn-rules--cap-eeecd959), [BR-WOR-75](fn-rules--cap-eeecd959), [BR-WOR-76](fn-rules--cap-eeecd959), [BR-WOR-77](fn-rules--cap-eeecd959), [BR-WOR-78](fn-rules--cap-eeecd959), [BR-WOR-80](fn-rules--cap-eeecd959), [BR-WOR-81](fn-rules--cap-eeecd959), [BR-WOR-82](fn-rules--cap-eeecd959), [BR-WOR-83](fn-rules--cap-eeecd959), [BR-WOR-85](fn-rules--cap-eeecd959), [BR-WOR-86](fn-rules--cap-eeecd959), [BR-WOR-87](fn-rules--cap-eeecd959), [BR-WOR-88](fn-rules--cap-eeecd959) [storage/factory.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/storage/factory.py#L41-L42) [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348)

## Test Scenarios

- [Test Scenarios: Workspace access and account lifecycle](fn-tests--cap-eeecd959) [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Open Questions

- +25 more in the rule catalogue [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)
- flow may be incomplete [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167)

## Traceability

| Item | Code |
|---|---|
| S1 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |
| S2 | `recover_account_deletions` [auth/deletion_worker.py:182-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L182-L184) |
| S3 | `process_account_deletion` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) [temporal/models.py:61-64](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L61-L64) [temporal/models.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L60-L60) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) [auth/deletion_worker.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L102-L103) |
| S4 | `authorize_account_erasure` [auth/deletion_service.py:32-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L32-L34) |
| S5 | `process_account_deletion` [auth/deletion_worker.py:96-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L96-L96) |
| S6 | `erase_auxiliary_data` [auth/deletion_auxiliary.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L73-L73) [auth/deletion_auxiliary.py:74-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_auxiliary.py#L74-L76) [connectors/erasure.py:163-176](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L163-L176) [_settings/n8n.py:60-60](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/n8n.py#L60-L60) |
| S7 | `N8nApi.find_workflows` [connectors/n8n.py:316-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L316-L320) [connectors/n8n.py:341-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L341-L344) [github/oauth.py:181-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L181-L183) |
| S8 | `_revoke_erased_github_grant` [connectors/erasure.py:457-457](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L457-L457) |
| S9 | `_unlink_orphan_original` [documents/erasure.py:52-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/erasure.py#L52-L59) [documents/erasure.py:60-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/erasure.py#L60-L67) [tools/erasure.py:41-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/erasure.py#L41-L53) [tools/erasure.py:46-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/erasure.py#L46-L50) |
| S10 | `erase_account_remote_guards` [tools/erasure.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/erasure.py#L59-L63) [core/erasure_sql.py:102-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/erasure_sql.py#L102-L102) [settings/erasure.py:42-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/erasure.py#L42-L49) |
| S11 | `erase_account_settings_references` [settings/erasure.py:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/erasure.py#L46-L46) |
| S12 | `erase_account_workspace_references` [workspaces/erasure.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L30-L30) |
| S13 | `erase_account_workspace_references` [workspaces/erasure.py:31-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L31-L33) [workspaces/erasure.py:34-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L34-L39) [workspaces/erasure.py:40-44](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L40-L44) [workspaces/erasure.py:46-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L46-L48) |
| S14 | `AccountErasureOwner.verify_empty` [core/erasure_sql.py:147-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/erasure_sql.py#L147-L148) [translations/erasure.py:58-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/translations/erasure.py#L58-L71) [settings/erasure.py:61-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/erasure.py#L61-L68) |
| S15 | `finalize_account_erasure` [auth/deletion_worker.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L37-L37) |
| S16 | `finalize_account_workspace_erasure` [workspaces/erasure.py:60-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L60-L62) [workspaces/erasure.py:63-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L63-L65) [workspaces/erasure.py:66-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L66-L68) [workspaces/erasure.py:69-74](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/erasure.py#L69-L74) |
| S17 | `finalize_account_erasure` [auth/deletion_worker.py:40-40](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L40-L40) [auth/deletion_worker.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L41-L41) [auth/deletion_worker.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L49-L49) |
| S18 | `finalize_account_erasure` [auth/deletion_worker.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L53-L53) [auth/deletion_worker.py:54-54](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L54-L54) |
| S19 | `process_account_deletion` [auth/deletion_worker.py:123-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L123-L125) |
| S20 | `process_account_deletion` [auth/deletion_worker.py:132-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L132-L136) |
| S21 | `process_account_deletion` [auth/deletion_worker.py:136-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L136-L152) |
| S22 | `process_account_deletion` [auth/deletion_worker.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L151-L151) |
| E1 | `process_account_deletion` [auth/deletion_worker.py:87-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L87-L90) |
| E2 | `authorize_account_erasure` [auth/deletion_service.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L35-L36) |
| E3 | `account_deletion_blockers` [workspaces/public.py:1085-1086](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L1085-L1086) |
| E4 | `crawl.append` [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) |
| E5 | `authorize_account_erasure` [auth/deletion_service.py:38-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_service.py#L38-L39) |
| E6 | `_plan_grant_revoke` [connectors/erasure.py:181-182](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L181-L182) |
| E7 | `_open_token_cipher` [github/oauth.py:78-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L78-L86) |
| E8 | `_plan_grant_revoke` [connectors/erasure.py:192-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L192-L193) |
| E9 | `_settled_remote_id` [connectors/erasure.py:90-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L90-L95) |
| E10 | `_settled_remote_id` [connectors/erasure.py:97-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L97-L103) |
| E11 | `_settled_remote_id` [connectors/erasure.py:104-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L104-L107) |
| E12 | `_require_endpoint_lineage` [connectors/erasure.py:281-284](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L281-L284) |
| E13 | `_delete_remote_n8n_objects` [connectors/erasure.py:354-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L354-L355) |
| E14 | `N8nApi.find_workflows` [connectors/n8n.py:324-325](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L324-L325) |
| E15 | `N8nApi.find_workflows` [connectors/n8n.py:334-335](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L334-L335) |
| E16 | `N8nApi.get_workflow` [connectors/n8n.py:347-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/n8n.py#L347-L348) |
| E17 | `_same_n8n_peer` [connectors/erasure.py:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/erasure.py#L117-L118) |
| E18 | `revoke_github_grant` [github/oauth.py:191-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/oauth.py#L191-L193) |
| E19 | `erase_account_graph_page` [temporal/erasure.py:122-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L122-L123) |
| E20 | `require_partition_fence_schema` [temporal/graph_fence.py:40-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/graph_fence.py#L40-L41) |
| E21 | `erase_account_graph_page` [temporal/erasure.py:148-149](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L148-L149) |
| E22 | `_delete_edge_page` [temporal/erasure.py:65-66](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L65-L66) |
| E23 | `erase_account_graph_page` [temporal/erasure.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L162-L163) |
| E24 | `_delete_node_page` [temporal/erasure.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L87-L88) |
| E25 | `erase_account_graph_page` [temporal/erasure.py:176-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/erasure.py#L176-L177) |
| UC-WOR-08 | `recover_account_deletions` [auth/deletion_worker.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/deletion_worker.py#L167-L167) |

> Coverage: the analysed code path for this use case is incomplete.
