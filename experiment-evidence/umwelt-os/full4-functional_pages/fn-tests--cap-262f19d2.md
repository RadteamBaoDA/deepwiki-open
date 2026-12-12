# Test Scenarios: Manage connected sources and knowledge workspace

> The Coverage column lists the tests whose names match a scenario. A cell with — means no test was linked here; it does not say that none exists.

## UC-AUT2-07: Record browser job event

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-07-01 | POST /api/v1/browser-control/jobs/{job_id}/event: main flow [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | the postconditions hold | — |
| TS-UC-AUT2-07-02 | Exception E1: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser service authentication required; no data changed | — |
| TS-UC-AUT2-07-03 | Exception E2: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job authentication required; no data changed | — |
| TS-UC-AUT2-07-04 | Exception E3: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job authority is stale; no data changed | likely covered by test_job_authority_maps_admission_409_to_none_and_reraises_other_errors [tools/test_browser_scope.py:234-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_browser_scope.py#L234-L272) |
| TS-UC-AUT2-07-05 | Exception E4: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUT2-07-06 | Exception E5: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUT2-07-07 | Exception E6: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-07-08 | Exception E7: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-07-09 | Exception E8: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUT2-07-10 | Exception E9: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUT2-07-11 | Exception E10: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | The configured multi-workspace feature flag must be a boolean; no data changed | — |
| TS-UC-AUT2-07-12 | Exception E11: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-07-13 | Exception E12: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-07-14 | Exception E13: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | An explicit Agents workspace scope is required; no data changed | — |
| TS-UC-AUT2-07-15 | Exception E14: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Workspace owner required; no data changed | — |
| TS-UC-AUT2-07-16 | Exception E15: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job was already claimed; no data changed | — |
| TS-UC-AUT2-07-17 | Exception E16: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser network capability is unverified; no data changed | — |
| TS-UC-AUT2-07-18 | Exception E17: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser job authority was revoked; no data changed | — |
| TS-UC-AUT2-07-19 | Exception E18: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Remote heavy operation identity conflict | — |
| TS-UC-AUT2-07-20 | Exception E19: guard [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser remote guard is not active | — |
| TS-UC-AUT2-07-21 | Exception E20: validation [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | Browser request arguments are invalid; no data changed | — |
| TS-UC-AUT2-07-22 | Boundary values of Row citations [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUT2-07-23 | Boundary values of Browser control event claim generation [tools/browser_control.py:377-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_control.py#L377-L378) | values inside the bounds are accepted, values outside are rejected | — |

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
| TS-UC-AUT2-03-10 | Exception E9: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |
| TS-UC-AUT2-03-11 | Exception E10: guard (only when `with_data`) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |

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
| TS-UC-AUT2-04-10 | Exception E9: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |
| TS-UC-AUT2-04-11 | Exception E10: guard (only when `with_data`) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |

## UC-AUT2-05: Cancel preset picker selection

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
| TS-UC-AUT2-05-10 | Exception E9: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |
| TS-UC-AUT2-05-11 | Exception E10: guard (only when `with_data`) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |

## UC-AUT2-06: Clear filter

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
| TS-UC-AUT2-06-10 | Exception E9: guard [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |
| TS-UC-AUT2-06-11 | Exception E10: guard (only when `with_data`) [sources/api.ts:523-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L523-L523) | Source not found; no data changed | — |

## UC-AUT2-01: Handle browser read requests

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-01-01 | call browser service: main flow [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | the postconditions hold | — |
| TS-UC-AUT2-01-02 | Exception E1: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service authentication required; no data changed | likely covered by test_nonlocking_admit_compares_expected [search/test_indexing_fences.py:126-172](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/search/test_indexing_fences.py#L126-L172) |
| TS-UC-AUT2-01-03 | Exception E2: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service identity is invalid; no data changed | — |
| TS-UC-AUT2-01-04 | Exception E3: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | — |
| TS-UC-AUT2-01-05 | Exception E4: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model capacity is unavailable; no data changed | — |
| TS-UC-AUT2-01-06 | Exception E5: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model request denied by privacy policy; no data changed | likely covered by test_model_role_selects_role_mapping [dashboard/test_briefs_three_phase.py:505-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/dashboard/test_briefs_three_phase.py#L505-L526) |
| TS-UC-AUT2-01-07 | Exception E6: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway network policy denied the destination; no data changed | — |
| TS-UC-AUT2-01-08 | Exception E7: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway stream failed; no data changed | — |
| TS-UC-AUT2-01-09 | Exception E8: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Model gateway error ({upstream reason(exc)}); no data changed | — |
| TS-UC-AUT2-01-10 | Exception E9: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Gateway rejected capability; no data changed | — |
| TS-UC-AUT2-01-11 | Exception E10: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser operation authentication required; no data changed | likely covered by test_save_upload_digest_matches [core/test_event_loop_offload.py:130-146](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_event_loop_offload.py#L130-L146) |
| TS-UC-AUT2-01-12 | Exception E11: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser service instance changed; no data changed | — |
| TS-UC-AUT2-01-13 | Exception E12: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | A browser job is already running; no data changed | — |
| TS-UC-AUT2-01-14 | Exception E13: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser target is outside the service instance or source scope; no data changed | likely covered by test_is_public_allows [core/test_transport.py:89-136](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_transport.py#L89-L136); likely covered by test_allowed_sources_fails_closed_on_provided_scope [chat/test_db_query.py:714-738](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_db_query.py#L714-L738) |
| TS-UC-AUT2-01-15 | Exception E14: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser network capability or authority is unavailable; no data changed | — |
| TS-UC-AUT2-01-16 | Exception E15: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser request limit exceeded; no data changed | — |
| TS-UC-AUT2-01-17 | Exception E16: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser redirect left the granted source scope; no data changed | — |
| TS-UC-AUT2-01-18 | Exception E17: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | MCP operation deadline expired; no data changed | — |
| TS-UC-AUT2-01-19 | Exception E18: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser response byte budget exceeded; no data changed | — |
| TS-UC-AUT2-01-20 | Exception E19: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser source returned an unsuccessful status; no data changed | — |
| TS-UC-AUT2-01-21 | Exception E20: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser source did not return a static HTML page; no data changed | — |
| TS-UC-AUT2-01-22 | Exception E21: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | asyncio reported process exit without a return code; no data changed | likely covered by test_process_wait_and_exit [tools/test_mcp_stdio.py:91-102](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/tools/test_mcp_stdio.py#L91-L102) |
| TS-UC-AUT2-01-23 | Exception E22: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser download limit exceeded; no data changed | — |
| TS-UC-AUT2-01-24 | Exception E23: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser source returned no pages within the granted scope; no data changed | — |
| TS-UC-AUT2-01-25 | Exception E24: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser completion could not be acknowledged; no data changed | likely covered by test_omniroute_request_and_results [chat/test_web_search.py:480-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/chat/test_web_search.py#L480-L508) |
| TS-UC-AUT2-01-26 | Exception E25: guard [tools/browser_public.py:636-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L636-L637) [tools/browser_public.py:656-656](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L656-L656) | Browser result envelope exceeded its limit; no data changed | likely covered by test_to_thread_joined_waits_for_thread_on_cancel [core/test_event_loop_offload.py:346-364](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_event_loop_offload.py#L346-L364) |

## UC-AUT2-08: Update a chat to-do item

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-08-01 | patch todo Chat To-Do Item: main flow [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | the postconditions hold | — |
| TS-UC-AUT2-08-02 | Exception E1: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | ; no data changed | — |
| TS-UC-AUT2-08-03 | Exception E2: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-08-04 | Exception E3: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-08-05 | Exception E4: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-08-06 | Exception E5: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Workspace not found; no data changed | — |
| TS-UC-AUT2-08-07 | Exception E6: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Conversation not found; no data changed | — |
| TS-UC-AUT2-08-08 | Exception E7: guard [todos/api.ts:70-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L70-L70) | Todo not found; no data changed | — |

## UC-AUT2-02: Recover failed browser read job dispatch

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-02-01 | recover failed dispatch BrowserReadJob: main flow [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | the postconditions hold | — |
| TS-UC-AUT2-02-02 | Exception E1: guard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | Browser cleanup could not be acknowledged; no data changed | — |
| TS-UC-AUT2-02-03 | Exception E2: guard [tools/browser_public.py:728-729](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser_public.py#L728-L729) | Browser job not found; no data changed | — |

## UC-AUT2-09: Replace the chat to-do list

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-09-01 | replace todos Chat To-Do Item: main flow [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | the postconditions hold | — |
| TS-UC-AUT2-09-02 | Exception E1: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | ; no data changed | — |
| TS-UC-AUT2-09-03 | Exception E2: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A positive actor ID is required; no data changed | — |
| TS-UC-AUT2-09-04 | Exception E3: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUT2-09-05 | Exception E4: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | A positive membership revision is required; no data changed | — |
| TS-UC-AUT2-09-06 | Exception E5: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | Workspace not found; no data changed | — |
| TS-UC-AUT2-09-07 | Exception E6: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | At most 50 todos are allowed; no data changed | — |
| TS-UC-AUT2-09-08 | Exception E7: guard [todos/api.ts:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L48-L48) | Conversation not found; no data changed | — |

## UC-AUT2-10: View/Search chat todo

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-10-01 | View/Search chat todo: main flow [todos/api.ts:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/todos/api.ts#L36-L36) | the postconditions hold | — |

## UC-AUT2-11: Load more

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUT2-11-01 | Load more: main flow [dashboard/api.ts:579-579](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L579-L579) | the postconditions hold | — |

