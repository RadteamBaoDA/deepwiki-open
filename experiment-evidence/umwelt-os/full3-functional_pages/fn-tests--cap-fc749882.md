# Test Scenarios: Owner-Scoped Data Integration and Agent Tools

> Coverage is estimated from test names.

## UC-AUTH-20: Revoke another sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-20-01 | DELETE /api/v1/auth/sessions/{session id}: main flow [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | the postconditions hold | — |
| TS-UC-AUTH-20-02 | Exception E1: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found; no data changed | — |
| TS-UC-AUTH-20-03 | Exception E2: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Use logout to end the current session; no data changed | — |
| TS-UC-AUTH-20-04 | Exception E3: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found | — |

## UC-AUTH-10: DELETE /api/v1/workspaces/{workspace_id}/members/{user id} Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-10-01 | DELETE /api/v1/workspaces/{workspace_id}/members/{user id}: main flow [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | the postconditions hold | — |
| TS-UC-AUTH-10-02 | Exception E1: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-10-03 | Exception E2: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Member not found; no data changed | — |
| TS-UC-AUTH-10-04 | Exception E3: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Workspace owner cannot be removed; no data changed | — |
| TS-UC-AUTH-10-05 | Exception E4: guard [workspaces/routes.py:281-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/routes.py#L281-L282) | Invalid workspace revision; no data changed | — |

## UC-AUTH-14: Retrieve the result of an agent browser job

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-14-01 | GET /api/v1/agent-browser-jobs/{job_id}: main flow [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | the postconditions hold | — |
| TS-UC-AUTH-14-02 | Exception E1: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-14-03 | Exception E2: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-14-04 | Exception E3: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-14-05 | Exception E4: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-14-06 | Exception E5: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUTH-14-07 | Exception E6: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUTH-14-08 | Exception E7: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-14-09 | Exception E8: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-14-10 | Exception E9: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Browser job not found; no data changed | — |
| TS-UC-AUTH-14-11 | Exception E10: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-AUTH-14-12 | Exception E11: validation [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Browser request arguments are invalid; no data changed | — |
| TS-UC-AUTH-14-13 | Boundary values of Row citations [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) |
| 41 | rejected [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) |

## UC-AUTH-07: GET /api/v1/auth/google/status Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-07-01 | GET /api/v1/auth/google/status: main flow [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | the postconditions hold | — |
| TS-UC-AUTH-07-02 | Exception E1: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |
| TS-UC-AUTH-07-03 | Exception E2: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |
| TS-UC-AUTH-07-04 | Exception E3: guard [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required | — |
| TS-UC-AUTH-07-05 | Exception E4: guard (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/routes.py:617-618](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L617-L618) | Authentication required; no data changed | — |

## UC-AUTH-01: GET /api/v1/auth/session Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-01-01 | GET /api/v1/auth/session: main flow [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | the postconditions hold | — |
| TS-UC-AUTH-01-02 | Exception E1: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-03 | Exception E2: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-04 | Exception E3: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required | — |
| TS-UC-AUTH-01-05 | Exception E4: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF protection is not configured | — |
| TS-UC-AUTH-01-06 | Exception E5: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF token is invalid | — |
| TS-UC-AUTH-01-07 | Exception E6: guard (only when `isinstance(idle_hours, int) and not isinstance(idle_hours, bool) and seen is not None`) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-08 | Exception E7: guard (only when `csrf_is_current`) [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | invariant violated: existing_token must not be None | — |
| TS-UC-AUTH-01-09 | Boundary values of Row citations [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| 41 | rejected [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |

## UC-AUTH-13: Fetch agent browser access grant for a connector source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-13-01 | GET /api/v1/connectors/sources/{source_id}/agent-browser-grant: main flow [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | the postconditions hold | — |
| TS-UC-AUTH-13-02 | Exception E1: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-13-03 | Exception E2: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-13-04 | Exception E3: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-13-05 | Exception E4: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-13-06 | Exception E5: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-13-07 | Exception E6: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-13-08 | Exception E7: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-13-09 | Exception E8: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Locked source snapshot generation mismatch; no data changed | — |
| TS-UC-AUTH-13-10 | Exception E9: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Web source URL is unavailable; no data changed | — |
| TS-UC-AUTH-13-11 | Exception E10: guard [connectors/routes.py:428-428](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L428-L428) | Browser grant requires an unambiguous credential-free HTTPS source URL; no data changed | — |

## UC-AUTH-15: Read onboarding settings for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-15-01 | GET /api/v1/settings/onboarding: main flow [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) | the postconditions hold | — |
| TS-UC-AUTH-15-02 | Exception E1: guard [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) | Positive actor and explicit configured feature flag are required; no data changed | — |
| TS-UC-AUTH-15-03 | Exception E2: guard [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-15-04 | Exception E3: guard [settings/onboarding_routes.py:20-21](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/onboarding_routes.py#L20-L21) | Authentication required; no data changed | — |

## UC-AUTH-05: GET /github/oauth/callback/{source_id}/github/status Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-05-01 | GET /github/oauth/callback/{source_id}/github/status: main flow [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | the postconditions hold | — |
| TS-UC-AUTH-05-02 | Exception E1: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-05-03 | Exception E2: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-05-04 | Exception E3: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-05-05 | Exception E4: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-05-06 | Exception E5: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-05-07 | Exception E6: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-05-08 | Exception E7: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-05-09 | Exception E8: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | GitHub resource cursor order or turn is invalid; no data changed | — |
| TS-UC-AUTH-05-10 | Exception E9: guard [_routes/oauth.py:267-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/oauth.py#L267-L268) | GitHub cursor exceeds 4096 UTF-8 bytes; no data changed | — |

## UC-AUTH-03: Read the workflow catalog for a workspace

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-03-01 | GET /n8n/workflows/catalog: main flow [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | the postconditions hold | — |
| TS-UC-AUTH-03-02 | Exception E1: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-03-03 | Exception E2: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-03-04 | Exception E3: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-03-05 | Exception E4: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-03-06 | Exception E5: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-03-07 | Exception E6: guard [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) | Exact actor session must belong to the initial account set; no data changed | — |

## UC-AUTH-04: Retrieve managed connector configuration for a source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-04-01 | GET /n8n/workflows/{source_id}/configuration: main flow [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | the postconditions hold | — |
| TS-UC-AUTH-04-02 | Exception E1: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-04-03 | Exception E2: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-04-04 | Exception E3: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-04-05 | Exception E4: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-04-06 | Exception E5: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-04-07 | Exception E6: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-04-08 | Exception E7: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Source not found; no data changed | — |
| TS-UC-AUTH-04-09 | Exception E8: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | Source not found; no data changed | — |
| TS-UC-AUTH-04-10 | Exception E9: guard [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | This source has no managed connector configuration; no data changed | — |
| TS-UC-AUTH-04-11 | Boundary values of Row citations [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |
| 41 | rejected [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |

## UC-AUTH-09: List GitHub peers for a connected source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-09-01 | GET /{source_id}/github/peers: main flow [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | the postconditions hold | — |
| TS-UC-AUTH-09-02 | Exception E1: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-09-03 | Exception E2: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-09-04 | Exception E3: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-09-05 | Exception E4: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-09-06 | Exception E5: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-09-07 | Exception E6: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-09-08 | Exception E7: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-09-09 | Exception E8: guard [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | Source not found; no data changed | — |
| TS-UC-AUTH-09-10 | Exception E9: validation [_routes/peers.py:112-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L112-L113) | dueInstantOffsetRequired; no data changed | — |

## UC-AUTH-06: Read the summary of a GitHub source

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-06-01 | GET /{source_id}/github/summary: main flow [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | the postconditions hold | — |
| TS-UC-AUTH-06-02 | Exception E1: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-06-03 | Exception E2: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-06-04 | Exception E3: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-06-05 | Exception E4: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-06-06 | Exception E5: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-06-07 | Exception E6: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-06-08 | Exception E7: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-06-09 | Exception E8: guard [_routes/peers.py:42-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/peers.py#L42-L43) | GitHub source not found; no data changed | — |

## UC-AUTH-08: Invoke Agent Browser Tool Request

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-08-01 | POST /api/v1/agent-browser-jobs/invoke: main flow [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | the postconditions hold | — |
| TS-UC-AUTH-08-02 | Exception E1: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool invocation exceeds the request size limit; no data changed | — |
| TS-UC-AUTH-08-03 | Exception E2: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Invalid tool invocation; no data changed | — |
| TS-UC-AUTH-08-04 | Exception E3: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-08-05 | Exception E4: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-08-06 | Exception E5: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-08-07 | Exception E6: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool permissions must be nonempty strings within the supported bound; no data changed | — |
| TS-UC-AUTH-08-08 | Exception E7: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Unknown tool or version; no data changed | — |
| TS-UC-AUTH-08-09 | Exception E8: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool destination is not granted; no data changed | — |
| TS-UC-AUTH-08-10 | Exception E9: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Execution principal has no authorized scope; no data changed | — |
| TS-UC-AUTH-08-11 | Exception E10: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool arguments do not match its registered schema; no data changed | likely covered by test_register_and_unregister_tool [core/test_tools_registry.py:230-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_tools_registry.py#L230-L258) |
| TS-UC-AUTH-08-12 | Exception E11: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Schema or data exceeds the configured size limit; no data changed | likely covered by test_size_limits_for_instance_and_schema [core/test_tool_validator_bounds.py:57-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_tool_validator_bounds.py#L57-L65) |
| TS-UC-AUTH-08-13 | Exception E12: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool schema must be a JSON object; no data changed | — |
| TS-UC-AUTH-08-14 | Exception E13: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Schema exceeds the configured size limit; no data changed | — |
| TS-UC-AUTH-08-15 | Exception E14: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Schema nesting exceeds the supported bound; no data changed | — |
| TS-UC-AUTH-08-16 | Exception E15: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool arguments exceed their size limit; no data changed | — |
| TS-UC-AUTH-08-17 | Boundary values of Context items [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUTH-08-18 | Boundary values of Rule name [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUTH-08-19 | Boundary values of Tool invocation version [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Context items

| Value | Result |
|---|---|
| 100 | accepted [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 101 | rejected [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 1 | accepted [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 160 | accepted [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 161 | rejected [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

### Boundary values of Tool invocation version

| Value | Result |
|---|---|
| 40 | accepted [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 41 | rejected [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

## UC-AUTH-16: POST /api/v1/auth/reauthenticate Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-16-01 | POST /api/v1/auth/reauthenticate: main flow [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | the postconditions hold | — |
| TS-UC-AUTH-16-02 | Exception E1: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-16-03 | Exception E2: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-16-04 | Exception E3: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-16-05 | Exception E4: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | _PASSWORD_INCORRECT; no data changed | — |
| TS-UC-AUTH-16-06 | Exception E5: validation [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | chat SQL reader password must be printable ASCII without spaces; Password must contain 12 to 128 characters; no data changed | — |
| TS-UC-AUTH-16-07 | Boundary values of Reauthenticate password [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Reauthenticate password

| Value | Result |
|---|---|
| 0 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 1 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 128 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 129 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

## UC-AUTH-19: Revoke other sign-in sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-19-01 | POST /api/v1/auth/sessions/revoke-others: main flow [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) | the postconditions hold | — |

## UC-AUTH-27: Validate external workflow draft

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-27-01 | POST /n8n/workflows/{source_id}/validate-draft: main flow [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | the postconditions hold | — |
| TS-UC-AUTH-27-02 | Exception E1: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-27-03 | Exception E2: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-27-04 | Exception E3: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-27-05 | Exception E4: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-27-06 | Exception E5: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-27-07 | Exception E6: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-27-08 | Exception E7: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Source not found; no data changed | — |
| TS-UC-AUTH-27-09 | Exception E8: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Active packaged connector required; no data changed | — |
| TS-UC-AUTH-27-10 | Exception E9: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Source generation changed; reload before validating; no data changed | — |
| TS-UC-AUTH-27-11 | Exception E10: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Connector configuration revision changed; reload before validating; no data changed | — |
| TS-UC-AUTH-27-12 | Exception E11: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Authentication mode does not match the provider; no data changed | — |
| TS-UC-AUTH-27-13 | Exception E12: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Provider bearer credentials require the Authorization header; no data changed | — |
| TS-UC-AUTH-27-14 | Exception E13: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Native provider configuration contains unsupported fields; no data changed | — |
| TS-UC-AUTH-27-15 | Exception E14: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Provider history mode does not match its collection contract; no data changed | — |
| TS-UC-AUTH-27-16 | Exception E15: guard [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | Native provider request timeout cannot exceed 30 seconds; no data changed | — |
| TS-UC-AUTH-27-17 | Boundary values of Rule name [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUTH-27-18 | Boundary values of Row citations [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Rule name

| Value | Result |
|---|---|
| 0 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 1 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 160 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 161 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |

### Boundary values of Row citations

| Value | Result |
|---|---|
| 40 | accepted [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| 41 | rejected [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |

## UC-AUTH-12: HOUR Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-12-01 | HOUR: main flow [worker/main.py:528-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L528-L528) | the postconditions hold | — |

## UC-AUTH-02: Delete document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-02-01 | delete document Sign-in session: main flow [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | the postconditions hold | — |
| TS-UC-AUTH-02-02 | Exception E1: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | ; no data changed | — |
| TS-UC-AUTH-02-03 | Exception E2: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Unknown cleanup owner code; no data changed | — |
| TS-UC-AUTH-02-04 | Exception E3: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-02-05 | Exception E4: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-02-06 | Exception E5: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-02-07 | Exception E6: guard [knowledge/api.ts:378-378](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L378-L378) | Exact actor session must belong to the initial account set; no data changed | — |

## UC-AUTH-17: Share document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-17-01 | Share (Share document): main flow [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | the postconditions hold | — |
| TS-UC-AUTH-17-02 | Exception E1: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | ; no data changed | — |
| TS-UC-AUTH-17-03 | Exception E2: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-17-04 | Exception E3: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-AUTH-17-05 | Exception E4: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Share not found; no data changed | — |
| TS-UC-AUTH-17-06 | Exception E5: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Invalid workspace revision; no data changed | — |

## UC-AUTH-18: Delete document

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-18-01 | Delete document (Document detail): main flow [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | the postconditions hold | — |
| TS-UC-AUTH-18-02 | Exception E1: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | ; no data changed | — |
| TS-UC-AUTH-18-03 | Exception E2: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-18-04 | Exception E3: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Member not found; no data changed | likely covered by test_cas_target_not_member_and_actor_not_owner [core/test_workspace_shares.py:56-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_shares.py#L56-L70) |
| TS-UC-AUTH-18-05 | Exception E4: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Share not found; no data changed | — |
| TS-UC-AUTH-18-06 | Exception E5: guard [knowledge/api.ts:919-919](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L919-L919) | Invalid workspace revision; no data changed | — |

## UC-AUTH-23: Save document content

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-23-01 | update document Sign-in session: main flow [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | the postconditions hold | — |
| TS-UC-AUTH-23-02 | Exception E1: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | ; no data changed | — |
| TS-UC-AUTH-23-03 | Exception E2: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-23-04 | Exception E3: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-23-05 | Exception E4: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-23-06 | Exception E5: guard [knowledge/api.ts:362-362](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L362-L362) | Exact actor session must belong to the initial account set; no data changed | — |

## UC-AUTH-11: Start sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-11-01 | mutation fn Sign-in session: main flow [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | the postconditions hold | — |
| TS-UC-AUTH-11-02 | Exception E1: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | ; no data changed | — |
| TS-UC-AUTH-11-03 | Exception E2: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Google sign-in is not configured; no data changed | — |
| TS-UC-AUTH-11-04 | Exception E3: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-11-05 | Exception E4: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-11-06 | Exception E5: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation is no longer available; no data changed | — |
| TS-UC-AUTH-11-07 | Exception E6: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | invariant violated: row must not be None; no data changed | — |
| TS-UC-AUTH-11-08 | Exception E7: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Origin is not allowed; no data changed | — |
| TS-UC-AUTH-11-09 | Exception E8: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF token is invalid | — |
| TS-UC-AUTH-11-10 | Exception E9: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Authentication required | — |
| TS-UC-AUTH-11-11 | Exception E10: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF token is invalid | — |
| TS-UC-AUTH-11-12 | Exception E11: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Reauthentication required | — |
| TS-UC-AUTH-11-13 | Exception E12: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Authentication is temporarily unavailable | — |
| TS-UC-AUTH-11-14 | Exception E13: guard (only when `body.purpose in {"login", "invitation"}`) [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-11-15 | Exception E14: guard (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation acceptance is not enabled; no data changed | — |
| TS-UC-AUTH-11-16 | Exception E15: guard (only when `body.purpose in {"login", "invitation"} and body.purpose == "invitation"`) [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation enrollment requires anonymous bearer proof; no data changed | — |

## UC-AUTH-25: Sign in as the owner account Sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-25-01 | use login requests Sign-in session: main flow [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | the postconditions hold | likely covered by test_auth_hashing_runs_off_loop [core/test_event_loop_offload.py:169-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_event_loop_offload.py#L169-L225) |
| TS-UC-AUTH-25-02 | Exception E1: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | ; no data changed | — |
| TS-UC-AUTH-25-03 | Exception E2: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Google sign-in is not configured; no data changed | — |
| TS-UC-AUTH-25-04 | Exception E3: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-25-05 | Exception E4: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-25-06 | Exception E5: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Invitation is no longer available; no data changed | — |
| TS-UC-AUTH-25-07 | Exception E6: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | invariant violated: row must not be None; no data changed | — |
| TS-UC-AUTH-25-08 | Exception E7: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Origin is not allowed; no data changed | — |
| TS-UC-AUTH-25-09 | Exception E8: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | CSRF token is invalid | — |
| TS-UC-AUTH-25-10 | Exception E9: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Authentication required | — |
| TS-UC-AUTH-25-11 | Exception E10: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | CSRF token is invalid | — |
| TS-UC-AUTH-25-12 | Exception E11: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Reauthentication required | — |
| TS-UC-AUTH-25-13 | Exception E12: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Authentication is temporarily unavailable | — |
| TS-UC-AUTH-25-14 | Exception E13: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Unsafe authorization URL | — |
| TS-UC-AUTH-25-15 | Exception E14: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Too many authentication attempts | — |
| TS-UC-AUTH-25-16 | Exception E15: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Email or password is incorrect | — |

## UC-AUTH-26: Delete the sign-in session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-26-01 | mutation fn Sign-in session: main flow [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | the postconditions hold | — |
| TS-UC-AUTH-26-02 | Exception E1: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | ; no data changed | — |
| TS-UC-AUTH-26-03 | Exception E2: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-26-04 | Exception E3: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | CSRF protection is not configured; no data changed | — |

## UC-AUTH-24: Change account password

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-24-01 | use change password Sign-in session: main flow [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | the postconditions hold | — |
| TS-UC-AUTH-24-02 | Exception E1: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | — |
| TS-UC-AUTH-24-03 | Exception E2: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-24-04 | Exception E3: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-24-05 | Exception E4: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-24-06 | Exception E5: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | New password must differ from the current password; no data changed | — |

## UC-AUTH-21: Mark media collection item as read

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-21-01 | Mark read (Media collection): main flow [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | the postconditions hold | — |
| TS-UC-AUTH-21-02 | Exception E1: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | ; no data changed | — |
| TS-UC-AUTH-21-03 | Exception E2: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | At least one interaction state is required; no data changed | — |
| TS-UC-AUTH-21-04 | Exception E3: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-21-05 | Exception E4: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-21-06 | Exception E5: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-21-07 | Exception E6: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-21-08 | Exception E7: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Document version is stale or unavailable; no data changed | — |

## UC-AUTH-22: Bookmark a video panel item

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-22-01 | Bookmark (Video panel): main flow [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | the postconditions hold | — |
| TS-UC-AUTH-22-02 | Exception E1: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | ; no data changed | — |
| TS-UC-AUTH-22-03 | Exception E2: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | At least one interaction state is required; no data changed | — |
| TS-UC-AUTH-22-04 | Exception E3: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-22-05 | Exception E4: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-22-06 | Exception E5: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-22-07 | Exception E6: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Exact actor session must belong to the initial account set; no data changed | — |
| TS-UC-AUTH-22-08 | Exception E7: guard [knowledge/api.ts:331-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L331-L332) | Document version is stale or unavailable; no data changed | — |

## UC-AUTH-30: View/Search auth session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-30-01 | View/Search auth session: main flow [sources/api.ts:1107-1107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1107-L1107) [sources/api.ts:1012-1012](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/api.ts#L1012-L1012) | the postconditions hold | — |

## UC-AUTH-29: View/Search auth session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-29-01 | View/Search auth session: main flow [knowledge/api.ts:385-385](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L385-L385) [knowledge/api.ts:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L346-L346) | the postconditions hold | — |

## UC-AUTH-28: View/Search auth session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-28-01 | View/Search auth session: main flow [knowledge/api.ts:337-337](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L337-L337) [knowledge/api.ts:341-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L341-L341) | the postconditions hold | — |

