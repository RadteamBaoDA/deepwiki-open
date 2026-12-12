# UC-OTH-32: Maintain hourly system summary

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-32 [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
- Goal: The system creates/updates Maintenance Summary. [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
- Actors: Timer [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
- Trigger: hourly [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
- Side effects (conditional): BrowserPageEvidence, automation run [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
- Confidence: inferred [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)

## Main Flow

1. The hourly timer starts the maintenance job. [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)
2. The system validates that the revision has a value limit and is at least 1. [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354)
3. The system checks that the key is in the allowed set, that a valid workspace ID, a positive actor ID, an account ID of at least 1, and a session digest are provided, that the page number has a value limit, that raw content is at most 5242880, that max pages has a value limit, and that the tool slot has a value limit. [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
4. The system reads Account Owner. [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73)
5. The system may delete browser page evidence and automation run records. [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977)
6. The system creates or updates the Maintenance Summary. [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152)
7. The system sets the summary's next eligible time to one hour from now. [observability/maintenance.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L151-L151)

## Alternative and Exception Flows

- If the key is not in the allowed set, the system raises a key error. [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49)
- If the workspace ID is not a valid identifier, the system rejects the request with "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the actor ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the membership revision is not a positive integer, the system rejects the request with "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If only one of source identity or source generation is supplied, the system rejects the request with "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the source ID is not a valid identifier or the source generation is not a positive integer, the system rejects the request with "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- If the user ID is not a positive integer, the system rejects the request with "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the email is longer than 320 characters, does not contain exactly one @, or contains whitespace, the system rejects it with "Invalid email identifier". [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the workspace ID is invalid or any revision is not a positive integer, the system rejects the request with "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

## Postconditions

- The system may delete browser page evidence and automation run records. [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977)
- The system creates or updates the Maintenance Summary. [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152)

## Business Rules

- BR-AUT-127: Revision must be at least 1 [automations/models.py:39-39](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/models.py#L39-L39)
- BR-CONV-15: Revision must be between 1 and 9007199254740991 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-GEN-07: Account email must be a valid email address [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38)
- BR-GEN-08: Cloudflare account ID (32 hex characters) must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)
- BR-GEN-1732: Rejected with "Invalid email identifier" [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2473: Rejected when the owner is None, or the owner's account state is not active, or the owner has no password set, or the owner has no default workspace assigned [auth/public.py:74-80](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L74-L80)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3679: Page number has a value limit [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129)
- BR-GEN-3688: Raw content must be at most 5242880 [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131)
- BR-GEN-385: Browser request arguments are invalid [service/schemas.py:252-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L252-L252) [tools/browser.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/browser.py#L56-L56)
- BR-GEN-547: Revision must be between 1 and 9007199254740991 [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41)
- BR-GEN-677: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-679: Tool slot has a value limit [_public/budget.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/budget.py#L114-L114) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-903: Rejected when the account ID differs from 1 and multi-workspace mode is not enabled [auth/public.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L69-L70)
- BR-OTH-108: Rejected when the key is not among the allowed keys for the hourly schedule [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) [core/worker_cursors.py:86-87](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L86-L87)
- BR-OTH-293: For hourly items, a calculation derives the value defined for this rule. [observability/maintenance.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L151-L151)
- BR-OTH-87: Rejected when the exception status code is 401, 403, 404 or 409, with state status [news/worker.py:353-355](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/worker.py#L353-L355) [indexing/_batch.py:495-496](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/indexing/_batch.py#L495-L496)

## Test Scenarios

- [Test Scenarios: Personal knowledge and data collection platform](fn-tests--cap-d0941e68) [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27)

## Traceability

| Item | Code |
|---|---|
| S1 | — [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
| S2 | — [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41) [news/topics.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L295-L295) [agents/models.py:438-438](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L438-L438) [agents/models.py:393-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L393-L393) [goals/models.py:51-51](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L51-L51) [news/topics.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L91-L91) [tasks/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/models.py#L43-L43) |
| S3 | `read_cursor` [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) [tools/models.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L129-L129) [tools/models.py:131-131](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L131-L131) [tools/models.py:53-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L53-L53) [tools/models.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L47-L47) |
| S4 | `get_active_account` [auth/public.py:71-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L71-L73) |
| S5 | `purge_expired_browser_evidence` [tools/public.py:808-808](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/public.py#L808-L808) [automations/public.py:977-977](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L977-L977) |
| S6 | `run_retention_maintenance` [observability/maintenance.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L147-L147) [observability/maintenance.py:148-152](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L148-L152) |
| S7 | `run_retention_maintenance` [observability/maintenance.py:151-151](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L151-L151) |
| E1 | `read_cursor` [core/worker_cursors.py:48-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/worker_cursors.py#L48-L49) |
| E2 | `InternalJobScope.__post_init__` [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E6 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `normalize_account_email` [auth/public.py:29-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L29-L34) |
| E10 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E11 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) |
| E12 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) |
| E13 | `AdminWorkspaceReadContext.__post_init__` [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) |
| UC-OTH-32 | `run_retention_maintenance` [observability/maintenance.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/observability/maintenance.py#L27-L27) |
