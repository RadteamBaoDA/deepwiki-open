# Dashboard and gadget configuration

## What It Is For

The dashboard feature lets users arrange their information into dashboards made of smaller panels called gadgets. Gadgets can be added, configured, changed, and removed as needs change. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)

```mermaid
flowchart LR
  u1["Delete a dashboard group"]
  a1("User with workspace write access")
  u2["GET /api/v1/dashboards"]
  a2("User with workspace observer read access")
  u3["Retrieve a dashboard"]
  u4["Retrieve dashboard groups"]
  u5["View a gadget definition"]
  u6["Update a dashboard group"]
  u7["Delete dashboard"]
  u8["Delete gadget instance"]
  u9["Delete gadget definition"]
  u10["Rename dashboard"]
  u11["Patch gadget instance"]
  u12["Change dashboard gadget template"]
  a1 --> u1
  a2 --> u2
  a2 --> u3
  a2 --> u4
  a2 --> u5
  a1 --> u6
  a1 --> u7
  a1 --> u8
  a1 --> u9
  a1 --> u10
  a1 --> u11
  a1 --> u12
```

[dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)

> 9 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with owner access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-DASH-08 | Delete a dashboard group | User with workspace write access calls DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id}. | DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id} | below [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) |
| UC-DASH-11 | GET /api/v1/dashboards | The system checks the entered data (Id must match the required format). | GET /api/v1/dashboards | below [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) |
| UC-DASH-09 | Retrieve a dashboard | The system checks that the request does not break this rule: Dashboard not found. | GET /api/v1/dashboards/{dashboard_id} | below [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |
| UC-DASH-12 | Retrieve dashboard groups | The system checks that the request does not break this rule: Dashboard not found. | GET /api/v1/dashboards/{dashboard_id}/groups | below [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |
| UC-DASH-10 | View a gadget definition | The system checks that the request does not break this rule: Definition not found. | GET /api/v1/gadget-definitions/{definition_id} | below [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) |
| UC-DASH-15 | Update a dashboard group | User with workspace write access calls PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id}. | PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id} | below [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) |
| UC-DASH-05 | Delete dashboard | The system verifies response. | User with workspace write access chooses "Delete" on Dashboard create dialog | below [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) |
| UC-DASH-07 | Delete gadget instance | The system verifies response. | User with workspace write access starts "Delete gadget instance" on the screen | below [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) |
| UC-DASH-06 | Delete gadget definition | The system verifies response. | User with workspace write access starts "Delete gadget definition" on Use add gadget flow add definition | below [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) |
| UC-DASH-17 | Rename dashboard | Save a renamed dashboard so the new title is stored for the workspace. | User with workspace write access chooses "Save" on Dashboard create dialog | below [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) |
| UC-DASH-14 | Patch gadget instance | The system verifies response. | User with workspace write access starts "Patch gadget instance" on Gadget settings dialog | below [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) |
| UC-DASH-13 | Change dashboard gadget template | The system verifies response. | User with workspace write access chooses "Change template" on Use save definition mutation fn | below [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) |
| UC-DASH-01 | Create dashboard | The system verifies response. | User with workspace write access chooses "Create" on Dashboard create dialog | below [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) |
| UC-DASH-02 | Create dashboard group | A user creates a new group on a dashboard so that related dashboard content is organized together. | User (not determined) chooses "Create" on Dashboard create dialog | below [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) |
| UC-DASH-04 | Create gadget instance | Add a new gadget instance to a dashboard in the workspace. | User (not determined) starts "Create gadget instance" on the screen | below [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) |
| UC-DASH-03 | Create gadget definition |  | User with workspace write access submits Use save definition mutation fn | below [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) |
| UC-DASH-16 | Preview highlight rules | The system validates the request. | User with workspace write access starts "Preview highlight rules" on the screen | below [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) |
| UC-DASH-18 | Replace dashboard layout | The system validates the request. | User with workspace write access starts "Replace dashboard layout" on Dashboard page | below [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) |
| UC-DASH-19 | list gadget definitions |  | User with workspace observer read access starts "list gadget definitions" on Highlight rule editor | below [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) |
| UC-DASH-21 | evaluate gadget highlights |  | User with workspace read access starts "evaluate gadget highlights" on Watchlist gadget screen | below [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) |
| UC-DASH-20 | get gadget definition usage |  | User (not determined) starts "get gadget definition usage" on the screen | below [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) |

### UC-DASH-08: Delete a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-08 | User with workspace write access calls DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id}. | User with workspace write access | DELETE /api/v1/dashboards/{dashboard_id}/groups/{group_id} | inferred [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272) |

#### Preconditions

- Requires workspace write. [dashboard/routes.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L277-L277)

#### Main Flow

1. A user with workspace write access sends a request to delete the specified group from the specified dashboard. [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:271-272](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L271-L272)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-11: GET /api/v1/dashboards

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-11 | The system checks the entered data (Id must match the required format). | User with workspace observer read access | GET /api/v1/dashboards | confirmed [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: GET /api/v1/dashboards
  s1->>s1: validates the request
  s1-->>a1: result
```

[dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:107-107](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L107-L107)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/dashboards. [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)
2. The system checks that the identifier in the request matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:105-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L105-L106)



### UC-DASH-09: Retrieve a dashboard

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-09 | The system checks that the request does not break this rule: Dashboard not found. | User with workspace observer read access | GET /api/v1/dashboards/{dashboard_id} | confirmed [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Retrieve a dashboard
  s1->>s1: validates the request
  s1->>s1: checks result
  s1-->>a1: result
  break rejected
  s1-->>a1: Dashboard not found
  end
```

[dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:140-140](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L140-L140)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/dashboards/{dashboard_id}. [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)
2. The system checks that the revision has a value limit and is at least 1. [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41) [tools/mcp_schemas.py:354-354](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L354-L354)
3. The system checks that the request does not break this rule: Dashboard not found. [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Dashboard not found" when no dashboard is found for the requested dashboard ID [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) | Dashboard not found |  | [BR-DASH-10](fn-rules--cap-863f9963) |


#### Business Rules

[BR-DASH-10](fn-rules--cap-863f9963), [BR-GEN-537](fn-rules--cap-gen), [BR-MCP-08](fn-rules--cap-a5615052) [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:138-139](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L138-L139)



### UC-DASH-12: Retrieve dashboard groups

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-12 | The system checks that the request does not break this rule: Dashboard not found. | User with workspace observer read access | GET /api/v1/dashboards/{dashboard_id}/groups | confirmed [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: Retrieve dashboard groups
  s1->>s1: validates the request
  s1->>s1: checks rows
  s1-->>a1: result
  break rejected
  s1-->>a1: Dashboard not found
  end
```

[dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:205-205](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L205-L205)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/dashboards/{dashboard_id}/groups. [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)
2. The system checks that the dashboard identifier has the required format and that the revision is a value of at least 1 within its limit. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [dashboard/models.py:41-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/models.py#L41-L41)
3. The system checks that the request does not break this rule: Dashboard not found. [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Dashboard not found" when the dashboard is not found [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) | Dashboard not found |  | [BR-DASH-12](fn-rules--cap-863f9963) |


#### Business Rules

[BR-DASH-12](fn-rules--cap-863f9963), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-GEN-537](fn-rules--cap-gen), [BR-MCP-08](fn-rules--cap-a5615052), [BR-OWN-11](fn-rules--cap-9056fbe1) [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:203-204](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L203-L204)



### UC-DASH-10: View a gadget definition

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-10 | The system checks that the request does not break this rule: Definition not found. | User with workspace observer read access | GET /api/v1/gadget-definitions/{definition_id} | confirmed [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: View a gadget definition
  s1->>s1: validates the request
  s1->>s1: checks result
  s1-->>a1: result
  break rejected
  s1-->>a1: Definition not found
  end
```

[dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:507-507](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L507-L507)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/gadget-definitions/{definition_id}. [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)
2. The system checks that the definition identifier is in the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Definition not found. [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Definition not found" when no gadget definition is found for the requested definition ID [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523) | Definition not found |  | [BR-DASH-11](fn-rules--cap-863f9963) |


#### Business Rules

[BR-AUTH-07](fn-rules--cap-fc749882), [BR-DASH-11](fn-rules--cap-863f9963), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [tools/registry.py:314-314](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/tools/registry.py#L314-L314) [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:503-504](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L503-L504)



### UC-DASH-15: Update a dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-15 | User with workspace write access calls PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id}. | User with workspace write access | PATCH /api/v1/dashboards/{dashboard_id}/groups/{group_id} | inferred [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248) |

#### Preconditions

- Requires workspace write. [dashboard/routes.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L253-L253)

#### Main Flow

1. A user with workspace write access submits a request to update a dashboard group. [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/routes.py:247-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L247-L248)


> Coverage: the analysed code path for this use case is incomplete.


### UC-DASH-05: Delete dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-05 | The system verifies response. | User with workspace write access | User with workspace write access chooses "Delete" on Dashboard create dialog | inferred [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Dashboard create dialog
  participant s1 as System
  a1->>u1: Delete
  u1->>s1: Delete dashboard
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:185-185](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L185-L185)

#### Main Flow

1. The user with workspace write access chooses the Delete option in the Dashboard create dialog to delete the dashboard. [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)
2. The system checks whether the workspace context has changed while the response was being read, and rejects the request if it has. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks again whether the workspace context has changed after the response body is parsed, and rejects the request if it has. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server response reports success, and rejects the request if it does not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:409-410](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L409-L410)



### UC-DASH-07: Delete gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-07 | The system verifies response. | User with workspace write access | User with workspace write access starts "Delete gadget instance" on the screen | inferred [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Delete gadget instance
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
```

[dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:350-350](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L350-L350)

#### Main Flow

1. The user with workspace write access starts deleting a gadget instance. [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-178](fn-rules--cap-gen), [BR-GEN-179](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:474-477](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L474-L477)



### UC-DASH-06: Delete gadget definition

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-06 | The system verifies response. | User with workspace write access | User with workspace write access starts "Delete gadget definition" on Use add gadget flow add definition | inferred [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Use add gadget flow add definition
  participant s1 as System
  a1->>u1: Delete gadget definition
  u1->>s1: Delete gadget definition
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:576-576](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L576-L576)

#### Main Flow

1. A user with workspace write access starts the delete gadget definition action from the add gadget flow. [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and rejects it if it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:527-527](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L527-L527)



### UC-DASH-17: Rename dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-17 | Save a renamed dashboard so the new title is stored for the workspace. | User with workspace write access | User with workspace write access chooses "Save" on Dashboard create dialog | inferred [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Dashboard create dialog
  participant s1 as System
  a1->>u1: Save
  u1->>s1: Rename dashboard
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:163-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L163-L163)

#### Main Flow

1. User with workspace write access opens Dashboard create dialog and chooses "Save". [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was unsuccessful and, if so, rejects it. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:398-399](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L398-L399)



### UC-DASH-14: Patch gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-14 | The system verifies response. | User with workspace write access | User with workspace write access starts "Patch gadget instance" on Gadget settings dialog | inferred [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Gadget settings dialog
  participant s1 as System
  a1->>u1: Patch gadget instance
  u1->>s1: Patch gadget instance
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:326-326](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L326-L326)

#### Main Flow

1. The User with workspace write access starts patching the gadget instance from the Gadget settings dialog. [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:457-458](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L457-L458)



### UC-DASH-13: Change dashboard gadget template

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-13 | The system verifies response. | User with workspace write access | User with workspace write access chooses "Change template" on Use save definition mutation fn | inferred [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Use save definition mutation fn
  participant s1 as System
  a1->>u1: Change template
  u1->>s1: Change dashboard gadget template
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:554-554](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L554-L554)

#### Main Flow

1. The user with workspace write access chooses Change template in the save definition mutation to patch the gadget definition. [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the request when the server response reports a failure and returns the error to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:516-516](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L516-L516)



### UC-DASH-01: Create dashboard

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-01 | The system verifies response. | User with workspace write access | User with workspace write access chooses "Create" on Dashboard create dialog | inferred [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Dashboard create dialog
  participant s1 as System
  a1->>u1: Create
  u1->>s1: Create dashboard
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:122-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L122-L122)

#### Main Flow

1. A user with workspace write access chooses Create in the Dashboard create dialog to create a dashboard. [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:388-388](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L388-L388)



### UC-DASH-02: Create dashboard group

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-02 | A user creates a new group on a dashboard so that related dashboard content is organized together. | User (not determined) | User (not determined) chooses "Create" on Dashboard create dialog | inferred [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Dashboard create dialog
  participant s1 as System
  a1->>u1: Create
  u1->>s1: Create dashboard group
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)

#### Main Flow

1. The user chooses Create in the Dashboard create dialog to create a dashboard group. [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and rejects it, reporting the failure, when it was not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-DASH-04](fn-rules--cap-863f9963), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:425-426](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L425-L426)



### UC-DASH-04: Create gadget instance

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-04 | Add a new gadget instance to a dashboard in the workspace. | User (not determined) | User (not determined) starts "Create gadget instance" on the screen | inferred [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  participant x1 as POST /api/v1/dashboards/ dashboardId /i…
  a1->>s1: Create gadget instance
  s1->>x1: POST /api/v1/dashboards/ dashboardId /i…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
```

[dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Main Flow

1. The User (not determined) starts creating a gadget instance. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
2. The system sends a request to add the gadget instance to the selected dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the result when the response is not successful and reports the error from the response body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system sends a request to add the gadget instance to the selected dashboard. [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:440-441](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L440-L441)



### UC-DASH-03: Create gadget definition

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-03 | The system checks that the request does not break this rule: source_ids must contain distinct values. | User with workspace write access | User with workspace write access submits Use save definition mutation fn | inferred [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Use save definition mutation fn
  participant s1 as System
  a1->>u1: Create gadget definition
  u1->>s1: Create gadget definition
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks source ids
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: source_ids must contain distinct values
  end
```

[dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:440-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L440-L440)

#### Main Flow

1. The workspace user with write access submits the save definition action to create the gadget definition. [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: source_ids must contain distinct values. [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "source_ids must contain distinct values" when the source IDs contain duplicate values [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) | source_ids must contain distinct values |  | [BR-DASH-09](fn-rules--cap-863f9963) |


#### Business Rules

[BR-DASH-09](fn-rules--cap-863f9963), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:506-506](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L506-L506)



### UC-DASH-16: Preview highlight rules

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-16 | The system validates the request. | User with workspace write access | User with workspace write access starts "Preview highlight rules" on the screen | inferred [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Preview highlight rules
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks source ids
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break rejected
  s1-->>a1: source_ids must contain distinct values
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  break rejected
  s1-->>a1: A valid workspace and membership role a…
  end
  Note over s1: 2 more exceptions: see table
```

[dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:460-460](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L460-L460)

#### Main Flow

1. A user with workspace write access starts previewing the highlight rules. [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: source_ids must contain distinct values. [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820)
5. The system submits the preview request. [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "source_ids must contain distinct values" when the source IDs contain duplicate values [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820) | source_ids must contain distinct values |  | [BR-DASH-09](fn-rules--cap-863f9963) |
| E3 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E5 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E6 | Rejected with "Too many previews" when the preview count for the minute exceeds the per-minute preview limit [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) | Too many previews |  | [BR-DASH-08](fn-rules--cap-863f9963) |


#### Business Rules

[BR-DASH-01](fn-rules--cap-863f9963), [BR-DASH-06](fn-rules--cap-863f9963), [BR-DASH-07](fn-rules--cap-863f9963), [BR-DASH-08](fn-rules--cap-863f9963), [BR-DASH-09](fn-rules--cap-863f9963), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69) [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:593-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L593-L593)



### UC-DASH-18: Replace dashboard layout

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-18 | The system validates the request. | User with workspace write access | User with workspace write access starts "Replace dashboard layout" on Dashboard page | inferred [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Dashboard page
  participant s1 as System
  a1->>u1: Replace dashboard layout
  u1->>s1: Replace dashboard layout
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)

#### Preconditions

- Requires workspace write. [dashboard/routes.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L373-L373)

#### Main Flow

1. A User with workspace write access starts replacing the dashboard layout from the Dashboard page. [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports a failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends the request to replace the dashboard layout. [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-DASH-02](fn-rules--cap-863f9963), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:491-492](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L491-L492)



### UC-DASH-19: list gadget definitions

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-19 | not stated | User with workspace observer read access | User with workspace observer read access starts "list gadget definitions" on Highlight rule editor | inferred [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Highlight rule editor
  participant s1 as System
  a1->>u1: list gadget definitions
  u1->>s1: list gadget definitions
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)

#### Preconditions

- Requires workspace observer read. [dashboard/routes.py:421-421](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L421-L421)

#### Main Flow

1. User with workspace observer read access starts "list gadget definitions" on Highlight rule editor. [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-321](fn-rules--cap-gen), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:501-501](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L501-L501)



### UC-DASH-21: evaluate gadget highlights

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-21 | not stated | User with workspace read access | User with workspace read access starts "evaluate gadget highlights" on Watchlist gadget screen | inferred [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Watchlist gadget screen
  participant s1 as System
  a1->>u1: evaluate gadget highlights
  u1->>s1: evaluate gadget highlights
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Observation query is invalid
  end
```

[dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)

#### Preconditions

- Requires workspace read. [observations/routes.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L81-L81)

#### Main Flow

1. User with workspace read access starts "evaluate gadget highlights" on Watchlist gadget screen. [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)
5. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
6. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Observation query is invalid". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106) [observations/routes.py:109-109](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L109-L109) | 422: Observation query is invalid |  | [BR-GEN-3513](fn-rules--cap-gen) |


#### Business Rules

[BR-DASH-03](fn-rules--cap-863f9963), [BR-DASH-05](fn-rules--cap-863f9963), [BR-GEN-325](fn-rules--cap-gen), [BR-GEN-3513](fn-rules--cap-gen), [BR-GEN-594](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69) [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:584-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L584-L584) [observations/api.ts:69-69](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L69-L69)



### UC-DASH-20: get gadget definition usage

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-DASH-20 | not stated | User (not determined) | User (not determined) starts "get gadget definition usage" on the screen | inferred [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant s1 as System
  a1->>s1: get gadget definition usage
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks result
  s1-->>a1: result
  break stale workspace error
  s1-->>a1: stale workspace error
  end
  break rejected
  s1-->>a1: Definition not found
  end
```

[dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)

#### Main Flow

1. User (not determined) starts "get gadget definition usage" on the screen. [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Definition not found. [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Definition not found". [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) | Definition not found |  | [BR-DASH-11](fn-rules--cap-863f9963) |


#### Business Rules

[BR-DASH-11](fn-rules--cap-863f9963), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523)

#### Test Scenarios

- [Test Scenarios: Dashboard and gadget configuration](fn-tests--cap-863f9963) [dashboard/api.ts:603-603](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/api.ts#L603-L603)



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

### Highlight rule editor

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Highlight rule editor</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Highlight rules</div><div style="font-weight:700;margin:4px 0">Rules for this gadget</div><div style="font-weight:700;margin:4px 0">Current matches</div><div style="font-size:12px;opacity:.7">A rule highlights items whose text contains any of its keywords. Each rule belongs to one gadget.</div><div style="font-size:12px;opacity:.7">Separate with commas. Up to 16 keywords.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Gadget</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Cooldown (minutes)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">0</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Stop notifying after</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Quiet hours start</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Quiet hours end</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Sources</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Topics (any match)</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Severity</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Create a notification when this rule matches</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Keywords (any match)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Add rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Edit rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save rule</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Delete rule</span><span style="font-size:11px;opacity:.7">+1 more</span></div></div></div>

[settings/highlight-rule-editor.tsx:115-177](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/highlight-rule-editor.tsx#L115-L177) [settings/highlight-rule-editor.tsx:149-163](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/highlight-rule-editor.tsx#L149-L163)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Gadget | select | — | — |
| Cooldown (minutes) | number | — | — |
| Stop notifying after | date | — | — |
| Quiet hours start | text | — | — |
| Quiet hours end | text | — | — |
| Sources | select | — | — |
| Topics (any match) | checkbox | — | — |
| Severity | select | — | — |
| Create a notification when this rule matches | checkbox | — | — |
| Keywords (any match) | text | — | — |
| Retry | button | — | — |
| Add rule | button | `!write.isPending` | — |
| Edit rule | button | — | — |
| Save rule | button | — | — |
| Cancel | button | — | — |
| Delete rule | button | `write.isPending` | — |
| Remove unavailable topic | button | — | — |

### Dashboard create dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Dashboard create dialog</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Or start from a template</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Dashboard name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Dashboard name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Group name</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Delete</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Cancel</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Create</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save</span></div></div></div>

[dashboard/dashboard-dialogs.tsx:377-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L377-L390) [dashboard/dashboard-dialogs.tsx:392-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/dashboard-dialogs.tsx#L392-L403)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Dashboard name | text | — | — |
| Dashboard name | text | — | — |
| Group name | text | — | — |
| Delete | button (primary) | `!pending` | UC-DASH-05 |
| Cancel | button | — | — |
| Create | button | — | UC-DASH-02 |
| Save | button | — | UC-DASH-17 |

### Gadget settings dialog

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Gadget settings dialog</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Configure gadget instance</div><div style="font-size:12px;opacity:.7">Change the data source, filters and highlight rules of this {renderer} gadget. It updates everywhere the saved gadget is used.</div><div style="font-size:12px;opacity:.7">Leave empty to use the gadget name</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Title on this dashboard (optional)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Patch gadget instance</span></div></div></div>

[dashboard/gadget-settings.tsx:65-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-settings.tsx#L65-L106) [dashboard/gadget-settings.tsx:86-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-settings.tsx#L86-L96)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Title on this dashboard (optional) | text | — | — |
| Patch gadget instance | button (primary) | — | UC-DASH-14 |

### Watchlist gadget screen

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Watchlist gadget screen</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Search in this gadget</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Add rule</span></div></div></div>

[gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370) [gadgets/watchlist-gadget.tsx:341-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L341-L348)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Search in this gadget | text | — | — |
| Add rule | button | — | — |

## Rules

The business rules of this feature are listed in [Business Rules: Dashboard and gadget configuration](fn-rules--cap-863f9963): 12 validation [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401).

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
