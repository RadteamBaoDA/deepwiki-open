# Test Scenarios: Personal Memory and Event Management

> Coverage is estimated from test names.

## UC-MEM-05: Delete an event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-05-01 | DELETE /api/v1/events/{event_id}: main flow [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) | the postconditions hold | — |
| TS-UC-MEM-05-02 | Exception E1: guard [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) | Event not found; no data changed | — |

## UC-MEM-06: Delete a memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-06-01 | DELETE /api/v1/memories/{memory_id}: main flow [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | the postconditions hold | — |
| TS-UC-MEM-06-02 | Exception E1: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-MEM-06-03 | Exception E2: guard [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | Memory not found; no data changed | — |
| TS-UC-MEM-06-04 | Exception E3: validation [memory/routes.py:190-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L190-L191) | dueInstantOffsetRequired; no data changed | — |

## UC-MEM-14: Retrieve the daily brief delivery schedule

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-14-01 | GET /api/v1/briefs/schedule: main flow [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | the postconditions hold | — |
| TS-UC-MEM-14-02 | Exception E1: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-14-03 | Exception E2: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-14-04 | Exception E3: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-14-05 | Exception E4: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-14-06 | Exception E5: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-14-07 | Exception E6: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-14-08 | Exception E7: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-14-09 | Exception E8: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-14-10 | Exception E9: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-14-11 | Exception E10: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-14-12 | Exception E11: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-14-13 | Exception E12: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-MEM-14-14 | Exception E13: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | Workspace owner required; no data changed | — |
| TS-UC-MEM-14-15 | Exception E14: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-MEM-14-16 | Exception E15: guard [dashboard/routes.py:899-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L899-L900) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-11: Retrieve the event list for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-11-01 | GET /api/v1/events: main flow [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) | the postconditions hold | — |

## UC-MEM-08: Retrieve an event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-08-01 | GET /api/v1/events/{event_id}: main flow [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) | the postconditions hold | — |
| TS-UC-MEM-08-02 | Exception E1: guard [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) | Event not found; no data changed | — |

## UC-MEM-12: Retrieve evidence for an event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-12-01 | GET /api/v1/events/{event_id}/evidence: main flow [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) | the postconditions hold | — |
| TS-UC-MEM-12-02 | Exception E1: guard [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) | Event not found; no data changed | — |

## UC-MEM-09: Get a retained memory by its identifier

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-09-01 | GET /api/v1/memories/{memory_id}: main flow [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | the postconditions hold | — |
| TS-UC-MEM-09-02 | Exception E1: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-09-03 | Exception E2: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-09-04 | Exception E3: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-09-05 | Exception E4: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-09-06 | Exception E5: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-09-07 | Exception E6: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-09-08 | Exception E7: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-09-09 | Exception E8: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-09-10 | Exception E9: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-09-11 | Exception E10: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-09-12 | Exception E11: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-09-13 | Exception E12: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-MEM-09-14 | Exception E13: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | Workspace owner required; no data changed | — |
| TS-UC-MEM-09-15 | Exception E14: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-MEM-09-16 | Exception E15: guard [memory/routes.py:130-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L130-L131) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-20: Update an event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-20-01 | PATCH /api/v1/events/{event_id}: main flow [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) | the postconditions hold | — |
| TS-UC-MEM-20-02 | Exception E1: guard [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) | Event not found; no data changed | — |

## UC-MEM-04: Record a manual event from an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-04-01 | POST /api/v1/events: main flow [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | the postconditions hold | — |
| TS-UC-MEM-04-02 | Exception E1: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | score must be finite and between 0 and 1; no data changed | — |
| TS-UC-MEM-04-03 | Exception E2: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | score must be a JSON number; no data changed | — |
| TS-UC-MEM-04-04 | Exception E3: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | text cannot be blank; no data changed | — |
| TS-UC-MEM-04-05 | Exception E4: validation [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | Source type does not match the registered provider; no data changed | — |
| TS-UC-MEM-04-06 | Exception E5: validation [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | occurrence_timezone must be a valid IANA zone; no data changed | — |
| TS-UC-MEM-04-07 | Boundary values of Type [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-MEM-04-08 | Boundary values of occurrencetimezone [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Type

| Value | Result |
|---|---|
| 0 | rejected [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| 1 | accepted [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |

### Boundary values of occurrencetimezone

| Value | Result |
|---|---|
| 64 | accepted [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| 65 | rejected [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |

## UC-MEM-10: Invalidate an episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-10-01 | POST /api/v1/memories/{memory_id}/invalidate: main flow [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | the postconditions hold | — |
| TS-UC-MEM-10-02 | Exception E1: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-10-03 | Exception E2: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-10-04 | Exception E3: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-10-05 | Exception E4: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-10-06 | Exception E5: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-10-07 | Exception E6: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-10-08 | Exception E7: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-10-09 | Exception E8: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-10-10 | Exception E9: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-10-11 | Exception E10: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-10-12 | Exception E11: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-10-13 | Exception E12: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-10-14 | Exception E13: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-10-15 | Exception E14: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-MEM-10-16 | Exception E15: guard [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-10-17 | Boundary values of Reason [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) | values inside the bounds are accepted, values outside are rejected | likely covered by test_evidence_reasons_chunk_owner_reads_over_100_without_fences [chat/test_flush_revalidation_budget.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L338-L372) |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 1 | accepted [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 300 | accepted [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |
| 301 | rejected [memory/routes.py:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L220-L221) |

## UC-MEM-17: Supersede an episodic memory for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-17-01 | POST /api/v1/memories/{memory_id}/supersede: main flow [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | the postconditions hold | — |
| TS-UC-MEM-17-02 | Exception E1: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-17-03 | Exception E2: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-17-04 | Exception E3: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-17-05 | Exception E4: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-17-06 | Exception E5: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-17-07 | Exception E6: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-17-08 | Exception E7: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-17-09 | Exception E8: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-17-10 | Exception E9: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-17-11 | Exception E10: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-17-12 | Exception E11: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-17-13 | Exception E12: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-17-14 | Exception E13: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-17-15 | Exception E14: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-MEM-17-16 | Exception E15: guard [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-MEM-17-17 | Boundary values of Reason [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) | values inside the bounds are accepted, values outside are rejected | likely covered by test_evidence_reasons_chunk_owner_reads_over_100_without_fences [chat/test_flush_revalidation_budget.py:338-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_flush_revalidation_budget.py#L338-L372) |

### Boundary values of Reason

| Value | Result |
|---|---|
| 0 | rejected [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 1 | accepted [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 300 | accepted [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |
| 301 | rejected [memory/routes.py:252-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/routes.py#L252-L253) |

## UC-MEM-16: Update daily brief schedule

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-16-01 | PUT /api/v1/briefs/schedule: main flow [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | the postconditions hold | — |
| TS-UC-MEM-16-02 | Exception E1: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-16-03 | Exception E2: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-16-04 | Exception E3: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-16-05 | Exception E4: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-16-06 | Exception E5: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-16-07 | Exception E6: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-16-08 | Exception E7: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-16-09 | Exception E8: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-16-10 | Exception E9: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-16-11 | Exception E10: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-16-12 | Exception E11: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-16-13 | Exception E12: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-16-14 | Exception E13: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-16-15 | Exception E14: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-MEM-16-16 | Exception E15: guard [dashboard/routes.py:925-926](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L925-L926) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-MEM-18: Update agent profile

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-18-01 | update agent profile: main flow [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | the postconditions hold | — |
| TS-UC-MEM-18-02 | Exception E1: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-18-03 | Exception E2: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | invariant violated: unexpected type for flag; no data changed | — |
| TS-UC-MEM-18-04 | Exception E3: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-18-05 | Exception E4: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-18-06 | Exception E5: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-18-07 | Exception E6: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-18-08 | Exception E7: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-18-09 | Exception E8: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-18-10 | Exception E9: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-18-11 | Exception E10: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-18-12 | Exception E11: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-MEM-18-13 | Exception E12: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-18-14 | Exception E13: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-MEM-18-15 | Exception E14: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | Duplicate module id; no data changed | — |
| TS-UC-MEM-18-16 | Exception E15: guard [agents/api.ts:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L39-L39) | Module {descriptor.id} has missing dependencies; no data changed | — |

## UC-MEM-19: Update episodic memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-19-01 | update memory Episodic memory: main flow [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | the postconditions hold | — |
| TS-UC-MEM-19-02 | Exception E1: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-19-03 | Exception E2: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-19-04 | Exception E3: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-19-05 | Exception E4: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-19-06 | Exception E5: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-19-07 | Exception E6: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-19-08 | Exception E7: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-19-09 | Exception E8: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-19-10 | Exception E9: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-19-11 | Exception E10: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-19-12 | Exception E11: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-19-13 | Exception E12: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-19-14 | Exception E13: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-19-15 | Exception E14: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-19-16 | Exception E15: guard [knowledge/api.ts:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L809-L809) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-MEM-02: Cancel agent run

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-02-01 | cancel agent run: main flow [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) | the postconditions hold | — |
| TS-UC-MEM-02-02 | Exception E1: guard [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) | ; no data changed | — |
| TS-UC-MEM-02-03 | Exception E2: guard [agents/api.ts:89-89](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/agents/api.ts#L89-L89) | invariant violated: unexpected type for flag; no data changed | — |

## UC-MEM-03: Cancel episodic memory creation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-03-01 | create memory Episodic memory: main flow [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | the postconditions hold | — |
| TS-UC-MEM-03-02 | Exception E1: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-03-03 | Exception E2: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-03-04 | Exception E3: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-03-05 | Exception E4: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-03-06 | Exception E5: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-03-07 | Exception E6: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-03-08 | Exception E7: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-03-09 | Exception E8: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-03-10 | Exception E9: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-03-11 | Exception E10: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-03-12 | Exception E11: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-03-13 | Exception E12: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-03-14 | Exception E13: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-03-15 | Exception E14: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-03-16 | Exception E15: guard [knowledge/api.ts:800-800](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L800-L800) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-MEM-01: Accept memory candidate

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-01-01 | accept memory candidate Episodic memory: main flow [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | the postconditions hold | — |
| TS-UC-MEM-01-02 | Exception E1: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-01-03 | Exception E2: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-01-04 | Exception E3: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-01-05 | Exception E4: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-01-06 | Exception E5: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-01-07 | Exception E6: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-01-08 | Exception E7: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-01-09 | Exception E8: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-01-10 | Exception E9: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-01-11 | Exception E10: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-01-12 | Exception E11: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-01-13 | Exception E12: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-01-14 | Exception E13: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-01-15 | Exception E14: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-01-16 | Exception E15: guard [knowledge/api.ts:834-834](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L834-L834) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-MEM-15: Reject memory candidate

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-15-01 | reject memory candidate: main flow [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) | the postconditions hold | — |
| TS-UC-MEM-15-02 | Exception E1: guard [knowledge/api.ts:842-842](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L842-L842) | ; no data changed | — |

## UC-MEM-07: Forget a memory

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-07-01 | forget memory: main flow [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | the postconditions hold | — |
| TS-UC-MEM-07-02 | Exception E1: guard [knowledge/api.ts:818-818](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L818-L818) | ; no data changed | — |

## UC-MEM-13: Purge selected memory data

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-13-01 | purge memory data Episodic memory: main flow [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | the postconditions hold | — |
| TS-UC-MEM-13-02 | Exception E1: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | ; no data changed | likely covered by test_read_current_results_hides_only_stale_rows [agents/test_batched_reads.py:18-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/agents/test_batched_reads.py#L18-L55); likely covered by test_resuming_a_stale_brief_regenerates [automations/test_action_step.py:867-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/automations/test_action_step.py#L867-L884); likely covered by test_settle_is_noop_without_ref_and_409_when_attempt_is_stale [ingestion/test_request_bound_acceptance.py:80-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_request_bound_acceptance.py#L80-L142); likely covered by test_fallback_skips_chunks_dropped_as_stale [search/test_embed_batch.py:342-376](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_embed_batch.py#L342-L376); likely covered by test_stale_fencing_token_cannot_renew_or_release [translations/test_worker.py:116-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/translations/test_worker.py#L116-L171) |
| TS-UC-MEM-13-03 | Exception E2: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid workspace ID is required; no data changed | — |
| TS-UC-MEM-13-04 | Exception E3: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-13-05 | Exception E4: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-13-06 | Exception E5: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A positive membership revision is required; no data changed | — |
| TS-UC-MEM-13-07 | Exception E6: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-MEM-13-08 | Exception E7: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-MEM-13-09 | Exception E8: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A positive actor ID is required; no data changed | — |
| TS-UC-MEM-13-10 | Exception E9: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-MEM-13-11 | Exception E10: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Instance operator identity is required; no data changed | — |
| TS-UC-MEM-13-12 | Exception E11: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid workspace owner is required; no data changed | — |
| TS-UC-MEM-13-13 | Exception E12: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-MEM-13-14 | Exception E13: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | An explicit &lt;label&gt; scope is required; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136) |
| TS-UC-MEM-13-15 | Exception E14: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Workspace owner required; no data changed | likely covered by test_conversation_lookup_is_owner_scoped [chat/test_todos.py:204-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_todos.py#L204-L217); likely covered by test_usage_query_is_owner_scoped [dashboard/test_highlight_rules_t6a.py:393-418](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_highlight_rules_t6a.py#L393-L418) |
| TS-UC-MEM-13-16 | Exception E15: guard [knowledge/api.ts:865-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L865-L865) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |

## UC-MEM-21: list memories

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-21-01 | list memories: main flow [knowledge/api.ts:795-795](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L795-L795) | the postconditions hold | — |

## UC-MEM-22: list memory candidates

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-MEM-22-01 | list memory candidates: main flow [knowledge/api.ts:829-829](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L829-L829) | the postconditions hold | — |

