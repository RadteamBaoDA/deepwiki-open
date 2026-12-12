# Dashboard and gadget management

## What It Is For

It also supports highlight rules, daily briefs that run on schedules, and reads for the live map. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) - An external client can list dashboards after the request is checked for validity. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) - An external client can retrieve the details of a dashboard it requests. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) - An external client can retrieve the groups belonging to a dashboard. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) - An external client can change the details of an existing group on a dashboard. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) - An external client can remove a group from a dashboard. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) - An external client can obtain the details of a gadget definition it identifies. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) - Highlight rules must contain at least one rule. [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) - Highlight reasons are limited to 1,000 characters. [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) - Matched keywords for a highlight are limited to 16 items. [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) - Gadget scope can include at most 100 source item identifiers. [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) - Lists of items are limited to 100 entries. [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) - A day-based setting has a value limit. [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) - Preview requests above the per-minute limit are rejected with a "Too many previews" message. [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DASH-08 | Remove a dashboard group | command | External client [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) |
| UC-DASH-11 | List dashboards for an external client | command | External client [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) |
| UC-DASH-09 | Retrieve a dashboard | command | External client [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |
| UC-DASH-12 | Retrieve dashboard groups | command | External client [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |
| UC-DASH-10 | Retrieve a gadget definition | command | External client [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) |
| UC-DASH-15 | Update a dashboard group | command | External client [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) |
| UC-DASH-05 | Delete dashboard | command | Any authenticated user [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) |
| UC-DASH-07 | Delete gadget instance | command | Any authenticated user [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) |
| UC-DASH-06 | Delete gadget definition | command | Any authenticated user [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) |
| UC-DASH-17 | Rename dashboard | command | Any authenticated user [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) |
| UC-DASH-14 | Update a dashboard gadget instance | command | Any authenticated user [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) |
| UC-DASH-13 | Change dashboard gadget template | command | Any authenticated user [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) |
| UC-DASH-01 | Create dashboard | command | Any authenticated user [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) |
| UC-DASH-02 | Create dashboard group | command | Any authenticated user [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) |
| UC-DASH-04 | Create gadget instance | command | Any authenticated user [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) |
| UC-DASH-03 | Create gadget definition | command | Any authenticated user [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) |
| UC-DASH-16 | Preview highlight rules | command | Any authenticated user [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) |
| UC-DASH-18 | Replace dashboard layout | command | Any authenticated user [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) |
| UC-DASH-19 | list gadget definitions | query | Any authenticated user [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) |
| UC-DASH-21 | evaluate gadget highlights | query | Any authenticated user [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) |
| UC-DASH-20 | get gadget definition usage | query | Any authenticated user [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) |

### UC-DASH-08: Remove a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-08 [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Goal: Let an external client remove a group from a dashboard. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Actors: External client [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Trigger: DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id} [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Confidence: inferred [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L277-L277)

#### Main Flow

1. The external client sends a request to remove a group from a dashboard. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-11: List dashboards for an external client

#### Summary

- Id: UC-DASH-11 [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Goal: Give an external client a list of dashboards after checking that the request is valid. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Actors: External client [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Trigger: GET /api/v1/dashboards [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Confidence: confirmed [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L107-L107)

#### Main Flow

1. The external client requests the list of dashboards. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
2. The system checks that the supplied identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)



### UC-DASH-09: Retrieve a dashboard

#### Summary

- Id: UC-DASH-09 [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Goal: Give an external client the details of the dashboard it requests. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Actors: External client [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Trigger: GET /api/v1/dashboards/{dashboard_id} [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Confidence: confirmed [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L140-L140)

#### Main Flow

1. The external client requests the details of a dashboard by its dashboard identifier. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
2. The system validates the request input, so the Revision has a value limit and must be at least 1. [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354)
3. The system checks whether the requested dashboard result exists. [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)

#### Alternative and Exception Flows

- The system reports "Dashboard not found" when no dashboard matches the requested identifier. [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)

#### Business Rules

- BR-DASH-10: Rejected with "Dashboard not found" when the dashboard lookup returns no result [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)
- BR-GEN-537: Dashboard revision has a value limit [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)



### UC-DASH-12: Retrieve dashboard groups

#### Summary

- Id: UC-DASH-12 [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Goal: Let an external client retrieve the groups belonging to a dashboard. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Actors: External client [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Trigger: GET /api/v1/dashboards/{dashboard_id}/groups [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Confidence: confirmed [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L205-L205)

#### Main Flow

1. The external client requests the groups of a dashboard by its dashboard identifier. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
2. The system checks that the dashboard identifier matches the required format, that the revision stays within its value limit, and that the revision is at least 1. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41)
3. The system checks whether the requested dashboard exists. [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)

#### Alternative and Exception Flows

- If no dashboard matches the request, the system rejects it with the message "Dashboard not found". [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)

#### Business Rules

- BR-DASH-12: Rejected with "Dashboard not found" when the dashboard is not found [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-537: Dashboard revision has a value limit [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41)
- BR-MCP-08: Revision must be at least 1 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)



### UC-DASH-10: Retrieve a gadget definition

#### Summary

- Id: UC-DASH-10 [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Goal: An external client obtains the details of a dashboard gadget definition it identifies. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Actors: External client [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Trigger: GET /api/v1/gadget-definitions/{definition_id} [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Confidence: confirmed [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L507-L507)

#### Main Flow

1. An external client requests a dashboard gadget definition by its identifier. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
2. The system checks that the identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether a gadget definition exists for the requested identifier. [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Alternative and Exception Flows

- The system returns a not-found response with the message "Definition not found" when no gadget definition matches the identifier. [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Business Rules

- BR-AUTH-07: Definition max result bytes has a value limit [tools/registry.py:314-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L314-L314)
- BR-DASH-11: Rejected with "Definition not found" when the gadget definition lookup returns no result [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: User account account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: User account email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: User account id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)



### UC-DASH-15: Update a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-15 [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Goal: Let an external client change the details of an existing group on a dashboard. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Actors: External client [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Trigger: PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id} [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Confidence: inferred [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L253-L253)

#### Main Flow

1. The external client submits a request to change an existing group on a dashboard. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-05: Delete dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-05 [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Goal: Let any authenticated user remove a dashboard from the dashboard create dialog. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Actors: Any authenticated user [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Trigger: Any authenticated user chooses "Delete" on Dashboard create dialog [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Confidence: inferred [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L185-L185)

#### Main Flow

1. Any authenticated user chooses Delete in the Dashboard create dialog to delete a dashboard. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
2. The system checks whether the workspace is still the current one before it reads the server's reply. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the workspace is still current after the reply body has been read. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the server's response and either accepts it or reports the failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)



### UC-DASH-07: Delete gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-07 [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Goal: An authenticated user removes a dashboard gadget instance and receives a clear outcome for the deletion. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Actors: Any authenticated user [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Trigger: Any authenticated user starts "Delete gadget instance" on the screen [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Confidence: inferred [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L350-L350)

#### Main Flow

1. Any authenticated user starts deleting a gadget instance. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the reply reports success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-GEN-178: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-179: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)



### UC-DASH-06: Delete gadget definition

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-06 [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
- Goal: Allow any authenticated user to delete a gadget definition from the add gadget flow. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
- Actors: Any authenticated user [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
- Trigger: Any authenticated user starts "Delete gadget definition" on Use add gadget flow add definition [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
- Confidence: inferred [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:576-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L576-L576)

#### Main Flow

1. Any authenticated user starts deleting a gadget definition from the add gadget flow. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use add gadget flow add definition [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)



### UC-DASH-17: Rename dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-17 [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Goal: Allow an authenticated user to rename a dashboard from the dashboard create dialog. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Actors: Any authenticated user [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Trigger: Any authenticated user chooses "Save" on Dashboard create dialog [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Confidence: inferred [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L163-L163)

#### Main Flow

1. Any authenticated user chooses Save in the dashboard create dialog to rename the dashboard. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server response indicates success before it returns the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)



### UC-DASH-14: Update a dashboard gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-14 [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Goal: Let an authenticated user change the settings of a dashboard gadget instance and receive the outcome of that change. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Actors: Any authenticated user [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Trigger: Any authenticated user starts "Update a dashboard gadget instance" on Gadget settings dialog [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Confidence: inferred [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L326-L326)

#### Main Flow

1. The authenticated user starts the update of a gadget instance from the gadget settings dialog. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
2. If the response cannot be read, the system checks whether the workspace has changed since the request began. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. After reading the response, the system checks again whether the workspace has changed since the request began. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success and, if it does not, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Gadget settings dialog [dashboard/gadget-settings.tsx:65-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-settings.tsx#L65-L106)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)



### UC-DASH-13: Change dashboard gadget template

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-13 [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Goal: Let any authenticated user change a gadget template and save the updated definition safely. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Actors: Any authenticated user [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Trigger: Any authenticated user chooses "Change template" on Use save definition mutation fn [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Confidence: inferred [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L554-L554)

#### Main Flow

1. Any authenticated user chooses Change template and saves the change to the gadget definition. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success, and if it does not, it reports the failure from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use save definition mutation fn [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)



### UC-DASH-01: Create dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-01 [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Goal: An authenticated user creates a new dashboard from the dashboard create dialog. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Actors: Any authenticated user [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Trigger: Any authenticated user chooses "Create" on Dashboard create dialog [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Confidence: inferred [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L122-L122)

#### Main Flow

1. Any authenticated user chooses Create in the dashboard create dialog to create a dashboard. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks the server response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)



### UC-DASH-02: Create dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-02 [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Goal: Let an authenticated user add a new group to a dashboard from the create dialog. [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Actors: Any authenticated user [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Trigger: Any authenticated user chooses "Create" on Dashboard create dialog [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Confidence: inferred [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)

#### Main Flow

1. Any authenticated user chooses the Create label in the dashboard create dialog to create a dashboard group. [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success before it returns the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system submits the group creation request, which must match the owning dashboard revision and keep the position within the allowed bounds. [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-DASH-04: Invalid task materialization idempotency scope [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)



### UC-DASH-04: Create gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-04 [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Goal: Add a gadget instance to a dashboard so the user can see it there. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Actors: Any authenticated user [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Trigger: Any authenticated user starts "Create gadget instance" on the screen [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Confidence: inferred [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Main Flow

1. Any authenticated user starts the action to create a gadget instance. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
2. The client submits a request to add the gadget instance to the chosen dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks the response to confirm whether the gadget instance was created. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Postconditions

- The client submits a request to add the gadget instance to the chosen dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Business Rules

- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)



### UC-DASH-03: Create gadget definition

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-03 [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Goal: Let an authenticated user save a new dashboard gadget definition only after the request passes validation and the workspace is still current. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Actors: Any authenticated user [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Trigger: Any authenticated user submits Use save definition mutation fn [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Confidence: inferred [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:440-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L440-L440)

#### Main Flow

1. Any authenticated user submits the save definition action to create a gadget definition. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the submitted source list contains only distinct values before the definition is saved. [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the source list contains duplicate values, the system rejects the request with the message "source_ids must contain distinct values". [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295)

#### Business Rules

- BR-DASH-09: Rejected with "source_ids must contain distinct values" when the source identifiers contain duplicate values [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Use save definition mutation fn [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)



### UC-DASH-16: Preview highlight rules

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-16 [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Goal: Let any authenticated user preview how highlight rules would apply to selected sources before relying on them. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Actors: Any authenticated user [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Trigger: Any authenticated user starts "Preview highlight rules" on the screen [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Confidence: inferred [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:460-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L460-L460)

#### Main Flow

1. Any authenticated user starts a request to preview highlight rules. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the selected sources and rule identifiers are distinct so that per-rule counts stay unambiguous. [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
5. The system checks whether the user has exceeded the per-minute preview allowance. [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the selected sources contain repeated values, the system rejects the request with the message "source_ids must contain distinct values". [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- If the actor identity is not a positive ID, the system rejects the request with the message "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the workspace identity or membership role is not valid, the system rejects the request with the message "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the membership revision is not a positive number, the system rejects the request with the message "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the user has made too many previews within the per-minute allowance, the system rejects the request with the message "Too many previews". [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415)

#### Business Rules

- BR-DASH-01: Days has a value limit [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811)
- BR-DASH-06: Rules may contain at least 1 items [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)
- BR-DASH-07: Gadget scope source item ids may contain at most 100 items [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814)
- BR-DASH-08: Rejected with "Too many previews" when the preview request count exceeds the per-minute preview limit [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415)
- BR-DASH-09: Rejected with "source_ids must contain distinct values" when the source identifiers contain duplicate values [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a UUID, or the role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REL-08: Observation query source ids may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)



### UC-DASH-18: Replace dashboard layout

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-18 [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Goal: Let an authenticated user replace the arrangement of a dashboard layout so the gadgets display in the chosen order and positions. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Actors: Any authenticated user [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Trigger: Any authenticated user starts "Replace dashboard layout" on Dashboard page [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Confidence: inferred [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L373-L373)

#### Main Flow

1. Any authenticated user starts replacing the dashboard layout from the Dashboard page. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-DASH-02: Items may contain at most 100 items [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Dashboard page [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)



### UC-DASH-19: list gadget definitions

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-19 [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
- Goal: not stated [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
- Actors: Any authenticated user [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
- Trigger: Any authenticated user starts "list gadget definitions" on Highlight rule editor [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
- Confidence: inferred [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L421-L421)

#### Main Flow

1. Any authenticated user starts "list gadget definitions" on Highlight rule editor. [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Business Rules

- BR-GEN-321: Limit must be at least 1 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Highlight rule editor [settings/highlight-rule-editor.tsx:115-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/highlight-rule-editor.tsx#L115-L177)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)



### UC-DASH-21: evaluate gadget highlights

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-21 [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
- Goal: not stated [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
- Actors: Any authenticated user [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
- Trigger: Any authenticated user starts "evaluate gadget highlights" on Watchlist gadget screen [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
- Confidence: inferred [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)

#### Preconditions

- Requires workspace read. [observations/routes.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L81-L81)

#### Main Flow

1. Any authenticated user starts "evaluate gadget highlights" on Watchlist gadget screen. [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)
5. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
6. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "invalid observation time window". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)

#### Business Rules

- BR-DASH-03: Dashboard highlight matched keywords may contain at most 16 items [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500)
- BR-DASH-05: Dashboard highlight reason must be at most 1000 characters long [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)
- BR-GEN-2886: Rejected with "invalid observation time window" when the window start is at or after the window end, or the window spans more than 3660 days [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
- BR-GEN-325: Observation query limit has a value limit [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65)
- BR-GEN-594: Observation query source ids may contain between 1 and 32 items [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REL-08: Observation query source ids may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Screens

- Watchlist gadget screen [gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)



### UC-DASH-20: get gadget definition usage

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-20 [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
- Goal: not stated [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
- Actors: Any authenticated user [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
- Trigger: Any authenticated user starts "get gadget definition usage" on the screen [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
- Confidence: inferred [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)

#### Main Flow

1. Any authenticated user starts "get gadget definition usage" on the screen. [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Definition not found. [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- If the condition is not met, the system shows "Definition not found". [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Business Rules

- BR-DASH-11: Rejected with "Definition not found" when the gadget definition lookup returns no result [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)
- BR-OWN-105: Rejected when the response does not indicate success [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)



## Screens

| Screen | Route |
|---|---|
| Dashboard page  | — |
| Highlight rule editor [settings/highlight-rule-editor.tsx:115-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/highlight-rule-editor.tsx#L115-L177) | — |
| Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390) | — |
| Gadget settings dialog [dashboard/gadget-settings.tsx:65-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-settings.tsx#L65-L106) | — |
| Use add gadget flow add definition  | — |
| Use save definition mutation fn  | — |
| Watchlist gadget screen [gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Dashboard and gadget management](fn-rules--cap-863f9963) [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401).

## Traceability

| Use case | Code |
|---|---|
| UC-DASH-08 | `delete_group` [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) |
| UC-DASH-11 | `list_dashboards` [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) |
| UC-DASH-09 | `get_dashboard` [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |
| UC-DASH-12 | `list_groups` [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |
| UC-DASH-10 | `get_definition` [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) |
| UC-DASH-15 | `patch_group` [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) |
| UC-DASH-05 | `deleteDashboard` [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) |
| UC-DASH-07 | `deleteGadgetInstance` [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) |
| UC-DASH-06 | `deleteGadgetDefinition` [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) |
| UC-DASH-17 | `renameDashboard` [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) |
| UC-DASH-14 | `patchGadgetInstance` [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) |
| UC-DASH-13 | `patchGadgetDefinition` [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) |
| UC-DASH-01 | `createDashboard` [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) |
| UC-DASH-02 | `createDashboardGroup` [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) |
| UC-DASH-04 | `createGadgetInstance` [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) |
| UC-DASH-03 | `createGadgetDefinition` [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) |
| UC-DASH-16 | `previewHighlightRules` [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) |
| UC-DASH-18 | `replaceDashboardLayout` [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) |
| UC-DASH-19 | — [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) |
| UC-DASH-21 | — [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) |
| UC-DASH-20 | — [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) |
