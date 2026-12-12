# Dashboard and gadget management

## What It Is For

Gadgets are the individual panels that show information on the dashboard. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) - Any signed-in user can delete a dashboard from the create dialog. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) - Renaming a dashboard is checked so that the new name remains valid for the current workspace. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) - Removing a gadget from the dashboard returns either a confirmed result or a clear error message. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) - Removing a gadget definition is available from the add gadget flow. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) - Dashboard groups can be updated, and a group can be removed so that it no longer belongs to the dashboard layout. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) - External clients can list their dashboards after the system validates the request. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) - External clients can retrieve a specific dashboard by its identifier when the request is valid and the dashboard exists. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) - External clients can see the groups on a requested dashboard. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) - External clients can retrieve a single gadget definition, or receive a not-found response if none exists. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) - A highlight rule set must contain at least one rule. [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) - A preview request may include between 1 and 25 items. [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) - A preview request may reference at most 100 source items. [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) - Matched keywords are capped at 16 per result. [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) - A reason entered for a highlight must be between 1 and 300 characters. [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) - The number of days in a highlight rule has an upper limit. [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) - Preview requests are limited per minute, and requests above that limit are rejected. [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) - Requests that list the same source identifier more than once are rejected. [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-DASH-08 | Delete a dashboard group | command | External client [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) |
| UC-DASH-11 | List dashboards for an external client | command | External client [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) |
| UC-DASH-09 | Retrieve a dashboard | command | External client [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |
| UC-DASH-12 | List dashboard groups for an external client | command | External client [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |
| UC-DASH-10 | Get a gadget definition | command | External client [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) |
| UC-DASH-15 | Update a dashboard group | command | External client [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) |
| UC-DASH-05 | Delete dashboard | command | Any authenticated user [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) |
| UC-DASH-07 | Delete gadget instance | command | Any authenticated user [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) |
| UC-DASH-06 | Delete gadget definition | command | Any authenticated user [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) |
| UC-DASH-17 | Save dashboard rename | command | Any authenticated user [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) |
| UC-DASH-14 | Patch gadget instance | command | Any authenticated user [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) |
| UC-DASH-13 | Change gadget definition template | command | Any authenticated user [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) |
| UC-DASH-01 | Create dashboard | command | Any authenticated user [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) |
| UC-DASH-02 | Create dashboard group | command | Any authenticated user [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) |
| UC-DASH-04 | Create dashboard gadget instance | command | Any authenticated user [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) |
| UC-DASH-03 | Create gadget definition | command | Any authenticated user [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) |
| UC-DASH-16 | Preview highlight rules | command | Any authenticated user [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) |
| UC-DASH-18 | Replace dashboard layout | command | Any authenticated user [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) |
| UC-DASH-19 | list gadget definitions | query | Any authenticated user [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) |
| UC-DASH-21 | evaluate gadget highlights | query | Any authenticated user [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) |
| UC-DASH-20 | get gadget definition usage | query | Any authenticated user [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) |

### UC-DASH-08: Delete a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-08 [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Goal: Remove a dashboard group from a dashboard so that it is no longer part of the dashboard layout. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Actors: External client [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Trigger: DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id} [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)
- Confidence: inferred [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Main Flow

1. An external client sends a request to delete a specified group from a specified dashboard. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-11: List dashboards for an external client

#### Summary

- Id: UC-DASH-11 [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Goal: An external client retrieves its dashboards after the request is checked for a valid identifier. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Actors: External client [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Trigger: GET /api/v1/dashboards [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
- Confidence: confirmed [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)

#### Main Flow

1. The external client requests the list of dashboards. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
2. The system checks that the identifier in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)



### UC-DASH-09: Retrieve a dashboard

#### Summary

- Id: UC-DASH-09 [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Goal: An external client retrieves a dashboard by its identifier, provided the request is valid and the dashboard exists. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Actors: External client [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Trigger: GET /api/v1/dashboards/{dashboard_id} [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
- Confidence: confirmed [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)

#### Main Flow

1. An external client requests a dashboard by its identifier. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
2. The system validates the revision in the request, which has a value limit and must be at least 1. [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354)
3. The system checks whether the requested dashboard was found. [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Dashboard not found". [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)

#### Business Rules

- BR-CONV-15: Revision must be between 1 and 9007199254740991 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-DASH-09: Rejected with "Dashboard not found" when the dashboard lookup by dashboard ID returns a missing result [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)
- BR-GEN-547: Revision must be between 1 and 9007199254740991 [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)



### UC-DASH-12: List dashboard groups for an external client

#### Summary

- Id: UC-DASH-12 [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Goal: An external client retrieves the groups of a requested dashboard. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Actors: External client [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Trigger: GET /api/v1/dashboards/{dashboard_id}/groups [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
- Confidence: confirmed [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)

#### Main Flow

1. The external client requests the groups of a dashboard by its dashboard identifier. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
2. The system checks that the dashboard identifier matches the required format and that the revision has a value limit and is at least 1. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41)
3. The system checks whether the dashboard can be found for the requested scope, and if not, it reports that the dashboard was not found. [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)

#### Alternative and Exception Flows

- If no dashboard rows are found, the system responds with a not-found error and the message "Dashboard not found". [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)

#### Business Rules

- BR-CONV-15: Revision must be between 1 and 9007199254740991 [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354) [tools/models.py:380-380](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/models.py#L380-L380)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-DASH-11: Rejected with "Dashboard not found" when the rows are None [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-GEN-547: Revision must be between 1 and 9007199254740991 [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [dashboard/schemas.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L41-L41)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)



### UC-DASH-10: Get a gadget definition

#### Summary

- Id: UC-DASH-10 [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Goal: An external client retrieves a single dashboard gadget definition by its identifier, or receives a not-found response if none exists. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Actors: External client [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Trigger: GET /api/v1/gadget-definitions/{definition_id} [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
- Confidence: confirmed [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)

#### Main Flow

1. The external client requests a gadget definition by its definition identifier. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
2. The system checks that the definition identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether a gadget definition was found for that identifier. [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Alternative and Exception Flows

- The system returns a not-found error with the message "Definition not found" when no gadget definition matches the identifier. [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Business Rules

- BR-AUTH-07: Max result bytes has a value limit [tools/registry.py:314-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L314-L314)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-DASH-10: Rejected with "Definition not found" when the gadget definition lookup by definition ID or the gadget definition usage lookup returns a missing result [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)



### UC-DASH-15: Update a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-15 [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Goal: An external client updates a group on a dashboard. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Actors: External client [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Trigger: PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id} [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)
- Confidence: inferred [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Main Flow

1. The external client sends a request to update a group on a dashboard. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-05: Delete dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-05 [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Goal: Allow any authenticated user to delete a dashboard from the dashboard create dialog. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Actors: Any authenticated user [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Trigger: Any authenticated user chooses "Delete" on Dashboard create dialog [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
- Confidence: inferred [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)

#### Main Flow

1. Any authenticated user chooses Delete in the Dashboard create dialog to delete a dashboard. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)



### UC-DASH-07: Delete gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-07 [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Goal: An authenticated user removes a dashboard gadget instance and receives a confirmed result or a clear error. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Actors: Any authenticated user [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Trigger: Any authenticated user starts "Delete gadget instance" on the screen [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
- Confidence: inferred [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)

#### Main Flow

1. Any authenticated user starts deleting a gadget instance. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success before returning the result to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-183: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-184: Expected revision must be between 1 and 9007199254740991 [connectors/oauth_routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L76-L76) [connectors/oauth_routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/oauth_routes.py#L68-L68)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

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

- Requires workspace write. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)

#### Main Flow

1. Any authenticated user starts deleting a gadget definition from the add gadget flow. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server reported success for the request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Use add gadget flow add definition [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)



### UC-DASH-17: Save dashboard rename

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-17 [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Goal: An authenticated user saves a new dashboard name from the create dialog, and the system confirms the change is still valid for the current workspace. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Actors: Any authenticated user [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Trigger: Any authenticated user chooses "Save" on Dashboard create dialog [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
- Confidence: inferred [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)

#### Main Flow

1. Any authenticated user chooses Save in the dashboard create dialog to rename the dashboard. [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the reply from the server was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)



### UC-DASH-14: Patch gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-14 [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Goal: The system checks that the request does not break this rule: response.ok. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Actors: Any authenticated user [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Trigger: Any authenticated user starts "Patch gadget instance" on Gadget settings dialog [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
- Confidence: inferred [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)

#### Main Flow

1. The authenticated user starts a patch to a gadget instance from the gadget settings dialog. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server reported success for the patch request. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Gadget settings dialog [dashboard/gadget-settings.tsx:65-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-settings.tsx#L65-L106)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)



### UC-DASH-13: Change gadget definition template

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-13 [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Goal: The system checks that the request does not break this rule: response.ok. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Actors: Any authenticated user [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Trigger: Any authenticated user chooses "Change template" on Use save definition mutation fn [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
- Confidence: inferred [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Main Flow

1. Any authenticated user chooses Change template to patch the gadget definition. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Use save definition mutation fn [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)



### UC-DASH-01: Create dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-01 [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Goal: Let a signed-in user create a new dashboard from the Dashboard create dialog. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Actors: Any authenticated user [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Trigger: Any authenticated user chooses "Create" on Dashboard create dialog [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
- Confidence: inferred [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)

#### Main Flow

1. The user chooses Create in the Dashboard create dialog to create a dashboard. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful before returning its body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)



### UC-DASH-02: Create dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-02 [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Goal: An authenticated user creates a new group on a dashboard, with the system checking that the workspace is current and the request is valid. [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Actors: Any authenticated user [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Trigger: Any authenticated user chooses "Create" on Dashboard create dialog [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
- Confidence: inferred [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)

#### Main Flow

1. Any authenticated user chooses Create in the dashboard create dialog to create a dashboard group. [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success before it returns the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the group position has a value within the allowed limit. [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-477: Invalid task materialization idempotency scope [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)

#### Screens

- Dashboard create dialog [dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)



### UC-DASH-04: Create dashboard gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-04 [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Goal: An authenticated user adds a gadget instance to a dashboard and receives a result that reflects whether the workspace is still current. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Actors: Any authenticated user [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Trigger: Any authenticated user starts "Create dashboard gadget instance" on the screen [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
- Confidence: inferred [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Main Flow

1. Any authenticated user starts creating a gadget instance. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
2. The system sends a request to add the gadget instance to the chosen dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends a request to add the gadget instance to the chosen dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)



### UC-DASH-03: Create gadget definition

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-03 [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Goal: An authenticated user saves a new gadget definition to the workspace, and the system rejects it if the workspace has changed or its source list contains duplicates. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Actors: Any authenticated user [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Trigger: Any authenticated user submits Use save definition mutation fn [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
- Confidence: inferred [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Main Flow

1. Any authenticated user submits the save definition action on the gadget screen. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
2. When reading the server response fails, the system checks whether the user has switched workspaces since the request was sent. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. After reading the server response, the system checks again whether the user has switched workspaces since the request was sent. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: source_ids must contain distinct values. [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the sources list contains duplicate entries, the system rejects the request with the message "source_ids must contain distinct values" and saves nothing. [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295)

#### Business Rules

- BR-DASH-08: Rejected with "source_ids must contain distinct values" when the source identifiers list contains duplicate entries [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Use save definition mutation fn [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)



### UC-DASH-16: Preview highlight rules

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-16 [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Goal: The system validates the request. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Actors: Any authenticated user [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Trigger: Any authenticated user starts "Preview highlight rules" on the screen [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
- Confidence: inferred [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)

#### Main Flow

1. An authenticated user starts previewing highlight rules. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the source identifiers contain distinct values. [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
5. The system checks the request limits: days must stay within the value limit, rules must contain at least 1 item, source ids must contain at least 1 item, and source item ids must be at most 100 characters long. [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "source_ids must contain distinct values". [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "Too many previews". [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415)

#### Business Rules

- BR-DASH-01: Days has a value limit [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811)
- BR-DASH-05: Rules may contain at least 1 items [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)
- BR-DASH-06: Source item ids may contain at most 100 items [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814)
- BR-DASH-07: Rejected with "Too many previews" when the count is greater than the preview limit per minute [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415)
- BR-DASH-08: Rejected with "source_ids must contain distinct values" when the source identifiers list contains duplicate entries [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-604: Allowed sources may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget management](fn-tests--cap-863f9963) [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)



### UC-DASH-18: Replace dashboard layout

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-DASH-18 [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Goal: An authenticated user replaces the layout of their dashboard with a validated new arrangement of gadgets. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Actors: Any authenticated user [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Trigger: Any authenticated user starts "Replace dashboard layout" on Dashboard page [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
- Confidence: inferred [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)

#### Preconditions

- Requires workspace write. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)

#### Main Flow

1. Any authenticated user starts replacing the dashboard layout from the Dashboard page. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system confirms that the response was successful before returning the result. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the layout contains at most 100 items. [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-DASH-02: Items may contain between 1 and 25 items [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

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

- Requires workspace observer read. [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)

#### Main Flow

1. Any authenticated user starts "list gadget definitions" on Highlight rule editor. [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-333: Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GEN-334: Items shown must be between 1 and 100 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)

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

- Requires workspace read. [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)

#### Main Flow

1. Any authenticated user starts "evaluate gadget highlights" on Watchlist gadget screen. [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)
5. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
6. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invalid observation time window". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)

#### Business Rules

- BR-DASH-03: Matched keywords may contain at most 16 items [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500)
- BR-DASH-04: Reason must be between 1 and 300 characters long [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)
- BR-ENT-19: Items shown must be between 1 and 100 [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65)
- BR-ENT-35: Allowed sources may contain between 1 and 32 items [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)
- BR-ENT-45: Rejected with "invalid observation time window" when the start time is on or after the end time, or the time window between start and end exceeds the maximum allowed duration [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-604: Allowed sources may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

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
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Definition not found. [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Definition not found". [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Business Rules

- BR-DASH-10: Rejected with "Definition not found" when the gadget definition lookup by definition ID or the gadget definition usage lookup returns a missing result [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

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
