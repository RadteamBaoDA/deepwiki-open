# Test Scenarios: Workspace membership and invitation sharing

> Coverage is estimated from test names.

## UC-OWN-07: Revoke a workspace invitation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-07-01 | DELETE /api/v1/workspaces/{workspace_id}/invitations/{invitation_id}: main flow [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | the postconditions hold | — |
| TS-UC-OWN-07-02 | Exception E1: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-07-03 | Exception E2: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Workspace not found; no data changed | — |
| TS-UC-OWN-07-04 | Exception E3: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Workspace not found; no data changed | — |
| TS-UC-OWN-07-05 | Exception E4: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Workspace owner required; no data changed | — |
| TS-UC-OWN-07-06 | Exception E5: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Member not found; no data changed | — |
| TS-UC-OWN-07-07 | Exception E6: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-07-08 | Exception E7: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-07-09 | Exception E8: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Invitation not found; no data changed | — |
| TS-UC-OWN-07-10 | Exception E9: guard [workspaces/routes.py:264-265](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L264-L265) | Invalid workspace revision; no data changed | — |

## UC-OWN-09: DELETE /api/v1/workspaces/{workspace_id}/members/{user id} Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-09-01 | DELETE /api/v1/workspaces/{workspace_id}/members/{user id}: main flow [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | the postconditions hold | — |
| TS-UC-OWN-09-02 | Exception E1: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-09-03 | Exception E2: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace not found; no data changed | — |
| TS-UC-OWN-09-04 | Exception E3: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace not found; no data changed | — |
| TS-UC-OWN-09-05 | Exception E4: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace owner required; no data changed | — |
| TS-UC-OWN-09-06 | Exception E5: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Member not found; no data changed | — |
| TS-UC-OWN-09-07 | Exception E6: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-09-08 | Exception E7: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-09-09 | Exception E8: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Member not found; no data changed | — |
| TS-UC-OWN-09-10 | Exception E9: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace owner cannot be removed; no data changed | — |
| TS-UC-OWN-09-11 | Exception E10: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Invalid workspace revision; no data changed | — |

## UC-OWN-03: GET /api/v1/auth/google/callback WorkspaceInvitation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-03-01 | GET /api/v1/auth/google/callback: main flow [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | the postconditions hold | — |
| TS-UC-OWN-03-02 | Exception E1: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Authentication is temporarily unavailable; no data changed | — |
| TS-UC-OWN-03-03 | Exception E2: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-03-04 | Exception E3: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | Invitation is no longer available; no data changed | — |
| TS-UC-OWN-03-05 | Exception E4: guard [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | invariant violated: row must not be None; no data changed | — |
| TS-UC-OWN-03-06 | Boundary values of sub [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of sub

| Value | Result |
|---|---|
| 255 | accepted [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |
| 256 | rejected [auth/routes.py:1031-1032](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1031-L1032) |

## UC-OWN-04: GET /api/v1/auth/google/status Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-04-01 | GET /api/v1/auth/google/status: main flow [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | the postconditions hold | — |
| TS-UC-OWN-04-02 | Exception E1: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |
| TS-UC-OWN-04-03 | Exception E2: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |
| TS-UC-OWN-04-04 | Exception E3: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |
| TS-UC-OWN-04-05 | Exception E4: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-04-06 | Exception E5: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-04-07 | Exception E6: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-04-08 | Exception E7: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-04-09 | Exception E8: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |

## UC-OWN-14: GET /api/v1/auth/setup-status Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-14-01 | GET /api/v1/auth/setup-status: main flow [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | the postconditions hold | — |
| TS-UC-OWN-14-02 | Boundary values of citations [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |
| 41 | rejected [auth/routes.py:234-235](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L234-L235) |

## UC-OWN-08: List chat templates for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-08-01 | GET /api/v1/chat/templates: main flow [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | the postconditions hold | — |
| TS-UC-OWN-08-02 | Exception E1: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-08-03 | Exception E2: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-08-04 | Exception E3: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-08-05 | Exception E4: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-08-06 | Exception E5: guard [chat/templates_routes.py:23-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/templates_routes.py#L23-L27) | Workspace not found; no data changed | — |

## UC-OWN-10: Read agent run activity for a conversation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-10-01 | GET /api/v1/conversations/{Conversation}/agent-runs/{run_id}/activity: main flow [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | the postconditions hold | — |
| TS-UC-OWN-10-02 | Exception E1: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-10-03 | Exception E2: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-10-04 | Exception E3: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-10-05 | Exception E4: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-10-06 | Exception E5: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Workspace not found; no data changed | — |
| TS-UC-OWN-10-07 | Exception E6: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Workspace owner required; no data changed | — |
| TS-UC-OWN-10-08 | Exception E7: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | Conversation not found; no data changed | — |
| TS-UC-OWN-10-09 | Exception E8: guard [chat/routes.py:324-327](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L324-L327) | This temporary conversation has expired; no data changed | — |

## UC-OWN-02: GET /api/v1/realtime/snapshot Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-02-01 | GET /api/v1/realtime/snapshot: main flow [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | the postconditions hold | — |
| TS-UC-OWN-02-02 | Exception E1: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace ID is required; no data changed | — |
| TS-UC-OWN-02-03 | Exception E2: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace owner is required; no data changed | — |
| TS-UC-OWN-02-04 | Exception E3: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-02-05 | Exception E4: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-02-06 | Exception E5: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-02-07 | Exception E6: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-02-08 | Exception E7: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-02-09 | Exception E8: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-02-10 | Exception E9: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Authentication required; no data changed | — |
| TS-UC-OWN-02-11 | Exception E10: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | ; no data changed | — |
| TS-UC-OWN-02-12 | Exception E11: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | ; no data changed | — |
| TS-UC-OWN-02-13 | Exception E12: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Workspace not found; no data changed | — |
| TS-UC-OWN-02-14 | Exception E13: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-02-15 | Exception E14: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-OWN-02-16 | Exception E15: guard [realtime/routes.py:446-447](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/routes.py#L446-L447) | A valid source ID and positive generation are required; no data changed | — |

## UC-OWN-18: List workspaces for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-18-01 | GET /api/v1/workspaces: main flow [workspaces/routes.py:186-187](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L186-L187) | the postconditions hold | — |

## UC-OWN-06: List workspace invitations

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-06-01 | GET /api/v1/workspaces/{workspace_id}/invitations: main flow [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | the postconditions hold | — |
| TS-UC-OWN-06-02 | Exception E1: guard [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-06-03 | Exception E2: guard [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-06-04 | Exception E3: guard [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-06-05 | Exception E4: guard [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | Workspace not found; no data changed | — |
| TS-UC-OWN-06-06 | Exception E5: guard [workspaces/routes.py:214-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L214-L215) | Workspace owner required; no data changed | — |

## UC-OWN-17: Rename workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-17-01 | PATCH /api/v1/workspaces/{workspace_id}: main flow [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | the postconditions hold | — |
| TS-UC-OWN-17-02 | Exception E1: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-17-03 | Exception E2: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace not found; no data changed | — |
| TS-UC-OWN-17-04 | Exception E3: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace not found; no data changed | — |
| TS-UC-OWN-17-05 | Exception E4: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace owner required; no data changed | — |
| TS-UC-OWN-17-06 | Exception E5: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Member not found; no data changed | — |
| TS-UC-OWN-17-07 | Exception E6: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-17-08 | Exception E7: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-17-09 | Exception E8: guard [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Invalid workspace name; no data changed | — |
| TS-UC-OWN-17-10 | Exception E9: validation [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | Invalid workspace name; nameRequired; no data changed | — |
| TS-UC-OWN-17-11 | Boundary values of Rule name [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 1 | accepted [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 160 | accepted [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |
| 161 | rejected [workspaces/routes.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L197-L198) |

## UC-OWN-05: POST /api/v1/workspaces/{workspace_id}/invitations WorkspaceInvitation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-05-01 | POST /api/v1/workspaces/{workspace_id}/invitations: main flow [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | the postconditions hold | — |
| TS-UC-OWN-05-02 | Exception E1: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-05-03 | Exception E2: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Workspace not found; no data changed | — |
| TS-UC-OWN-05-04 | Exception E3: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Workspace not found; no data changed | — |
| TS-UC-OWN-05-05 | Exception E4: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Workspace owner required; no data changed | — |
| TS-UC-OWN-05-06 | Exception E5: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Member not found; no data changed | — |
| TS-UC-OWN-05-07 | Exception E6: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-05-08 | Exception E7: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-05-09 | Exception E8: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Invalid invitation email; no data changed | — |
| TS-UC-OWN-05-10 | Exception E9: guard [workspaces/routes.py:238-239](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L238-L239) | Invalid email identifier; no data changed | — |

## UC-OWN-11: Record live map terms review

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-11-01 | PUT /api/v1/live-map/{workspace_id}/{provider id}/terms-review: main flow [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | the postconditions hold | — |
| TS-UC-OWN-11-02 | Exception E1: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Instance operator required; no data changed | — |
| TS-UC-OWN-11-03 | Exception E2: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-OWN-11-04 | Exception E3: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Explicit boolean multi-workspace gate is required; no data changed | — |
| TS-UC-OWN-11-05 | Exception E4: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Discover actor and workspace owner before account admission; no data changed | — |
| TS-UC-OWN-11-06 | Exception E5: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-OWN-11-07 | Exception E6: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-OWN-11-08 | Exception E7: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Workspace not found; no data changed | — |
| TS-UC-OWN-11-09 | Exception E8: guard [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | Authentication required | — |
| TS-UC-OWN-11-10 | Exception E9: validation [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | dueInstantOffsetRequired; no data changed | — |
| TS-UC-OWN-11-11 | Boundary values of citations [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |
| 41 | rejected [dashboard/live_config_routes.py:158-159](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_config_routes.py#L158-L159) |

## UC-OWN-12: Share document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-12-01 | Share (Share document): main flow [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | the postconditions hold | — |
| TS-UC-OWN-12-02 | Exception E1: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | ; no data changed | — |
| TS-UC-OWN-12-03 | Exception E2: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-12-04 | Exception E3: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace not found; no data changed | — |
| TS-UC-OWN-12-05 | Exception E4: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-OWN-12-06 | Exception E5: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-12-07 | Exception E6: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-12-08 | Exception E7: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Share not found; no data changed | — |
| TS-UC-OWN-12-09 | Exception E8: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Invalid workspace revision; no data changed | — |

## UC-OWN-13: Delete document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-13-01 | Delete document (Document detail): main flow [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | the postconditions hold | — |
| TS-UC-OWN-13-02 | Exception E1: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | ; no data changed | — |
| TS-UC-OWN-13-03 | Exception E2: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Actor must be included in the initial account lock set; no data changed | — |
| TS-UC-OWN-13-04 | Exception E3: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace not found; no data changed | — |
| TS-UC-OWN-13-05 | Exception E4: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-OWN-13-06 | Exception E5: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace revision is required; no data changed | — |
| TS-UC-OWN-13-07 | Exception E6: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Workspace revision changed; no data changed | — |
| TS-UC-OWN-13-08 | Exception E7: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Share not found; no data changed | — |
| TS-UC-OWN-13-09 | Exception E8: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Invalid workspace revision; no data changed | — |

## UC-OWN-01: Create owner Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-01-01 | setup page Account Owner: main flow [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | the postconditions hold | — |
| TS-UC-OWN-01-02 | Exception E1: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | CSRF protection is not configured; no data changed | — |
| TS-UC-OWN-01-03 | Exception E2: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Owner setup is not configured; no data changed | — |
| TS-UC-OWN-01-04 | Exception E3: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-01-05 | Exception E4: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup token is invalid; no data changed | — |
| TS-UC-OWN-01-06 | Exception E5: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | CSRF token is invalid; no data changed | likely covered by test_csrf_cookie_expires_on_server [tests/test_auth_session.py:129-138](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/test_auth_session.py#L129-L138) |
| TS-UC-OWN-01-07 | Exception E6: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-OWN-01-08 | Exception E7: guard [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | A real password hash is required; no data changed | — |
| TS-UC-OWN-01-09 | Exception E8: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Passwords do not match. | — |
| TS-UC-OWN-01-10 | Exception E9: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Enter the setup token. | — |
| TS-UC-OWN-01-11 | Exception E10: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Use at least 12 characters. | — |
| TS-UC-OWN-01-12 | Exception E11: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup could not be completed. | — |
| TS-UC-OWN-01-13 | Exception E12: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Passwords do not match. | — |
| TS-UC-OWN-01-14 | Exception E13: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Enter the setup token. | — |
| TS-UC-OWN-01-15 | Exception E14: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Use at least 12 characters. | — |
| TS-UC-OWN-01-16 | Exception E15: error_handler [setup/page.tsx:46-46](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L46-L46) [setup/page.tsx:47-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/setup/page.tsx#L47-L51) | Setup could not be completed. | — |

## UC-OWN-15: submit response input Account Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-15-01 | submit response input Account Owner: main flow [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | the postconditions hold | — |
| TS-UC-OWN-15-02 | Exception E1: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | ; no data changed | — |
| TS-UC-OWN-15-03 | Exception E2: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-15-04 | Exception E3: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-15-05 | Exception E4: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-15-06 | Exception E5: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-15-07 | Exception E6: guard [chat/api.ts:552-552](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/api.ts#L552-L552) | Workspace not found; no data changed | — |

## UC-OWN-16: Accept workspace invitation

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-16-01 | use invite requests WorkspaceMembership: main flow [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | the postconditions hold | — |
| TS-UC-OWN-16-02 | Exception E1: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | ; no data changed | likely covered by drops in-flight requests on leave and rejects stale completions [sources/connector-units.test.tsx:192-208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-units.test.tsx#L192-L208) |
| TS-UC-OWN-16-03 | Exception E2: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Invitation acceptance is not enabled; no data changed | — |
| TS-UC-OWN-16-04 | Exception E3: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-16-05 | Exception E4: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Too many invitation attempts; no data changed | — |
| TS-UC-OWN-16-06 | Exception E5: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Origin is not allowed; no data changed | — |
| TS-UC-OWN-16-07 | Exception E6: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-16-08 | Exception E7: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-16-09 | Exception E8: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-16-10 | Exception E9: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Invalid email identifier; no data changed | — |
| TS-UC-OWN-16-11 | Exception E10: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A positive actor ID is required; no data changed | — |
| TS-UC-OWN-16-12 | Exception E11: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-OWN-16-13 | Exception E12: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | A positive membership revision is required; no data changed | — |
| TS-UC-OWN-16-14 | Exception E13: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | Authentication required; no data changed | — |
| TS-UC-OWN-16-15 | Exception E14: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | CSRF token is invalid; no data changed | — |
| TS-UC-OWN-16-16 | Exception E15: guard [invite/invite-accept.tsx:220-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L220-L221) | CSRF protection is not configured; no data changed | — |

## UC-OWN-20: View/Search Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-20-01 | View/Search Owner: main flow [core/realtime-connection.ts:272-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/realtime-connection.ts#L272-L272) | the postconditions hold | — |

## UC-OWN-19: View/Search Owner

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-OWN-19-01 | View/Search Owner: main flow [knowledge/api.ts:895-895](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L895-L895) [knowledge/api.ts:900-900](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L900-L900) | the postconditions hold | — |

