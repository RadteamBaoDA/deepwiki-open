# Test Scenarios: Personal Memory and Knowledge Management

> Coverage is estimated from test names.

## UC-MEM-04: Forget an episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-04-01 | DELETE /api/v1/memories/{memory_id}: main flow [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | the postconditions hold | — |
| TS-UC-MEM-04-02 | Exception E1: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | Memory evidence changed while it was being forgotten; no data changed | — |
| TS-UC-MEM-04-03 | Exception E2: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-04-04 | Exception E3: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | Replay draft principal does not match admission | — |
| TS-UC-MEM-04-05 | Exception E4: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-04-06 | Exception E5: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-04-07 | Exception E6: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | Memory not found | — |
| TS-UC-MEM-04-08 | Exception E7: validation [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | dueInstantOffsetRequired; no data changed | — |

## UC-MEM-08: Retrieve one stored memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-08-01 | GET /api/v1/memories/{memory_id}: main flow [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | the postconditions hold | — |
| TS-UC-MEM-08-02 | Exception E1: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | invariant violated: prov.version_id and prov.chunk_id must not be None; no data changed | — |
| TS-UC-MEM-08-03 | Exception E2: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | invariant violated: unexpected type for flag; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-08-04 | Exception E3: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | Memory not found; no data changed | — |
| TS-UC-MEM-08-05 | Exception E4: validation [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | dueInstantOffsetRequired; no data changed | — |

## UC-MEM-09: Invalidate Episodic Memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-09-01 | POST /api/v1/memories/{memory_id}/invalidate: main flow [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | the postconditions hold | — |
| TS-UC-MEM-09-02 | Exception E1: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Memory evidence changed while it was being invalidated; no data changed | — |
| TS-UC-MEM-09-03 | Exception E2: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-09-04 | Exception E3: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Replay draft principal does not match admission | — |
| TS-UC-MEM-09-05 | Exception E4: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-09-06 | Exception E5: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Memory evidence is removed or unavailable | — |
| TS-UC-MEM-09-07 | Exception E6: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-09-08 | Exception E7: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Memory not found | — |
| TS-UC-MEM-09-09 | Exception E8: validation [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | reason cannot be blank; correctionReasonRequired; correctionReasonRequired; Owner action reason must contain 1 to 300 characters; no data changed | — |
| TS-UC-MEM-09-10 | Boundary values of Reason [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | values inside the bounds are accepted, values outside are rejected | likely covered by test_evidence_reasons_chunk_owner_reads_over_100_without_fences [chat/test_flush_revalidation_budget.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L338-L372) |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 1 | accepted [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 300 | accepted [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 301 | rejected [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |

## UC-MEM-14: Supersede an episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-14-01 | POST /api/v1/memories/{memory_id}/supersede: main flow [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | the postconditions hold | — |
| TS-UC-MEM-14-02 | Exception E1: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Memory evidence changed while it was being superseded; no data changed | — |
| TS-UC-MEM-14-03 | Exception E2: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-14-04 | Exception E3: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Replay draft principal does not match admission | — |
| TS-UC-MEM-14-05 | Exception E4: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-14-06 | Exception E5: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Memory evidence is removed or unavailable | — |
| TS-UC-MEM-14-07 | Exception E6: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-14-08 | Exception E7: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Memory not found | — |
| TS-UC-MEM-14-09 | Exception E8: validation [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | score must be finite and between 0 and 1; no data changed | — |
| TS-UC-MEM-14-10 | Exception E9: validation [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | reason cannot be blank; correctionReasonRequired; correctionReasonRequired; Owner action reason must contain 1 to 300 characters; no data changed | — |
| TS-UC-MEM-14-11 | Boundary values of Reason [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | values inside the bounds are accepted, values outside are rejected | likely covered by test_evidence_reasons_chunk_owner_reads_over_100_without_fences [chat/test_flush_revalidation_budget.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L338-L372) |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 1 | accepted [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 300 | accepted [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 301 | rejected [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |

## UC-MEM-07: Read memory privacy configuration

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-07-01 | get memory privacy config Memory Privacy Setting: main flow [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | the postconditions hold | — |
| TS-UC-MEM-07-02 | Exception E1: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-07-03 | Exception E2: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-07-04 | Exception E3: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-07-05 | Exception E4: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-07-06 | Exception E5: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | Replay draft principal does not match admission | — |
| TS-UC-MEM-07-07 | Exception E6: guard [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-07-08 | Exception E7: guard (only when `rec is None`) [knowledge/api.ts:851-851](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L851-L851) | invariant violated: fence must not be None; no data changed | — |

## UC-MEM-13: Save MCP connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-13-01 | save mcp connection mcp connection: main flow [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | the postconditions hold | — |
| TS-UC-MEM-13-02 | Exception E1: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-13-03 | Exception E2: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-13-04 | Exception E3: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-13-05 | Exception E4: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-13-06 | Exception E5: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-13-07 | Exception E6: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-13-08 | Exception E7: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-13-09 | Exception E8: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-13-10 | Exception E9: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | Bearer authentication requires a credential; no data changed | — |
| TS-UC-MEM-13-11 | Exception E10: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | Specify exactly one endpoint or deployment profile; no data changed | — |
| TS-UC-MEM-13-12 | Exception E11: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | stdio profiles cannot use bearer authentication or supplied credentials; no data changed | — |
| TS-UC-MEM-13-13 | Exception E12: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | HTTP requires endpoint and stdio requires deployment profile; no data changed | likely covered by test_non_http_scope_closed [tools/test_mcp_auth.py:234-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_auth.py#L234-L245) |
| TS-UC-MEM-13-14 | Exception E13: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | Unauthenticated connections cannot set a bearer credential; no data changed | — |
| TS-UC-MEM-13-15 | Exception E14: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | stdio connections cannot retain an existing bearer credential | — |
| TS-UC-MEM-13-16 | Exception E15: guard [sources/mcp-api.ts:116-116](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L116-L116) | MCP credential is empty or outside the supported bounds | — |

## UC-MEM-15: Update episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-15-01 | update memory Episodic memory: main flow [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | the postconditions hold | — |
| TS-UC-MEM-15-02 | Exception E1: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-15-03 | Exception E2: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Memory evidence changed while it was being updated; no data changed | — |
| TS-UC-MEM-15-04 | Exception E3: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-15-05 | Exception E4: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Replay draft principal does not match admission | — |
| TS-UC-MEM-15-06 | Exception E5: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-15-07 | Exception E6: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-15-08 | Exception E7: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Memory not found or not active | — |

## UC-MEM-02: Create an MCP connection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-02-01 | create mcp connection mcp connection: main flow [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | the postconditions hold | — |
| TS-UC-MEM-02-02 | Exception E1: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | Bearer authentication requires a credential; no data changed | — |
| TS-UC-MEM-02-03 | Exception E2: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | Specify exactly one endpoint or deployment profile; no data changed | — |
| TS-UC-MEM-02-04 | Exception E3: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | stdio profiles cannot use bearer authentication or supplied credentials; no data changed | — |
| TS-UC-MEM-02-05 | Exception E4: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | HTTP requires endpoint and stdio requires deployment profile; no data changed | likely covered by test_non_http_scope_closed [tools/test_mcp_auth.py:234-245](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_auth.py#L234-L245) |
| TS-UC-MEM-02-06 | Exception E5: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | Unauthenticated connections cannot set a bearer credential; no data changed | — |
| TS-UC-MEM-02-07 | Exception E6: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-02-08 | Exception E7: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-02-09 | Exception E8: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-02-10 | Exception E9: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-02-11 | Exception E10: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-02-12 | Exception E11: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-02-13 | Exception E12: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-02-14 | Exception E13: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-02-15 | Exception E14: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | stdio connections cannot retain an existing bearer credential | — |
| TS-UC-MEM-02-16 | Exception E15: guard [sources/mcp-api.ts:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L112-L112) | MCP credential is empty or outside the supported bounds | — |

## UC-MEM-05: Discover MCP connection capabilities

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-05-01 | discover mcp connection mcp capability: main flow [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | the postconditions hold | — |
| TS-UC-MEM-05-02 | Exception E1: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-05-03 | Exception E2: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-05-04 | Exception E3: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-05-05 | Exception E4: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-05-06 | Exception E5: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-05-07 | Exception E6: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-05-08 | Exception E7: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-05-09 | Exception E8: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-05-10 | Exception E9: guard [sources/mcp-api.ts:124-124](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L124-L124) | MCP connection not found; no data changed | — |

## UC-MEM-03: Cancel episodic memory creation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-03-01 | create memory Episodic memory: main flow [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | the postconditions hold | — |
| TS-UC-MEM-03-02 | Exception E1: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-03-03 | Exception E2: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-03-04 | Exception E3: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Replay draft principal does not match admission | — |
| TS-UC-MEM-03-05 | Exception E4: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-03-06 | Exception E5: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Memory evidence is removed or unavailable | — |
| TS-UC-MEM-03-07 | Exception E6: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-01: Accept a memory suggestion

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-01-01 | accept memory candidate Memory Suggestion: main flow [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | the postconditions hold | — |
| TS-UC-MEM-01-02 | Exception E1: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-01-03 | Exception E2: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | invariant violated: prov.version_id and prov.chunk_id must not be None; no data changed | — |
| TS-UC-MEM-01-04 | Exception E3: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-01-05 | Exception E4: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Replay draft principal does not match admission | — |
| TS-UC-MEM-01-06 | Exception E5: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-11: Reject memory candidate

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-11-01 | reject memory candidate: main flow [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) | the postconditions hold | — |
| TS-UC-MEM-11-02 | Exception E1: guard [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) | ; no data changed | — |

## UC-MEM-06: Forget episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-06-01 | forget memory Episodic memory: main flow [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | the postconditions hold | — |
| TS-UC-MEM-06-02 | Exception E1: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-06-03 | Exception E2: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | Memory evidence changed while it was being forgotten; no data changed | — |
| TS-UC-MEM-06-04 | Exception E3: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-06-05 | Exception E4: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | Replay draft principal does not match admission | — |
| TS-UC-MEM-06-06 | Exception E5: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | invariant violated: prov.version_id and prov.chunk_id must not be None | — |
| TS-UC-MEM-06-07 | Exception E6: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-10: Purge selected episodic memory data

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-10-01 | purge memory data Episodic memory: main flow [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | the postconditions hold | — |
| TS-UC-MEM-10-02 | Exception E1: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-10-03 | Exception E2: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-10-04 | Exception E3: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Replay draft principal does not match admission | — |
| TS-UC-MEM-10-05 | Exception E4: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-12: Replace MCP capability grants

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-12-01 | replace mcp grants mcp capability grant: main flow [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | the postconditions hold | — |
| TS-UC-MEM-12-02 | Exception E1: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-12-03 | Exception E2: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-12-04 | Exception E3: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-12-05 | Exception E4: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-12-06 | Exception E5: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-12-07 | Exception E6: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-12-08 | Exception E7: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-12-09 | Exception E8: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-12-10 | Exception E9: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant expiry must be in the future; no data changed | — |
| TS-UC-MEM-12-11 | Exception E10: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant expiry must include a timezone; no data changed | — |
| TS-UC-MEM-12-12 | Exception E11: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant destination scope exceeds its aggregate size limit; no data changed | likely covered by test_sums_windows [core/test_realtime_replay_count.py:27-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_realtime_replay_count.py#L27-L32) |
| TS-UC-MEM-12-13 | Exception E12: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Collection grants must be reviewed as read-only; no data changed | — |
| TS-UC-MEM-12-14 | Exception E13: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant destinations must be nonempty strings of at most 255 characters; no data changed | — |
| TS-UC-MEM-12-15 | Exception E14: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant scopes must not contain duplicates; no data changed | — |
| TS-UC-MEM-12-16 | Exception E15: guard [sources/mcp-api.ts:132-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/mcp-api.ts#L132-L132) | Grant purpose and destinations must be explicit; no data changed | — |

## UC-MEM-16: Save memory privacy settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-16-01 | update memory privacy config Memory Privacy Setting: main flow [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) | the postconditions hold | — |
| TS-UC-MEM-16-02 | Exception E1: guard [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-16-03 | Exception E2: guard [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) | Actual configured flag and original access fence are required | — |
| TS-UC-MEM-16-04 | Exception E3: guard [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) | Replay draft principal does not match admission | — |
| TS-UC-MEM-16-05 | Exception E4: guard [knowledge/api.ts:856-856](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L856-L856) | invariant violated: unexpected type for flag | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-17: list memories

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-17-01 | list memories: main flow [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) | the postconditions hold | — |

