# Test Scenarios: Knowledge document search, retrieval and sharing

> Coverage is estimated from test names.

## UC-WORK-01: Grant workspace share

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WORK-01-01 | grant WorkspaceShare: main flow [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | the postconditions hold | likely covered by test_regrant_bumps_share_revision_and_noop_when_in_effect [core/test_workspace_shares.py:153-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L153-L167) |
| TS-UC-WORK-01-02 | Exception E1: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | ; no data changed | — |
| TS-UC-WORK-01-03 | Exception E2: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-WORK-01-04 | Exception E3: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A positive actor ID is required; no data changed | — |
| TS-UC-WORK-01-05 | Exception E4: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WORK-01-06 | Exception E5: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | A positive membership revision is required; no data changed | likely covered by test_cas_is_target_membership_revision [core/test_workspace_shares.py:48-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L48-L55) |
| TS-UC-WORK-01-07 | Exception E6: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace not found; no data changed | — |
| TS-UC-WORK-01-08 | Exception E7: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-WORK-01-09 | Exception E8: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace revision is required; no data changed | — |
| TS-UC-WORK-01-10 | Exception E9: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Workspace revision changed; no data changed | — |
| TS-UC-WORK-01-11 | Exception E10: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) | Resource not found; no data changed | — |
| TS-UC-WORK-01-12 | Exception E11: guard [dashboard/brief-sharing.tsx:38-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L38-L48) |  | — |

## UC-WORK-02: Search workspace documents from the context picker

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WORK-02-01 | search documents WorkspaceShare: main flow [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | the postconditions hold | — |
| TS-UC-WORK-02-02 | Exception E1: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | ; no data changed | — |
| TS-UC-WORK-02-03 | Exception E2: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive actor ID is required; no data changed | — |
| TS-UC-WORK-02-04 | Exception E3: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-WORK-02-05 | Exception E4: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A positive membership revision is required; no data changed | — |
| TS-UC-WORK-02-06 | Exception E5: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace ID is required; no data changed | — |
| TS-UC-WORK-02-07 | Exception E6: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-WORK-02-08 | Exception E7: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Instance operator identity is required; no data changed | — |
| TS-UC-WORK-02-09 | Exception E8: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace owner is required; no data changed | — |
| TS-UC-WORK-02-10 | Exception E9: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-WORK-02-11 | Exception E10: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | invariant violated: unexpected type for workspace; no data changed | — |
| TS-UC-WORK-02-12 | Exception E11: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Search source fence exceeds its supported bound; no data changed | — |
| TS-UC-WORK-02-13 | Exception E12: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | invariant violated: unexpected type for workspace; no data changed | — |
| TS-UC-WORK-02-14 | Exception E13: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Search results changed; retry; no data changed | likely covered by test_granted_resource_ids_sql_and_owner_rejected [core/test_workspace_shares.py:77-132](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L77-L132) |
| TS-UC-WORK-02-15 | Exception E14: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | A PublicationFence is required; no data changed | — |
| TS-UC-WORK-02-16 | Exception E15: guard [search/api.ts:66-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/api.ts#L66-L70) | Authentication required; no data changed | — |

## UC-WORK-04: View/Search WorkspaceShare

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WORK-04-01 | View/Search WorkspaceShare: main flow [knowledge/api.ts:385-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L385-L385) [knowledge/api.ts:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L346-L346) | the postconditions hold | — |

## UC-WORK-03: View/Search WorkspaceShare

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-WORK-03-01 | View/Search WorkspaceShare: main flow [knowledge/api.ts:337-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L337-L337) [knowledge/api.ts:341-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L341-L341) | the postconditions hold | — |

