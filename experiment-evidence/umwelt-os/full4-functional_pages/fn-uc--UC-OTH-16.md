# UC-OTH-16: every 15 s Connector Admission Slot

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-OTH-16 | The system updates Connector Admission Slot. | Timer | every 15 s | inferred [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |

- Side effects: ConnectorSchedule, connector workspace dispatch, ConnectorCollectionRequest [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

> Note: flow may be incomplete [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

```mermaid
sequenceDiagram
  participant a1 as Timer
  participant s1 as System
  participant d1 as Data ConnectorAdmissionSlot
  participant d2 as Data ConnectorSchedule , ConnectorWorks…
  participant d3 as Data ModuleLifecycleRecord
  participant d4 as Data
  participant x1 as process_collection_request
  a1->>s1: every 15 s Connector Admission Slot
  s1->>d1: updates
  s1->>s1: checks
  s1->>d2: writes
  s1->>d3: reads
  s1->>d4: writes
  s1->>x1: process_collection_request
  s1->>d4: updates
  s1->>d4: reads
  s1-->>a1: result
  break rejected
  s1-->>a1: A valid workspace ID is required
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A positive membership revision is requi…
  end
  break rejected
  s1-->>a1: Source identity and generation must be…
  end
  Note over s1: 19 more exceptions: see table
```

[connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

## Main Flow

1. The system runs the scheduled job (every 15 s). [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)
2. The system updates Connector Admission Slot. [connectors/scheduler.py:1068-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1068-L1075)
3. The system checks that the request does not break this rule: A valid workspace ID is required; A positive actor ID is required; A positive membership revision is required; A session digest is required. [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
4. The system creates/updates ConnectorSchedule, connector workspace dispatch. [connectors/scheduler.py:1124-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1124-L1128) [connectors/scheduler.py:1129-1142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1129-L1142)
5. The system reads ModuleLifecycleRecord. [settings/lifecycle.py:75-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/lifecycle.py#L75-L82)
6. The system creates/updates ConnectorCollectionRequest, ConnectorSchedule, connector workspace dispatch. [connectors/scheduler.py:280-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L280-L280) [connectors/scheduler.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L308-L308)
7. The system publishes a message to test process collection request checks connectors module. [connectors/scheduler.py:1269-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1269-L1273)
8. The system updates ConnectorCollectionRequest. [connectors/scheduler.py:1284-1291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1284-L1291)
9. The system reads ConnectorCollectionRequest. [connectors/scheduler.py:1331-1331](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1331-L1331)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "A valid workspace ID is required" when the workspace identifier is malformed [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E2 | Rejected with "A positive actor ID is required" when the actor ID is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86) | A positive actor ID is required |  | [BR-GEN-3823](fn-rules--cap-gen) |
| E3 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E4 | Rejected with "Source identity and generation must be supplied together" when exactly one of the source identity and source generation is supplied [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90) | Source identity and generation must be supplied together |  | [BR-GEN-855](fn-rules--cap-gen) |
| E5 | Rejected with "A valid source ID and positive generation are required" when a source identity is supplied that is not a valid identifier, or the source generation is not a positive whole number [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96) | A valid source ID and positive generation are required |  | [BR-GEN-3548](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace owner is required" when the workspace owner user ID is not None and its type is not int or its value is less than or equal to 0 [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E8 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E9 | Rejected with "Authentication required" when the caller's scope is an internal job scope [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) | Authentication required |  | [BR-GEN-3444](fn-rules--cap-gen) |
| E10 | Rejected with "Workspace owner required" when the access scope is a workspace context and the caller's role is not owner [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) | Workspace owner required |  | [BR-GEN-3457](fn-rules--cap-gen) |
| E11 | Rejected with "Explicit configured multi-workspace flag is required" when the type of the multi-workspace enabled setting is not bool [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) | Explicit configured multi-workspace flag is required |  | [BR-GEN-2217](fn-rules--cap-gen) |
| E12 | Rejected with "Duplicate module id" when a duplicate module id is already registered [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) | Duplicate module id |  | [BR-OTH-81](fn-rules--cap-d0941e68) |
| E13 | Rejected with "Module {descriptor.id} has missing dependencies" when a module descriptor has missing dependencies, meaning a name in its dependencies or optional_dependencies is not a key in the module registry [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) | Module {descriptor.id} has missing dependencies |  | [BR-OTH-139](fn-rules--cap-d0941e68) |
| E14 | Rejected with "Source not found" when the source fence or the source is missing [connectors/scheduler.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L209-L210) | Source not found |  | [BR-OTH-294](fn-rules--cap-d0941e68) |
| E15 | Rejected with "Enable this source from connector settings before collecting" when the source is not active, its row is missing, its row state is not active, the row source generation differs from the source generation, or the row applied revision differs from its desired revision [connectors/scheduler.py:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L211-L218) | Enable this source from connector settings before collecting |  | [BR-OTH-306](fn-rules--cap-d0941e68) |
| E16 | Rejected with "Connector collection fence is stale" when the connector collection fence is not confirmed [connectors/scheduler.py:221-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L221-L233) | Connector collection fence is stale |  | [BR-OTH-62](fn-rules--cap-d0941e68) |
| E17 | Rejected with "Action required: {schedule.blocked_error_code}" when the connector schedule exists and has a recorded blocking error code [connectors/scheduler.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L251-L252) | Action required: {schedule.blocked_error_code} |  | [BR-OTH-271](fn-rules--cap-d0941e68) |
| E18 | Rejected when the provider terms eligibility check does not allow the source [connectors/provider_terms.py:170-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L170-L171) | conflict error |  | [BR-GEN-2408](fn-rules--cap-gen) |
| E19 | Rejected with "Provider asked to retry later" when the schedule's next eligible time is later than the current time [connectors/scheduler.py:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L284-L289) | Provider asked to retry later |  | [BR-OTH-272](fn-rules--cap-d0941e68) |
| E20 | Rejected when the draft source name is blank (code source_name_required) [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202) | error | Enter a source name.  [en-us/sources.json:1016-1016](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1016-L1016) | [BR-GEN-749](fn-rules--cap-gen) |
| E21 | Rejected when the source type is missing or set to 'manual' (code provider_source_type_unavailable) [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204) | error |  | [BR-GEN-797](fn-rules--cap-gen) |
| E22 | Rejected when the request token is no longer the current one (code editor_closed) [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) | dom exception | Source created. Configuration can be saved and enabled separately. [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) [en-us/sources.json:1013-1013](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/locales/en-us/sources.json#L1013-L1013) | [BR-GEN-744](fn-rules--cap-gen) |
| E23 | Rejected with "Collection is not due" when the schedule is None, the schedule is not enabled, schedule.next_due_at is later than now, or schedule.next_eligible_at is not None and is later than now (only when `trigger == "scheduled"`) [connectors/scheduler.py:273-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L273-L279) | Collection is not due |  | [BR-OTH-270](fn-rules--cap-d0941e68) |

- Internal checks: BR-GEN-3366 [dashboard/_common.py:102-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L102-L103) [dashboard/_common.py:124-125](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/_common.py#L124-L125)

## Postconditions

- The system updates Connector Admission Slot. [connectors/scheduler.py:1068-1075](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1068-L1075)
- The system creates/updates ConnectorSchedule, connector workspace dispatch. [connectors/scheduler.py:1124-1128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1124-L1128) [connectors/scheduler.py:1129-1142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1129-L1142)
- The system creates/updates ConnectorCollectionRequest, ConnectorSchedule, connector workspace dispatch. [connectors/scheduler.py:280-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L280-L280) [connectors/scheduler.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L308-L308)
- The system publishes a message to test process collection request checks connectors module. [connectors/scheduler.py:1269-1273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1269-L1273)
- The system updates ConnectorCollectionRequest. [connectors/scheduler.py:1284-1291](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1284-L1291)

## Business Rules

[BR-GEN-2217](fn-rules--cap-gen), [BR-GEN-2317](fn-rules--cap-gen), [BR-GEN-2408](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3330](fn-rules--cap-gen), [BR-GEN-3366](fn-rules--cap-gen), [BR-GEN-3444](fn-rules--cap-gen), [BR-GEN-3457](fn-rules--cap-gen), [BR-GEN-3548](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3823](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-665](fn-rules--cap-gen), [BR-GEN-744](fn-rules--cap-gen), [BR-GEN-749](fn-rules--cap-gen), [BR-GEN-797](fn-rules--cap-gen), [BR-GEN-855](fn-rules--cap-gen), [BR-OTH-139](fn-rules--cap-d0941e68), [BR-OTH-270](fn-rules--cap-d0941e68), [BR-OTH-271](fn-rules--cap-d0941e68), [BR-OTH-272](fn-rules--cap-d0941e68), [BR-OTH-294](fn-rules--cap-d0941e68), [BR-OTH-306](fn-rules--cap-d0941e68), [BR-OTH-62](fn-rules--cap-d0941e68), [BR-OTH-81](fn-rules--cap-d0941e68), [BR-WOR-01](fn-rules--cap-eeecd959) [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59)

## Test Scenarios

- [Test Scenarios: Personal Knowledge and Data Collection](fn-tests--cap-d0941e68) [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301)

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
| E6 | `AccessFence.__post_init__` [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) |
| E7 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) |
| E8 | `WorkspaceContext.__post_init__` [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) |
| E9 | `scope_actor` [_settings/common.py:169-173](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L169-L173) |
| E10 | `require_settings_scope` [_settings/common.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L191-L192) |
| E11 | `require_settings_scope` [_settings/common.py:193-194](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/settings/_settings/common.py#L193-L194) |
| E12 | `register_modules` [core/modules.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L105-L106) |
| E13 | `register_modules` [core/modules.py:112-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/modules.py#L112-L115) |
| E14 | `_open_request` [connectors/scheduler.py:209-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L209-L210) |
| E15 | `_open_request` [connectors/scheduler.py:211-218](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L211-L218) |
| E16 | `_open_request` [connectors/scheduler.py:221-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L221-L233) |
| E17 | `_open_request` [connectors/scheduler.py:251-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L251-L252) |
| E18 | `require_terms_eligible` [connectors/provider_terms.py:170-171](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L170-L171) |
| E19 | `_open_request` [connectors/scheduler.py:284-289](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L284-L289) |
| E20 | `ensureSource` [sources/connector-persistence.ts:202-202](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L202-L202) |
| E21 | `ensureSource` [sources/connector-persistence.ts:204-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L204-L204) |
| E22 | `ensureSource` [sources/connector-persistence.ts:213-213](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/sources/connector-persistence.ts#L213-L213) |
| E23 | `_open_request` [connectors/scheduler.py:273-279](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L273-L279) |
| UC-OTH-16 | `dispatch_due_collections` [connectors/scheduler.py:1301-1301](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L1301-L1301) |

> Coverage: the analysed code path for this use case is incomplete.
