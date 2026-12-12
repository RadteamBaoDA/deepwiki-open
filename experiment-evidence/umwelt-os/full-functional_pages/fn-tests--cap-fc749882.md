# Test Scenarios: Owner authentication and session management

> Coverage is estimated from test names.

## UC-AUTH-08: Revoke another login session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-08-01 | DELETE /api/v1/auth/sessions/{session id}: main flow [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | the postconditions hold | — |
| TS-UC-AUTH-08-02 | Exception E1: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found; no data changed | — |
| TS-UC-AUTH-08-03 | Exception E2: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Use logout to end the current session; no data changed | — |
| TS-UC-AUTH-08-04 | Exception E3: guard [auth/routes.py:1256-1257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1256-L1257) | Session not found | — |

## UC-AUTH-05: GET /api/v1/agent-browser-jobs/{job_id} Login Session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-05-01 | GET /api/v1/agent-browser-jobs/{job_id}: main flow [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | the postconditions hold | — |
| TS-UC-AUTH-05-02 | Exception E1: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-05-03 | Exception E2: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-05-04 | Exception E3: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-05-05 | Exception E4: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-05-06 | Exception E5: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUTH-05-07 | Exception E6: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUTH-05-08 | Exception E7: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-05-09 | Exception E8: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-05-10 | Exception E9: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Instance operator identity is required; no data changed | — |
| TS-UC-AUTH-05-11 | Exception E10: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-05-12 | Exception E11: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | A valid workspace and positive revisions are required; no data changed | — |
| TS-UC-AUTH-05-13 | Exception E12: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | An explicit &lt;label&gt; scope is required; no data changed | — |
| TS-UC-AUTH-05-14 | Exception E13: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-05-15 | Exception E14: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | Admin workspace access is read-only; no data changed | likely covered by test_owner_read_and_lock_paths [core/test_workspace_admission.py:44-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L44-L62); likely covered by test_admin_view_is_read_only_when_requested [core/test_workspace_admission.py:81-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L81-L97) |
| TS-UC-AUTH-05-16 | Exception E15: guard [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | The configured multi-workspace feature flag must be a boolean; no data changed | likely covered by test_scope_type_and_flag_type_errors [core/test_workspace_admission.py:98-119](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_workspace_admission.py#L98-L119) |
| TS-UC-AUTH-05-17 | Boundary values of citations [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) |
| 41 | rejected [tools/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L191-L192) |

## UC-AUTH-01: Authenticate external client session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-01-01 | GET /api/v1/auth/session: main flow [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | the postconditions hold | — |
| TS-UC-AUTH-01-02 | Exception E1: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-03 | Exception E2: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-04 | Exception E3: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-05 | Exception E4: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-01-06 | Exception E5: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-01-07 | Exception E6: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-01-08 | Exception E7: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-01-09 | Exception E8: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-10 | Exception E9: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-01-11 | Exception E10: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | invariant violated: existing_token must not be None; no data changed | — |
| TS-UC-AUTH-01-12 | Exception E11: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | Authentication required; no data changed | — |
| TS-UC-AUTH-01-13 | Exception E12: guard [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-01-14 | Boundary values of citations [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of citations

| Value | Result |
|---|---|
| 40 | accepted [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |
| 41 | rejected [auth/routes.py:1153-1154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1153-L1154) |

## UC-AUTH-02: Invoke an agent browser job for an external client

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-02-01 | POST /api/v1/agent-browser-jobs/invoke: main flow [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | the postconditions hold | — |
| TS-UC-AUTH-02-02 | Exception E1: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool invocation exceeds the request size limit; no data changed | likely covered by test_size_limits_for_instance_and_schema [core/test_tool_validator_bounds.py:57-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_tool_validator_bounds.py#L57-L65) |
| TS-UC-AUTH-02-03 | Exception E2: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Tool invocation exceeds the request size limit; no data changed | — |
| TS-UC-AUTH-02-04 | Exception E3: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Invalid tool invocation; no data changed | — |
| TS-UC-AUTH-02-05 | Exception E4: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-02-06 | Exception E5: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-02-07 | Exception E6: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-02-08 | Exception E7: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Duplicate module id; no data changed | — |
| TS-UC-AUTH-02-09 | Exception E8: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Module {descriptor.id} has missing dependencies; no data changed | — |
| TS-UC-AUTH-02-10 | Exception E9: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A valid workspace ID is required; no data changed | — |
| TS-UC-AUTH-02-11 | Exception E10: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A valid workspace owner is required; no data changed | — |
| TS-UC-AUTH-02-12 | Exception E11: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-02-13 | Exception E12: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Source identity and generation must be supplied together; no data changed | — |
| TS-UC-AUTH-02-14 | Exception E13: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | A valid source ID and positive generation are required; no data changed | — |
| TS-UC-AUTH-02-15 | Exception E14: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Authentication required; no data changed | — |
| TS-UC-AUTH-02-16 | Exception E15: guard [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | Workspace owner required; no data changed | — |
| TS-UC-AUTH-02-17 | Boundary values of items [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUTH-02-18 | Boundary values of Rule name [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |
| TS-UC-AUTH-02-19 | Boundary values of version [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of items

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

### Boundary values of version

| Value | Result |
|---|---|
| 40 | accepted [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |
| 41 | rejected [tools/routes.py:93-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L94) [tools/routes.py:93-188](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/routes.py#L93-L188) |

## UC-AUTH-06: POST /api/v1/auth/reauthenticate Login Session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-06-01 | POST /api/v1/auth/reauthenticate: main flow [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | the postconditions hold | — |
| TS-UC-AUTH-06-02 | Exception E1: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-06-03 | Exception E2: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Authentication required; no data changed | — |
| TS-UC-AUTH-06-04 | Exception E3: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-06-05 | Exception E4: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-06-06 | Exception E5: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-06-07 | Exception E6: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-06-08 | Exception E7: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-06-09 | Exception E8: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-06-10 | Exception E9: guard [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | _PASSWORD_INCORRECT; no data changed | — |
| TS-UC-AUTH-06-11 | Exception E10: validation [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | chat SQL reader password must be printable ASCII without spaces; Password must contain 12 to 128 characters; no data changed | — |
| TS-UC-AUTH-06-12 | Boundary values of Choose a password [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) | values inside the bounds are accepted, values outside are rejected | — |

### Boundary values of Choose a password

| Value | Result |
|---|---|
| 0 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 1 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 128 | accepted [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |
| 129 | rejected [auth/routes.py:630-631](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L630-L631) |

## UC-AUTH-07: Revoke other login sessions

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-07-01 | POST /api/v1/auth/sessions/revoke-others: main flow [auth/routes.py:1237-1238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/routes.py#L1237-L1238) | the postconditions hold | — |

## UC-AUTH-04: HOUR Login Session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-04-01 | HOUR: main flow [worker/main.py:528-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/worker/main.py#L528-L528) | the postconditions hold | — |

## UC-AUTH-03: Open a login session for an authenticated user

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-03-01 | mutation fn Login Session: main flow [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | the postconditions hold | — |
| TS-UC-AUTH-03-02 | Exception E1: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | ; no data changed | — |
| TS-UC-AUTH-03-03 | Exception E2: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Google sign-in is not configured; no data changed | — |
| TS-UC-AUTH-03-04 | Exception E3: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-03-05 | Exception E4: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-03-06 | Exception E5: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-03-07 | Exception E6: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation acceptance is not enabled; no data changed | — |
| TS-UC-AUTH-03-08 | Exception E7: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation enrollment requires anonymous bearer proof; no data changed | — |
| TS-UC-AUTH-03-09 | Exception E8: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invitation is no longer available; no data changed | — |
| TS-UC-AUTH-03-10 | Exception E9: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | invariant violated: row must not be None; no data changed | — |
| TS-UC-AUTH-03-11 | Exception E10: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Origin is not allowed; no data changed | — |
| TS-UC-AUTH-03-12 | Exception E11: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Authentication required; no data changed | — |
| TS-UC-AUTH-03-13 | Exception E12: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Authentication required; no data changed | — |
| TS-UC-AUTH-03-14 | Exception E13: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Authentication required; no data changed | — |
| TS-UC-AUTH-03-15 | Exception E14: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-03-16 | Exception E15: guard [invite/invite-accept.tsx:242-246](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/invite/invite-accept.tsx#L242-L246) | A positive actor ID is required; no data changed | — |

## UC-AUTH-10: Sign in as the owner account Login Session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-10-01 | use login requests Login Session: main flow [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | the postconditions hold | likely covered by test_auth_hashing_runs_off_loop [core/test_event_loop_offload.py:169-225](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_event_loop_offload.py#L169-L225) |
| TS-UC-AUTH-10-02 | Exception E1: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | ; no data changed | — |
| TS-UC-AUTH-10-03 | Exception E2: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Google sign-in is not configured; no data changed | — |
| TS-UC-AUTH-10-04 | Exception E3: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-10-05 | Exception E4: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-10-06 | Exception E5: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-10-07 | Exception E6: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Invitation acceptance is not enabled; no data changed | — |
| TS-UC-AUTH-10-08 | Exception E7: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Invitation enrollment requires anonymous bearer proof; no data changed | — |
| TS-UC-AUTH-10-09 | Exception E8: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Invitation is no longer available; no data changed | — |
| TS-UC-AUTH-10-10 | Exception E9: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | invariant violated: row must not be None; no data changed | — |
| TS-UC-AUTH-10-11 | Exception E10: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Origin is not allowed; no data changed | — |
| TS-UC-AUTH-10-12 | Exception E11: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Authentication required; no data changed | — |
| TS-UC-AUTH-10-13 | Exception E12: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Authentication required; no data changed | — |
| TS-UC-AUTH-10-14 | Exception E13: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Authentication required; no data changed | — |
| TS-UC-AUTH-10-15 | Exception E14: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-10-16 | Exception E15: guard [login/page.tsx:311-319](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/app/%28public%29/login/page.tsx#L311-L319) | A positive actor ID is required; no data changed | — |

## UC-AUTH-11: Delete a login session

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-11-01 | mutation fn Login Session: main flow [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | the postconditions hold | — |
| TS-UC-AUTH-11-02 | Exception E1: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | ; no data changed | — |
| TS-UC-AUTH-11-03 | Exception E2: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | Authentication required; no data changed | — |
| TS-UC-AUTH-11-04 | Exception E3: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-11-05 | Exception E4: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-11-06 | Exception E5: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-11-07 | Exception E6: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-11-08 | Exception E7: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-11-09 | Exception E8: guard [app-shell/use-shell-session.ts:117-118](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/app-shell/use-shell-session.ts#L117-L118) | CSRF protection is not configured; no data changed | — |

## UC-AUTH-09: Change account password

| Id | Scenario | Expected | Coverage |
|---|---|---|---|
| TS-UC-AUTH-09-01 | use change password Login Session: main flow [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | the postconditions hold | — |
| TS-UC-AUTH-09-02 | Exception E1: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | ; no data changed | — |
| TS-UC-AUTH-09-03 | Exception E2: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Too many authentication attempts; no data changed | likely covered by test_login_global_cap_removed [core/test_auth_hardening.py:105-113](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/core/test_auth_hardening.py#L105-L113) |
| TS-UC-AUTH-09-04 | Exception E3: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Authentication required; no data changed | — |
| TS-UC-AUTH-09-05 | Exception E4: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | Invalid email identifier; no data changed | — |
| TS-UC-AUTH-09-06 | Exception E5: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | A positive actor ID is required; no data changed | — |
| TS-UC-AUTH-09-07 | Exception E6: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | A valid workspace and membership role are required; no data changed | — |
| TS-UC-AUTH-09-08 | Exception E7: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | A positive membership revision is required; no data changed | — |
| TS-UC-AUTH-09-09 | Exception E8: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF token is invalid; no data changed | — |
| TS-UC-AUTH-09-10 | Exception E9: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | CSRF protection is not configured; no data changed | — |
| TS-UC-AUTH-09-11 | Exception E10: guard [account/change-password-dialog.tsx:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/account/change-password-dialog.tsx#L39-L39) | New password must differ from the current password; no data changed | — |

