# UC-AUTO-12: Move automation rule down

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-AUTO-12 [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Goal: The system creates Automation Rule Version. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Actors: Any authenticated user [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Trigger: Any authenticated user chooses "Move down" on Rule editor [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Side effects (conditional): replay head, ReplayRecord [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
- Confidence: inferred [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

> Note: flow may be incomplete [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

## Preconditions

- Requires account write, workspace write. [automations/routes.py:504-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L504-L504) [automations/routes.py:505-505](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L505-L505)

## Main Flow

1. The user chooses Move down in the Rule editor. [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)
2. The system checks the request against the current workspace and its rules. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
3. The system reads the automation rule. [automations/public.py:347-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L347-L347)
4. The system calculates the target estimate, the new hash, and the token budget. [automations/_topic_watch.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L112-L112) [automations/_topic_watch.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L114-L114)
5. The system creates a new Automation Rule Version. [automations/public.py:333-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L333-L333)
6. The system calculates the excess, the final sequence, and the floor. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
7. The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)
8. The system reads the automation schedule. [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267)

## Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the rule's current revision differs from the expected revision, the system rejects the move with an automation conflict. [automations/public.py:479-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L479-L482)
- If the rule's revision counter has reached its maximum, the system rejects the move because the revision counter is exhausted. [automations/public.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L483-L484)
- If the trigger and actions would form a self-triggering loop, the system rejects the rule as invalid. [automations/public.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L172-L173)
- If the condition is not met, the system shows "required modules unavailable". [automations/public.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L143-L144)
- If the request does not come from an interactive workspace session, the system rejects it with the message "Topic watch Sources are managed from an interactive workspace session". [automations/_topic_watch.py:30-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L30-L33)
- If the configured multi-workspace flag or the original access fence is missing or of the wrong type, the system rejects the request because the actual configured flag and original access fence are required. [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- If the replay draft's principal does not match the admitted principal, the system rejects the replay because the replay draft principal does not match admission. [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- If a webhook alias used by the rule is not on the allowlist, the system rejects the rule with the message "webhook alias not allowlisted". (only when `aliases`) [automations/public.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L160-L161)
- If the condition is not met, the request is rejected (validation failed error). (only when `spec.grant_consent_est_tokens is not None and allow_consent`) [automations/_topic_watch.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L75-L76)
- If the condition is not met, the system shows "pause the rule, then enable it to take over the daily brief schedule". (only when `_owns_brief_slot(head.enabled, parts[0], parts[2])`) [automations/public.py:218-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L218-L221)
- Internal checks: BR-AUTO-44, BR-AUTO-53, BR-AUTO-63, BR-AUTO-65, BR-GEN-1087, BR-GEN-1377, BR-GEN-1439, BR-GEN-1440, BR-GEN-1559, BR-GEN-1564, BR-GEN-1567, BR-GEN-1569, BR-GEN-1676, BR-GEN-1799, BR-GEN-1927, BR-GEN-2013, BR-GEN-2123, BR-GEN-2254, BR-GEN-2255, BR-GEN-2256, BR-GEN-2278, BR-GEN-2480, BR-GEN-2907, BR-GEN-2910, BR-GEN-3134, BR-GEN-3135, BR-GEN-3136, BR-GEN-3137, BR-GEN-3138, BR-GEN-3211, BR-GEN-828, BR-GEN-902, BR-GEN-921, BR-GEN-924, BR-GEN-935 [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)

## Postconditions

- The system creates a new Automation Rule Version. [automations/public.py:333-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L333-L333)
- The system may create, delete, or update the replay head and ReplayRecord. [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816)

## Business Rules

- BR-AUTO-01: Automation definition actions may contain at least 1 items [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278)
- BR-AUTO-02: Automation definition conditions must be at most MAX_CONDITIONS characters long [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277)
- BR-AUTO-04: Automation rule expected revision has a value limit [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318)
- BR-AUTO-29: Rejected with "required modules unavailable" when any required module is missing from the registry or not enabled [automations/public.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L143-L144)
- BR-AUTO-44: Rejected when no live (non-deleted) automation owned by the acting owner is found for the given id [automations/public.py:348-349](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L348-L349) [_execution/runs.py:197-198](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_execution/runs.py#L197-L198)
- BR-AUTO-46: Rejected when the automation's current revision differs from the payload's expected revision [automations/public.py:479-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L479-L482)
- BR-AUTO-47: Rejected with "Revision counter exhausted" when the automation's revision has reached or exceeded the maximum allowed revision [automations/public.py:624-625](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L624-L625) [automations/public.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L483-L484)
- BR-AUTO-48: Rejected with "Topic watch Sources are managed from an interactive workspace session" when the scope is not a workspace context [automations/_topic_watch.py:30-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L30-L33)
- BR-AUTO-53: Rejected with "cron must have five fields" when the cron expression does not have exactly five tokens [automations/scheduler.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L85-L86)
- BR-AUTO-57: Rejected with "trigger and actions form a self-triggering loop" when a self-triggering loop pair is detected between the trigger and the actions [automations/public.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L172-L173)
- BR-AUTO-63: Rejected with "invariant violated: snapshot must not be None" when the snapshot is missing [temporal/_delete.py:1292-1293](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/_delete.py#L1292-L1293) [automations/public.py:310-311](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L310-L311)
- BR-AUTO-64: Rejected when the consent estimate recorded for the grant differs from the server estimate (code consent_estimate_mismatch) (only when `spec.grant_consent_est_tokens is not None and allow_consent`) [automations/_topic_watch.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L75-L76)
- BR-AUTO-65: Rejected with "cron step must be at least 1" when the cron step value is less than 1 [automations/scheduler.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/scheduler.py#L58-L59)
- BR-AUTO-68: Rejected with "webhook alias not allowlisted" when the set of webhook aliases not on the allowlist is non-empty (only when `aliases`) [automations/public.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L160-L161)
- BR-AUTO-69: Rejected with "pause the rule, then enable it to take over the daily brief schedule" (only when `_owns_brief_slot(head.enabled, parts[0], parts[2])`) [automations/public.py:218-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L218-L221)
- BR-AUTO-74: This calculation rule applies to a set of listed operations and screens, but no rule text was supplied describing its logic. [automations/_topic_watch.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L112-L112)
- BR-AUTO-77: The condition of this rule could not be worded in business terms. [automations/_topic_watch.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L114-L114)
- BR-AUTO-80: The condition of this rule could not be worded in business terms. [automations/_topic_watch.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L123-L123)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the feature-flag check is enabled and the multi-workspace setting is not a boolean [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1377: Rejected when the excess is greater than the maximum replay batch size or the remaining count is negative [realtime/service.py:667-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L667-L668)
- BR-GEN-1439: The condition of this rule could not be worded in business terms. [realtime/service.py:661-662](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L661-L662)
- BR-GEN-1440: The condition of this rule could not be worded in business terms. [realtime/service.py:887-893](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L887-L893)
- BR-GEN-1559: Rejected with "A typed replay scope is required" when the scope is neither a workspace context nor an internal job scope [realtime/service.py:522-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L522-L523)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the scope is not one of the accepted scope classes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1567: Rejected with "Workspace owner required" when the scope is a workspace context whose role is not owner and member access is not allowed [realtime/service.py:524-525](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L524-L525)
- BR-GEN-1569: Rejected with "Private replay requires a typed owner scope" (condition: isinstance(scope, workspace context) and scope.role == "owner") [realtime/service.py:338-341](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L338-L341)
- BR-GEN-1676: Rejected with "Replay batch exceeds its event limit" when the number of replay drafts is greater than the replay batch limit [realtime/service.py:931-932](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L931-L932)
- BR-GEN-1799: Rejected with "Replay event exceeds its byte limit" when the serialized replay event exceeds its byte limit [realtime/service.py:947-948](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L947-L948)
- BR-GEN-1927: Rejected with "Webhook CIDRs must be bounded private or loopback networks" when a webhook CIDR has a zero-length prefix, is an IPv6 network mapped to IPv4, or is not contained in any allowed private or loopback network [tools/webhook.py:77-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L77-L86)
- BR-GEN-20: Call webhook action alias must match the required format [automations/schemas.py:217-217](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L217-L217) [automations/routes.py:367-367](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/routes.py#L367-L367)
- BR-GEN-2013: Rejected when no eligible key remains available to take an excess allocation [realtime/service.py:729-730](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L729-L730)
- BR-GEN-2123: Rejected with "A typed replay draft is required" when a replay draft is not a typed source, ingestion, knowledge or dashboard change [realtime/service.py:936-939](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L936-L939)
- BR-GEN-214: Generation must be at least 1 [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a UUID, or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2278: Rejected with "WEBHOOK_PROFILES must contain at most 32 aliases" when the value is not a dictionary, or it holds more than 32 entries [tools/webhook.py:44-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L44-L45)
- BR-GEN-2480: Rejected with "Workspace owner required" when owner-only access is required and the scope is a workspace context whose role is not "owner" [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3118: Rejected with "Actual configured flag and original access fence are required" when the multi-workspace enabled setting is not a boolean or the access fence is not an access fence object [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the actor user identifier is not an integer or is not 1, for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3211: The condition of this rule could not be worded in business terms. [realtime/service.py:785-786](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L785-L786)
- BR-GEN-3237: Rejected with "Replay draft principal does not match admission" when any draft field value differs from the matching value in the principal [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941)
- BR-GEN-3521: This calculation rule applies to a large set of listed operations and screens, but no rule text was supplied describing its logic. [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666)
- BR-GEN-3525: This calculation rule applies to a long list of memory, connector, approval, automation, brief, goal, task, agent and MCP operations. [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659)
- BR-GEN-3527: The condition of this rule could not be worded in business terms. [github/sync.py:101-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/sync.py#L101-L101) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663)
- BR-GEN-3672: Floor sequence must be at least 1 [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228)
- BR-GEN-558: Sequence must be between 0 and MAX_REPLAY_SEQUENCE [realtime/service.py:306-306](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L306-L306) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-84: Connector state must be at most 48 characters long [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75)
- BR-GEN-902: Rejected with "Workspace access fence changed" when the access fence's workspace differs from the scope's workspace, or the access fence's user differs from the actor, or the access fence's membership revision differs from the scope's membership revision [realtime/service.py:529-534](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L529-L534)
- BR-GEN-921: Rejected with "Workspace access fence changed" when the current workspace access fence differs from the fence recorded at admission [realtime/service.py:540-541](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L540-L541)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when the admin read-only lock policy applies, the lock is taken, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GEN-935: Rejected with "WEBHOOK_PROFILES contains an invalid alias" [tools/webhook.py:59-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/webhook.py#L59-L70)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

## Screens

- Rule editor [automations/rule-editor.tsx:138-191](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/rule-editor.tsx#L138-L191)

## Test Scenarios

- [Test Scenarios: Scheduled automations and daily briefs](fn-tests--cap-10e20e47) [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

## Open Questions

- flow may be incomplete [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178)

## Traceability

| Item | Code |
|---|---|
| S1 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |
| S2 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [automations/schemas.py:318-318](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L318-L318) [automations/schemas.py:278-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L278-L278) [automations/schemas.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/schemas.py#L277-L277) [realtime/service.py:75-75](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L75-L75) [realtime/service.py:73-73](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L73-L73) [realtime/service.py:228-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L228-L228) [realtime/service.py:227-227](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L227-L227) |
| S3 | `_owned_head` [automations/public.py:347-347](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L347-L347) |
| S4 | `prepare_topic_watch` [automations/_topic_watch.py:112-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L112-L112) [automations/_topic_watch.py:114-114](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L114-L114) [automations/_topic_watch.py:123-123](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L123-L123) |
| S5 | `_append_revision` [automations/public.py:333-333](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L333-L333) |
| S6 | `_plan_retention` [realtime/service.py:659-659](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L659-L659) [realtime/service.py:663-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L663-L663) [realtime/service.py:666-666](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L666-L666) |
| S7 | `_lock_retention_heads` [realtime/service.py:772-772](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L772-L772) [realtime/service.py:816-816](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L816-L816) [realtime/service.py:873-882](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L873-L882) [realtime/service.py:883-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L883-L883) |
| S8 | `_next_run_at` [automations/public.py:262-267](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L262-L267) |
| E1 | `apiRequest` [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244) |
| E2 | `update_automation` [automations/public.py:479-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L479-L482) |
| E3 | `update_automation` [automations/public.py:483-484](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L483-L484) |
| E4 | `validate_definition` [automations/public.py:172-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L172-L173) |
| E5 | `validate_dependencies` [automations/public.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L143-L144) |
| E6 | `_writer` [automations/_topic_watch.py:30-33](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L30-L33) |
| E7 | `_validate_replay_fence` [realtime/service.py:526-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L526-L527) |
| E8 | `commit_with_replay` [realtime/service.py:940-941](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/realtime/service.py#L940-L941) |
| E9 | `validate_webhook_targets` [automations/public.py:160-161](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L160-L161) |
| E10 | `_consent` [automations/_topic_watch.py:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/_topic_watch.py#L75-L76) |
| E11 | `_sync_brief_slot` [automations/public.py:218-221](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/automations/public.py#L218-L221) |
| UC-AUTO-12 | `patchAutomation` [automations/api.ts:178-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/automations/api.ts#L178-L178) |

> Coverage: the analysed code path for this use case is incomplete.
