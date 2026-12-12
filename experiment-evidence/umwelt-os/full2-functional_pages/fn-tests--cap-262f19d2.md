# Test Scenarios: Personal Knowledge and Data Integration

> Coverage is estimated from test names.

## UC-AUT2-07: Record browser job events from external clients

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-07-01 | POST /api/v1/browser-control/jobs/{job_id}/event: main flow [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | the postconditions hold | — |
| TS-UC-AUT2-07-02 | Exception E1: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT2-07-03 | Exception E2: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-07-04 | Exception E3: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-07-05 | Exception E4: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-07-06 | Exception E5: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUT2-07-07 | Exception E6: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUT2-07-08 | Exception E7: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Invalid email identifier; no data changed | — |
| TS-UC-AUT2-07-09 | Exception E8: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-07-10 | Exception E9: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-07-11 | Exception E10: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-AUT2-07-12 | Exception E11: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Workspace owner required; no data changed | — |
| TS-UC-AUT2-07-13 | Exception E12: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-AUT2-07-14 | Exception E13: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job was already claimed; no data changed | — |
| TS-UC-AUT2-07-15 | Exception E14: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser network capability is unverified; no data changed | — |
| TS-UC-AUT2-07-16 | Exception E15: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job authority was revoked; no data changed | — |
| TS-UC-AUT2-07-17 | Boundary values of Row citations [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUT2-07-18 | Boundary values of Browser control event claim generation [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| 41 | rejected [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |

### Boundary values of Browser control event claim generation

| Value | Result |
|---|---|
| 0 | rejected [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |
| 1 | accepted [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) |

## UC-AUT2-03: Remove highlight rule

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-03-01 | Remove highlight rule (Datasource picker): main flow [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | the postconditions hold | — |
| TS-UC-AUT2-03-02 | Exception E1: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | ; no data changed | — |
| TS-UC-AUT2-03-03 | Exception E2: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT2-03-04 | Exception E3: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-03-05 | Exception E4: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT2-03-06 | Exception E5: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-03-07 | Exception E6: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-03-08 | Exception E7: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-03-09 | Exception E8: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Workspace owner required; no data changed | — |

## UC-AUT2-04: Clear source list filter

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-04-01 | Clear filter (Source list): main flow [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | the postconditions hold | — |
| TS-UC-AUT2-04-02 | Exception E1: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | ; no data changed | — |
| TS-UC-AUT2-04-03 | Exception E2: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT2-04-04 | Exception E3: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-04-05 | Exception E4: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT2-04-06 | Exception E5: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-04-07 | Exception E6: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-04-08 | Exception E7: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-04-09 | Exception E8: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Workspace owner required; no data changed | — |

## UC-AUT2-05: Cancel preset selection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-05-01 | Cancel (Preset picker): main flow [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | the postconditions hold | — |
| TS-UC-AUT2-05-02 | Exception E1: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | ; no data changed | — |
| TS-UC-AUT2-05-03 | Exception E2: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT2-05-04 | Exception E3: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-05-05 | Exception E4: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT2-05-06 | Exception E5: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-05-07 | Exception E6: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-05-08 | Exception E7: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-05-09 | Exception E8: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Workspace owner required; no data changed | — |

## UC-AUT2-06: Clear filter selection

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-06-01 | Clear filter (Builtin pick step): main flow [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | the postconditions hold | — |
| TS-UC-AUT2-06-02 | Exception E1: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | ; no data changed | — |
| TS-UC-AUT2-06-03 | Exception E2: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Instance operator identity is required; no data changed | — |
| TS-UC-AUT2-06-04 | Exception E3: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-06-05 | Exception E4: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUT2-06-06 | Exception E5: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-06-07 | Exception E6: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-06-08 | Exception E7: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-06-09 | Exception E8: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Workspace owner required; no data changed | — |

## UC-AUT2-01: Call browser service

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-01-01 | call browser service: main flow [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | the postconditions hold | — |
| TS-UC-AUT2-01-02 | Exception E1: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service identity is invalid; no data changed | — |
| TS-UC-AUT2-01-03 | Exception E2: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | — |
| TS-UC-AUT2-01-04 | Exception E3: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Tool calling is recorded as unsupported for this model; no data changed | likely covered by test_tool_rejection_records_unsupported_only_for_clear_signal [core/test_gateway_tool_evidence.py:139-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_gateway_tool_evidence.py#L139-L184); likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-AUT2-01-05 | Exception E4: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model capacity is unavailable; no data changed | — |
| TS-UC-AUT2-01-06 | Exception E5: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | — |
| TS-UC-AUT2-01-07 | Exception E6: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-AUT2-01-08 | Exception E7: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway stream failed; no data changed | — |
| TS-UC-AUT2-01-09 | Exception E8: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Gateway rejected capability; no data changed | — |
| TS-UC-AUT2-01-10 | Exception E9: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service instance changed; no data changed | — |
| TS-UC-AUT2-01-11 | Exception E10: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | A browser job is already running; no data changed | — |
| TS-UC-AUT2-01-12 | Exception E11: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser target is outside the service instance or source scope; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136); likely covered by test_allowed_sources_fails_closed_on_provided_scope [chat/test_db_query.py:714-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L714-L738) |
| TS-UC-AUT2-01-13 | Exception E12: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser network capability or authority is unavailable; no data changed | — |
| TS-UC-AUT2-01-14 | Exception E13: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser request limit exceeded; no data changed | — |
| TS-UC-AUT2-01-15 | Exception E14: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser redirect left the granted source scope; no data changed | — |
| TS-UC-AUT2-01-16 | Exception E15: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | MCP operation deadline expired; no data changed | — |

## UC-AUT2-08: Show tasks

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-08-01 | patch todo Chat To-do Item: main flow [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | the postconditions hold | — |
| TS-UC-AUT2-08-02 | Exception E1: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | ; no data changed | — |
| TS-UC-AUT2-08-03 | Exception E2: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-08-04 | Exception E3: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-08-05 | Exception E4: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-08-06 | Exception E5: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Invalid email identifier; no data changed | — |
| TS-UC-AUT2-08-07 | Exception E6: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Workspace not found; no data changed | — |
| TS-UC-AUT2-08-08 | Exception E7: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Conversation not found; no data changed | — |
| TS-UC-AUT2-08-09 | Exception E8: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Todo not found; no data changed | — |

## UC-AUT2-02: Recover failed browser read dispatch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-02-01 | recover failed dispatch BrowserReadJob: main flow [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | the postconditions hold | — |
| TS-UC-AUT2-02-02 | Exception E1: guard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | Remote heavy guard does not exist | — |

## UC-AUT2-09: Show tasks

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-09-01 | replace todos Chat To-do Item: main flow [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | the postconditions hold | — |
| TS-UC-AUT2-09-02 | Exception E1: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | ; no data changed | — |
| TS-UC-AUT2-09-03 | Exception E2: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-09-04 | Exception E3: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-09-05 | Exception E4: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-09-06 | Exception E5: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | Invalid email identifier; no data changed | — |
| TS-UC-AUT2-09-07 | Exception E6: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | Workspace not found; no data changed | — |
| TS-UC-AUT2-09-08 | Exception E7: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | At most 50 todos are allowed; no data changed | — |
| TS-UC-AUT2-09-09 | Exception E8: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | Conversation not found; no data changed | — |

## UC-AUT2-10: View/Search chat todo

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-10-01 | View/Search chat todo: main flow [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) | the postconditions hold | — |

## UC-AUT2-11: Load more

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-11-01 | Load more: main flow [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) | the postconditions hold | — |

