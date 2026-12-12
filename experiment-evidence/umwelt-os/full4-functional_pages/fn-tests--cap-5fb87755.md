# Test Scenarios: Timeline event management

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-AUT-06: Delete timeline event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-06-01 | DELETE /api/v1/events/{event_id}: main flow [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) | the postconditions hold | — |
| TS-UC-AUT-06-02 | Exception E1: guard [timeline/routes.py:189-190](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L189-L190) | Event not found; no data changed | — |

## UC-AUT-09: List workspace events for an observer

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-09-01 | GET /api/v1/events: main flow [timeline/routes.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L33-L34) | the postconditions hold | — |

## UC-AUT-07: Retrieve a single event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-07-01 | GET /api/v1/events/{event_id}: main flow [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) | the postconditions hold | — |
| TS-UC-AUT-07-02 | Exception E1: guard [timeline/routes.py:61-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L61-L62) | Event not found; no data changed | — |

## UC-AUT-10: View event evidence

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-10-01 | GET /api/v1/events/{event_id}/evidence: main flow [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) | the postconditions hold | — |
| TS-UC-AUT-10-02 | Exception E1: guard [timeline/routes.py:78-79](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L78-L79) | Event not found; no data changed | — |

## UC-AUT-08: Retrieve a news story

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-08-01 | GET /api/v1/stories/{story_id}: main flow [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | the postconditions hold | — |
| TS-UC-AUT-08-02 | Exception E1: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Story dates must include a timezone; no data changed | — |
| TS-UC-AUT-08-03 | Exception E2: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | source_ids must be unique; no data changed | — |
| TS-UC-AUT-08-04 | Exception E3: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-08-05 | Exception E4: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-08-06 | Exception E5: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-08-07 | Exception E6: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT-08-08 | Exception E7: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-08-09 | Exception E8: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT-08-10 | Exception E9: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-08-11 | Exception E10: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT-08-12 | Exception E11: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-AUT-08-13 | Exception E12: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Evidence page size must be between 1 and 100; no data changed | — |
| TS-UC-AUT-08-14 | Exception E13: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Owner scope has no share grants; no data changed | — |
| TS-UC-AUT-08-15 | Exception E14: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | invariant violated: story row must not be None; no data changed | — |
| TS-UC-AUT-08-16 | Exception E15: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Story not found; no data changed | likely covered by test_zero_grant_story_is_none [news/test_member_projection.py:77-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/news/test_member_projection.py#L77-L85); likely covered by test_get_story_without_any_match_returns_none_or_scan_continuation [news/test_story_reads.py:364-384](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/news/test_story_reads.py#L364-L384) |
| TS-UC-AUT-08-17 | Exception E16: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | A PublicationFence is required; no data changed | — |
| TS-UC-AUT-08-18 | Exception E17: guard [news/routes.py:141-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L141-L142) | Authentication required; no data changed | — |

## UC-AUT-11: View workspace trends for an observer

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-11-01 | GET /api/v1/trends: main flow [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | the postconditions hold | — |
| TS-UC-AUT-11-02 | Exception E1: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT-11-03 | Exception E2: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-11-04 | Exception E3: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT-11-05 | Exception E4: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-11-06 | Exception E5: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-11-07 | Exception E6: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-11-08 | Exception E7: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | Workspace owner required; no data changed | — |
| TS-UC-AUT-11-09 | Exception E8: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT-11-10 | Exception E9: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-11-11 | Exception E10: guard [news/routes.py:171-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L171-L172) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |

## UC-AUT-21: List accessible workspaces

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-21-01 | GET /api/v1/workspaces: main flow [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) | the postconditions hold | — |

## UC-AUT-18: Update an event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-18-01 | PATCH /api/v1/events/{event_id}: main flow [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) | the postconditions hold | — |
| TS-UC-AUT-18-02 | Exception E1: guard [timeline/routes.py:162-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L162-L163) | Event not found; no data changed | — |

## UC-AUT-20: Update workspace name

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-20-01 | PATCH /api/v1/workspaces/{workspace_id}: main flow [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | the postconditions hold | — |
| TS-UC-AUT-20-02 | Exception E1: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-AUT-20-03 | Exception E2: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Authentication required; no data changed | — |
| TS-UC-AUT-20-04 | Exception E3: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | CSRF token is invalid; no data changed | — |
| TS-UC-AUT-20-05 | Exception E4: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-20-06 | Exception E5: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-20-07 | Exception E6: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-20-08 | Exception E7: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Authentication required; no data changed | — |
| TS-UC-AUT-20-09 | Exception E8: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace not found; no data changed | — |
| TS-UC-AUT-20-10 | Exception E9: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace not found; no data changed | — |
| TS-UC-AUT-20-11 | Exception E10: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace owner required; no data changed | — |
| TS-UC-AUT-20-12 | Exception E11: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace revision is required; no data changed | — |
| TS-UC-AUT-20-13 | Exception E12: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace revision changed; no data changed | — |
| TS-UC-AUT-20-14 | Exception E13: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Invalid workspace name; no data changed | — |
| TS-UC-AUT-20-15 | Exception E14: validation [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | nameRequired; Invalid workspace name; no data changed | — |
| TS-UC-AUT-20-16 | Boundary values of Rule name [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 1 | accepted [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 160 | accepted [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 161 | rejected [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |

## UC-AUT-04: Create a manual timeline event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-04-01 | POST /api/v1/events: main flow [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | the postconditions hold | — |
| TS-UC-AUT-04-02 | Exception E1: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | score must be finite and between 0 and 1; no data changed | — |
| TS-UC-AUT-04-03 | Exception E2: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | score must be a JSON number; no data changed | — |
| TS-UC-AUT-04-04 | Exception E3: guard [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | text cannot be blank; no data changed | — |
| TS-UC-AUT-04-05 | Exception E4: validation [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | occurrence_timezone must be a valid IANA zone; no data changed | — |
| TS-UC-AUT-04-06 | Exception E5: validation [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | Source type does not match the registered provider; no data changed | — |
| TS-UC-AUT-04-07 | Boundary values of Data Source type [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUT-04-08 | Boundary values of Event proposal occurrence timezone [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Data Source type

| Value | Result |
|---|---|
| 0 | rejected [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| 1 | accepted [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |

### Boundary values of Event proposal occurrence timezone

| Value | Result |
|---|---|
| 64 | accepted [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |
| 65 | rejected [timeline/routes.py:139-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/routes.py#L139-L140) |

## UC-AUT-17: Grant agent browser access for a data source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-17-01 | PUT /api/v1/connectors/sources/{source_id}/agent-browser-grant: main flow [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | the postconditions hold | likely covered by test_agent_browser_scope_reads_local_only_from_source_fence [typing_regressions/test_none_handling_regressions.py:103-165](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/typing_regressions/test_none_handling_regressions.py#L103-L165) |
| TS-UC-AUT-17-02 | Exception E1: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT-17-03 | Exception E2: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-17-04 | Exception E3: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-17-05 | Exception E4: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-17-06 | Exception E5: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-17-07 | Exception E6: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace owner required; no data changed | — |
| TS-UC-AUT-17-08 | Exception E7: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT-17-09 | Exception E8: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-17-10 | Exception E9: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT-17-11 | Exception E10: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-17-12 | Exception E11: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUT-17-13 | Exception E12: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUT-17-14 | Exception E13: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AUT-17-15 | Exception E14: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AUT-17-16 | Exception E15: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUT-17-17 | Exception E16: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Authentication required; no data changed | — |
| TS-UC-AUT-17-18 | Exception E17: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Authentication required; no data changed | — |
| TS-UC-AUT-17-19 | Exception E18: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Authentication required; no data changed | — |
| TS-UC-AUT-17-20 | Exception E19: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace not found; no data changed | — |
| TS-UC-AUT-17-21 | Exception E20: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace not found; no data changed | — |
| TS-UC-AUT-17-22 | Exception E21: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace not found; no data changed | — |
| TS-UC-AUT-17-23 | Exception E22: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Authentication required; no data changed | — |
| TS-UC-AUT-17-24 | Exception E23: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace not found; no data changed | — |
| TS-UC-AUT-17-25 | Exception E24: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace not found; no data changed | — |
| TS-UC-AUT-17-26 | Exception E25: guard [connectors/routes.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L454-L454) | Workspace membership changed; no data changed | — |

## UC-AUT-12: Record live map terms review

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-12-01 | PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review: main flow [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | the postconditions hold | — |
| TS-UC-AUT-12-02 | Exception E1: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Invalid review; no data changed | — |
| TS-UC-AUT-12-03 | Exception E2: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Instance operator required; no data changed | — |
| TS-UC-AUT-12-04 | Exception E3: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-AUT-12-05 | Exception E4: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AUT-12-06 | Exception E5: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AUT-12-07 | Exception E6: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUT-12-08 | Exception E7: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Authentication required; no data changed | — |
| TS-UC-AUT-12-09 | Exception E8: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-12-10 | Exception E9: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-12-11 | Exception E10: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-12-12 | Exception E11: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Authentication required; no data changed | — |
| TS-UC-AUT-12-13 | Exception E12: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-AUT-12-14 | Exception E13: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-AUT-12-15 | Exception E14: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Authentication required | — |
| TS-UC-AUT-12-16 | Exception E15: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Live terms acknowledgement changed | — |
| TS-UC-AUT-12-17 | Exception E16: validation [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | dueInstantOffsetRequired; no data changed | — |
| TS-UC-AUT-12-18 | Boundary values of Row citations [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| 41 | rejected [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |

## UC-AUT-01: Grant workspace share

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-01-01 | grant WorkspaceShare: main flow [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | the postconditions hold | likely covered by test_regrant_bumps_share_revision_and_noop_when_in_effect [core/test_workspace_shares.py:153-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L153-L167) |
| TS-UC-AUT-01-02 | Exception E1: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | ; no data changed | — |
| TS-UC-AUT-01-03 | Exception E2: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-AUT-01-04 | Exception E3: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Authentication required; no data changed | — |
| TS-UC-AUT-01-05 | Exception E4: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | CSRF token is invalid; no data changed | — |
| TS-UC-AUT-01-06 | Exception E5: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-01-07 | Exception E6: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-01-08 | Exception E7: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A positive membership revision is required; no data changed | likely covered by test_cas_is_target_membership_revision [core/test_workspace_shares.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L48-L55) |
| TS-UC-AUT-01-09 | Exception E8: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Authentication required; no data changed | — |
| TS-UC-AUT-01-10 | Exception E9: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace not found; no data changed | — |
| TS-UC-AUT-01-11 | Exception E10: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace not found; no data changed | — |
| TS-UC-AUT-01-12 | Exception E11: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace owner required; no data changed | — |
| TS-UC-AUT-01-13 | Exception E12: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-AUT-01-14 | Exception E13: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace revision is required; no data changed | — |
| TS-UC-AUT-01-15 | Exception E14: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace revision changed; no data changed | — |
| TS-UC-AUT-01-16 | Exception E15: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Resource not found; no data changed | — |
| TS-UC-AUT-01-17 | Exception E16: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | ; no data changed | likely covered by test_grant_resource_revision_mismatch_is_409 [core/test_workspace_shares.py:168-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L168-L184) |
| TS-UC-AUT-01-18 | Exception E17: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |  | — |
| TS-UC-AUT-01-19 | Exception E18: guard (only when `kind == "document"`) [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Resource not found; no data changed | — |

## UC-AUT-05: Remove tracked topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-05-01 | delete topic: main flow [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) | the postconditions hold | — |
| TS-UC-AUT-05-02 | Exception E1: guard [news/api.ts:52-52](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L52-L52) | ; no data changed | — |

## UC-AUT-14: Edit tracked news topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-14-01 | Edit (Remove tracked topic?): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-AUT-14-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-AUT-14-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-AUT-14-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-AUT-14-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-AUT-14-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-AUT-15: Save identity

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-15-01 | Save identity (Confirm alias removal): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-AUT-15-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-AUT-15-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-AUT-15-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-AUT-15-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-AUT-15-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-AUT-16: Update onboarding topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-16-01 | update topic (Onboarding topics): main flow [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | the postconditions hold | — |
| TS-UC-AUT-16-02 | Exception E1: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | ; no data changed | — |
| TS-UC-AUT-16-03 | Exception E2: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Keywords cannot be null; use an empty list to clear them; no data changed | — |
| TS-UC-AUT-16-04 | Exception E3: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Topic name cannot be null; no data changed | — |
| TS-UC-AUT-16-05 | Exception E4: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | At least one topic field must be updated; no data changed | — |
| TS-UC-AUT-16-06 | Exception E5: guard [news/api.ts:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L43-L43) | Entity IDs cannot be null; use an empty list to clear them; no data changed | — |

## UC-AUT-02: Add topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-02-01 | Add topic (Remove tracked topic?): main flow [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | the postconditions hold | — |
| TS-UC-AUT-02-02 | Exception E1: guard [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | ; no data changed | — |

## UC-AUT-03: Add confirmed alias

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-03-01 | Add confirmed alias (Confirm alias removal): main flow [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | the postconditions hold | — |
| TS-UC-AUT-03-02 | Exception E1: guard [news/api.ts:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L34-L34) | ; no data changed | — |

## UC-AUT-13: Update document content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-13-01 | update content Document: main flow [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | the postconditions hold | — |
| TS-UC-AUT-13-02 | Exception E1: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | ; no data changed | — |
| TS-UC-AUT-13-03 | Exception E2: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-13-04 | Exception E3: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-13-05 | Exception E4: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-13-06 | Exception E5: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT-13-07 | Exception E6: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-13-08 | Exception E7: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT-13-09 | Exception E8: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace owner required; no data changed | — |
| TS-UC-AUT-13-10 | Exception E9: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT-13-11 | Exception E10: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-13-12 | Exception E11: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-13-13 | Exception E12: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUT-13-14 | Exception E13: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUT-13-15 | Exception E14: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AUT-13-16 | Exception E15: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AUT-13-17 | Exception E16: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUT-13-18 | Exception E17: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Authentication required; no data changed | — |
| TS-UC-AUT-13-19 | Exception E18: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Authentication required; no data changed | — |
| TS-UC-AUT-13-20 | Exception E19: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Authentication required; no data changed | — |
| TS-UC-AUT-13-21 | Exception E20: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace not found; no data changed | — |
| TS-UC-AUT-13-22 | Exception E21: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace not found; no data changed | — |
| TS-UC-AUT-13-23 | Exception E22: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace not found; no data changed | — |
| TS-UC-AUT-13-24 | Exception E23: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Authentication required; no data changed | — |
| TS-UC-AUT-13-25 | Exception E24: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace not found; no data changed | — |
| TS-UC-AUT-13-26 | Exception E25: guard [knowledge/api.ts:370-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L370-L370) | Workspace not found; no data changed | — |

## UC-AUT-19: Save provider settings

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-19-01 | put Live Map Credential: main flow [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | the postconditions hold | — |
| TS-UC-AUT-19-02 | Exception E1: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-AUT-19-03 | Exception E2: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-19-04 | Exception E3: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT-19-05 | Exception E4: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT-19-06 | Exception E5: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | At least one setting is required; no data changed | — |
| TS-UC-AUT-19-07 | Exception E6: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Invalid provider terms selection; no data changed | — |
| TS-UC-AUT-19-08 | Exception E7: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Declared use is required; no data changed | — |
| TS-UC-AUT-19-09 | Exception E8: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-AUT-19-10 | Exception E9: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | ; no data changed | — |
| TS-UC-AUT-19-11 | Exception E10: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Workspace owner required; no data changed | — |
| TS-UC-AUT-19-12 | Exception E11: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT-19-13 | Exception E12: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-19-14 | Exception E13: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT-19-15 | Exception E14: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT-19-16 | Exception E15: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT-19-17 | Exception E16: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT-19-18 | Exception E17: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUT-19-19 | Exception E18: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUT-19-20 | Exception E19: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-AUT-19-21 | Exception E20: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-AUT-19-22 | Exception E21: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUT-19-23 | Exception E22: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Authentication required; no data changed | — |
| TS-UC-AUT-19-24 | Exception E23: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Authentication required; no data changed | — |
| TS-UC-AUT-19-25 | Exception E24: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Authentication required; no data changed | — |
| TS-UC-AUT-19-26 | Exception E25: guard [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | Workspace not found; no data changed | — |
| TS-UC-AUT-19-27 | review_state is approved [dashboard/live-map-config.tsx:71-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/live-map-config.tsx#L71-L75) | action rejected, no data changed | — |

## UC-AUT-22: get topic

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT-22-01 | get topic: main flow [news/api.ts:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/news/api.ts#L29-L29) | the postconditions hold | — |

