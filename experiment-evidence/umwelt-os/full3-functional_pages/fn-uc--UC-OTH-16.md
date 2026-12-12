# UC-OTH-16: Dispatch scheduled connector collection requests

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-OTH-16 [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
- Goal: The system updates Connector Capacity Slot. [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
- Actors: Timer [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
- Trigger: every 15 s [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
- Side effects: ConnectorSchedule, connector workspace dispatch, ConnectorCollectionRequest [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
- Confidence: inferred [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

> Note: flow may be incomplete [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

## Main Flow

1. The Timer starts the connector collection job every 15 s. [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
2. The system updates the Connector Capacity Slot. [connectors/scheduler.py:1068-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1068-L1075)
3. The system checks the request against these rules: A valid workspace ID is required; A positive actor ID is required; A positive membership revision is required; A session digest is required. [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
4. The system creates or updates the connector schedule and the Connector Workspace Dispatch record. [connectors/scheduler.py:1124-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1124-L1128) [connectors/scheduler.py:1129-1142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1129-L1142)
5. The system reads the Module Lifecycle Record. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)
6. The system creates or updates the Connector Collection Request, the connector schedule, and the Connector Workspace Dispatch record. [connectors/scheduler.py:280-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L280-L280) [connectors/scheduler.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L308-L308)
7. The system publishes a collection request message to the process collection request queue. [connectors/scheduler.py:1269-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1269-L1273)
8. The system updates the Connector Collection Request. [connectors/scheduler.py:1284-1291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1284-L1291)
9. The system reads the Connector Collection Request. [connectors/scheduler.py:1331-1331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1331-L1331)

## Alternative and Exception Flows

- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- The request fails with "Source not found" when the source fence or the source record cannot be found. [connectors/scheduler.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L209-L210)
- If the condition is not met, the system shows "Enable this source from connector settings before collecting". [connectors/scheduler.py:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L211-L218)
- The collection is refused with "Connector revision changed" when the expected revision no longer matches the current desired revision. [connectors/scheduler.py:219-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L219-L220)
- If the condition is not met, the system shows "Connector collection fence is stale". [connectors/scheduler.py:221-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L221-L233)
- If the condition is not met, the system shows "Action required: {schedule.blocked_error_code}". [connectors/scheduler.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L251-L252)
- Internal checks: BR-GEN-1393, BR-GEN-1921, BR-GEN-1995, BR-GEN-2056, BR-GEN-2255, BR-GEN-2732, BR-GEN-2765, BR-GEN-2829, BR-GEN-2841, BR-GEN-2910, BR-GEN-3137, BR-GEN-747, BR-GEN-792, BR-OTH-119, BR-OTH-74 [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207) [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)

## Postconditions

- The system updates the Connector Capacity Slot. [connectors/scheduler.py:1068-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1068-L1075)
- The system creates or updates the connector schedule and the Connector Workspace Dispatch record. [connectors/scheduler.py:1124-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1124-L1128) [connectors/scheduler.py:1129-1142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1129-L1142)
- The system creates or updates the Connector Collection Request, the connector schedule, and the Connector Workspace Dispatch record. [connectors/scheduler.py:280-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L280-L280) [connectors/scheduler.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L308-L308)
- The system publishes a collection request message to the process collection request queue. [connectors/scheduler.py:1269-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1269-L1273)
- The system updates the Connector Collection Request. [connectors/scheduler.py:1284-1291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1284-L1291)

## Business Rules

- BR-GEN-1393: Rejected with "Workspace access fence changed" when an expected access fence is supplied and the current access fence differs from it [_settings/common.py:206-207](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L206-L207)
- BR-GEN-1921: Rejected with "Explicit configured multi-workspace flag is required" when the multi-workspace flag is not a boolean value [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194)
- BR-GEN-1995: Rejected when the terms acknowledgement version is missing, or the declared use is not one of the deployment uses [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59)
- BR-GEN-2056: Rejected when the provider terms eligibility check for the source does not allow it [connectors/provider_terms.py:170-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L170-L171)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" when the workspace identifier is not a UUID [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2732: Rejected when the terms review is missing, its state is not approved, it has no evidence reference, its reviewed terms version differs from the acknowledged terms version, or its allowed use is not a recognized use rank [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)
- BR-GEN-2765: Rejected when the dashboard row is missing [dashboard/_common.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L102-L103) [dashboard/_common.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L124-L125)
- BR-GEN-2829: Rejected with "Authentication required" when the scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173)
- BR-GEN-2841: Rejected with "Workspace owner required" when the workspace context's role is not owner [connectors/oauth_routes.py:242-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L242-L243) [_routes/common.py:69-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/github/_routes/common.py#L69-L70)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is supplied that is not a valid identifier, or its source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when a workspace owner user identifier is provided and is not an integer greater than zero [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the actor user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-665: A session digest is required [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29)
- BR-GEN-747: Rejected when the draft name is blank after trimming (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202)
- BR-GEN-792: Rejected when the source type is missing or is manual (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source ID and the source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-OTH-119: Rejected with "Module {descriptor.id} has missing dependencies" when any module has dependencies or optional dependencies that are missing from the registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115)
- BR-OTH-198: Rejected with "Action required: {schedule.blocked_error_code}" when the connector schedule exists and has a blocked error code [connectors/scheduler.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L251-L252)
- BR-OTH-216: Rejected with "Source not found" when the source fence is missing or the source is missing [connectors/scheduler.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L209-L210)
- BR-OTH-225: Rejected with "Enable this source from connector settings before collecting" when the source is not active, the connector row is missing or its state is not active, the row's source generation differs from the source's generation, or the row's applied revision differs from its desired revision [connectors/scheduler.py:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L211-L218)
- BR-OTH-60: Rejected with "Connector collection fence is stale" when the collection fence requirement is not satisfied for the source's generation, desired connector revision and backend revision [connectors/scheduler.py:221-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L221-L233)
- BR-OTH-74: Rejected with "Duplicate module id" when the module ID is already in the registry [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106)
- BR-OTH-80: Rejected with "Connector revision changed" when an expected revision is set and it differs from the desired revision of the row [connectors/scheduler.py:219-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L219-L220)
- BR-WOR-01: Account session ref account id must be at least 1 [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22)

## Test Scenarios

- [Test Scenarios: Personal Data Collection, Search and Chat Workspace](fn-tests--cap-d0941e68) [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

## Open Questions

- flow may be incomplete [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

## Traceability

| Item | Code |
|---|---|
| S1 | `dispatch_due_collections` [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |
| S2 | `_recover_expired_slots` [connectors/scheduler.py:1068-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1068-L1075) |
| S3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) [auth/schemas.py:24-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L24-L29) |
| S4 | `_consider_due_schedules` [connectors/scheduler.py:1124-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1124-L1128) [connectors/scheduler.py:1129-1142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1129-L1142) |
| S5 | `get_disabled_modules` [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82) |
| S6 | `_open_request` [connectors/scheduler.py:280-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L280-L280) [connectors/scheduler.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L308-L308) [connectors/scheduler.py:1202-1208](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1202-L1208) [connectors/scheduler.py:1252-1262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1252-L1262) |
| S7 | `_enqueue_queued` [connectors/scheduler.py:1269-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1269-L1273) |
| S8 | `_enqueue_queued` [connectors/scheduler.py:1284-1291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1284-L1291) |
| S9 | `_emit_metrics` [connectors/scheduler.py:1331-1331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1331-L1331) |
| E1 | `InternalJobScope.__post_init__` [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) |
| E2 | `InternalJobScope.__post_init__` [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) |
| E3 | `InternalJobScope.__post_init__` [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) |
| E4 | `InternalJobScope.__post_init__` [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) |
| E5 | `InternalJobScope.__post_init__` [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) |
| E6 | `_open_request` [connectors/scheduler.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L209-L210) |
| E7 | `_open_request` [connectors/scheduler.py:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L211-L218) |
| E8 | `_open_request` [connectors/scheduler.py:219-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L219-L220) |
| E9 | `_open_request` [connectors/scheduler.py:221-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L221-L233) |
| E10 | `_open_request` [connectors/scheduler.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L251-L252) |
| UC-OTH-16 | `dispatch_due_collections` [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |

> Coverage: the analysed code path for this use case is incomplete.
