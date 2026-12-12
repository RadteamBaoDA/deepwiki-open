# Workspace Knowledge Management

## What It Is For

Users can create a new entity with a validated name, aliases, and metadata. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) They can also update existing entities, and the system checks that each request does not break the required rules. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) Users can attach an alias from the entity's detail screen and receive clear feedback if it cannot be saved. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) They can also remove an alias so the entity no longer carries that name. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) Limits keep records consistent, with at most 100 aliases per entity and descriptions of up to 20,000 characters. [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48) Users can preview a merge to see how one entity would combine into another before any change is made. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) A merge combines two records into one consistent entity only after confirming that the data on each side is still current. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) Users can likewise preview how an entity would be split into a new entity, and the workspace, response, and request are checked before the split is shown. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) The split itself is validated when it is submitted. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) Split and suppression actions must each reference between 1 and 200 pieces of supporting evidence. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) Overall, identity is corrected through edits, aliases, previewed merges and splits, and evidence suppression. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) Review candidates can be assigned and confirmed against evidence. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) Relationship review candidates can be resolved from the entity review card using exact endpoint evidence, which keeps decisions grounded in the source data. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) Users can retrieve the entity extraction results recorded for a specific document version, so results can be checked against the source material. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) Evidence membership identifiers must be unique, which keeps links between evidence and entities unambiguous. [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473) [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-ENT-05 | Delete a canonical entity | command | External client [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |
| UC-ENT-06 | Retrieve entity extractions for a document version | command | External client [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |
| UC-ENT-04 | Delete entity alias | command | Any authenticated user [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |
| UC-ENT-13 | Update entity | command | Any authenticated user [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |
| UC-ENT-03 | Create entity | command | Any authenticated user [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |
| UC-ENT-02 | Assign and confirm entity review evidence | command | Any authenticated user [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |
| UC-ENT-10 | Resolve relationship review | command | Any authenticated user [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |
| UC-ENT-01 | Add entity alias | command | Any authenticated user [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |
| UC-ENT-08 | Preview entity merge | command | Any authenticated user [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |
| UC-ENT-09 | Preview splitting an entity | command | Any authenticated user [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |
| UC-ENT-07 | Merge entity | command | Any authenticated user [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |
| UC-ENT-11 | Split entity | command | Any authenticated user [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |
| UC-ENT-12 | Suppress entity evidence | command | Any authenticated user [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) |
| UC-ENT-16 | Refresh entities | query | Any authenticated user [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |
| UC-ENT-17 | Load more review candidates | query | Any authenticated user [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |
| UC-ENT-14 | Review the canonical entity | query | Any authenticated user [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) |
| UC-ENT-15 | Review the canonical entity | query | Any authenticated user [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |

### UC-ENT-05: Delete a canonical entity

#### Summary

- Id: UC-ENT-05 [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Goal: The system checks that the request does not break this rule: Entity not found. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Actors: External client [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Trigger: DELETE /api/v1/entities/{Entity} [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Confidence: confirmed [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)

#### Preconditions

- Requires workspace write. [entities/routes.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L491-L491)

#### Main Flow

1. The external client sends a request to delete an entity, identified by its entity ID. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
2. The system checks that the entity ID matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the entity exists. [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)

#### Alternative and Exception Flows

- If the entity cannot be found during deletion, the system returns the message "Entity not found". [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)

#### Business Rules

- BR-ENT-31: Rejected with "Entity not found" when the public entity deletion does not succeed [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)



### UC-ENT-06: Retrieve entity extractions for a document version

#### Summary

- Id: UC-ENT-06 [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Goal: An external client obtains the entity extraction results recorded for a given document version. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Actors: External client [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Trigger: GET /api/v1/entities/extractions/{document_version_id} [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Confidence: confirmed [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)

#### Main Flow

1. The external client requests the entity extractions for a document version by its identifier. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
2. The system checks that the document version identifier has the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Business Rules

- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)



### UC-ENT-04: Delete entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-04 [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Goal: An authenticated user removes an alias from an entity so that the entity no longer carries that alternative name. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Actors: Any authenticated user [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Trigger: Any authenticated user starts "Delete entity alias" on Entity detail [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Confidence: inferred [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)

#### Preconditions

- Requires workspace write. [entities/routes.py:243-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L243-L243)

#### Main Flow

1. Any authenticated user starts deleting an entity alias from the Entity detail screen. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful and, if it was not, reports the failure to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)



### UC-ENT-13: Update entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-13 [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Goal: The system checks that the request does not break this rule: Entity not found. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Actors: Any authenticated user [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Trigger: Any authenticated user starts "Update entity" on Entity detail [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Confidence: inferred [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)

#### Preconditions

- Requires workspace write. [entities/routes.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L464-L464)

#### Main Flow

1. Any authenticated user starts updating an entity from the Entity detail screen. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the update request, including the expected revision, the optional reason, and any changed name, description, or metadata. [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84)
5. The system looks up the entity and treats it as not found when no matching entity exists. [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the entity cannot be found, the request fails with the message "Entity not found". [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Business Rules

- BR-ENT-12: Tracked Entity expected revision must be at least 1 [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84)
- BR-ENT-28: Rejected with "Entity not found" when the entity is None and the states are None [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)



### UC-ENT-03: Create entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-03 [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Goal: Allow an authenticated user to add a new entity with a validated name, aliases, and metadata to the workspace. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Actors: Any authenticated user [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Trigger: Any authenticated user chooses "Create entity" on Entity list [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Confidence: inferred [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)

#### Preconditions

- Requires workspace write. [entities/routes.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L167-L167)

#### Main Flow

1. Any authenticated user chooses Create entity on the Entity list screen. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system collapses extra whitespace in the entity name and checks that the name is not blank. [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)
4. The system validates the entity type, name, description, metadata, aliases, and audit reason in the request. [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)
5. The system checks a condition that the request must meet. [entities/routes.py:172-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L172-L178)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "name cannot be blank". [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)

#### Business Rules

- BR-ENT-01: Tracked Entity aliases may contain at most 100 items [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50)
- BR-ENT-02: Tracked Entity description must be at most 20000 characters long [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)
- BR-ENT-17: Name must be between 1 and 300 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47)
- BR-ENT-18: Name must be between 1 and 300 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47)
- BR-ENT-29: Rejected with "name cannot be blank" when the value is empty [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)



### UC-ENT-02: Assign and confirm entity review evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-02 [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Goal: The system checks a condition that the request must meet. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Actors: Any authenticated user [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Trigger: Any authenticated user chooses "Assign and confirm evidence" on Entity review card [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Confidence: inferred [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)

#### Main Flow

1. Any authenticated user chooses Assign and confirm evidence on the Entity review card. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system validates the request. [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)
4. The system checks whether the review candidate exists and reports a not-found result if it does not. [entities/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L127-L128)
5. The system checks for an assignment conflict and reports a conflict result if one is found. [entities/routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L129-L130)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-10: Entity review assignment expected owner generation must be at least 1 [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406)
- BR-ENT-15: Entity review assignment expected source generation must be at least 1 [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)
- BR-ENT-16: Entity review assignment expected target revision must be at least 1 [entities/schemas.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L408-L408)
- BR-ENT-20: Entity review assignment reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409)
- BR-ENT-24: Entity review assignment reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409)
- BR-ENT-27: Entity review assignment snapshot digest must match the required format [entities/schemas.py:404-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L404-L404)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity review card [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)



### UC-ENT-10: Resolve relationship review

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-10 [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Goal: An authenticated user resolves a relationship review candidate from the entity review card using exact endpoint evidence. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Actors: Any authenticated user [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Trigger: Any authenticated user chooses "Resolve from exact endpoint evidence" on Entity review card [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Confidence: inferred [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Main Flow

1. Any authenticated user chooses "Resolve from exact endpoint evidence" on the entity review card to resolve the relationship review. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
2. The system submits the relationship resolution for the selected review candidate. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the response indicates success, returning the result when it does and reporting the failure when it does not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system submits the relationship resolution for the selected review candidate. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity review card [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)



### UC-ENT-01: Add entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-01 [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Goal: Let any authenticated user attach an alias to an entity from its detail screen and receive clear feedback when the alias cannot be saved. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Actors: Any authenticated user [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Trigger: Any authenticated user starts "Add entity alias" on Entity detail [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Confidence: inferred [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)

#### Preconditions

- Requires workspace write. [entities/routes.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L210-L210)

#### Main Flow

1. The authenticated user starts adding an alias from the Entity detail screen. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)



### UC-ENT-08: Preview entity merge

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-08 [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Goal: An authenticated user previews how an entity would be merged into another entity so that the result can be reviewed before any correction is made. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Actors: Any authenticated user [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Trigger: Any authenticated user starts "Preview entity merge" on Entity detail [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Confidence: inferred [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)

#### Main Flow

1. Any authenticated user starts a merge preview for an entity from the Entity detail screen. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response is valid and successful, and reports the failure if it is not. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system sends the merge preview request with the target entity and the expected revisions of both entities, along with a reason for the merge. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-09: Entity merge expected into revision must be at least 1 [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453)
- BR-ENT-11: Entity merge expected revision must be at least 1 [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)
- BR-ENT-19: Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-ENT-23: Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)



### UC-ENT-09: Preview splitting an entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-09 [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Goal: An authenticated user previews how an entity would be split into a new entity, and the system checks that the workspace, response, and request are valid before the split is shown. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Actors: Any authenticated user [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Trigger: Any authenticated user starts "Preview splitting an entity" on Entity detail [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Confidence: inferred [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)

#### Main Flow

1. Any authenticated user starts previewing a split of an entity from the Entity detail screen. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success or failure. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the evidence membership IDs in the request are unique, so that each item is applied only once. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-03: Evidence membership IDs must be unique [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)
- BR-ENT-05: Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-07: Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-13: Entity split expected revision must be at least 1 [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463)
- BR-ENT-21: Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-ENT-25: Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)



### UC-ENT-07: Merge entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-07 [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Goal: Combine two entity records into one consistent entity after confirming that the data each side expects is still current. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Actors: Any authenticated user [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Trigger: Any authenticated user starts "Merge entity" on Entity detail [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Confidence: inferred [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)

#### Preconditions

- Requires workspace write. [entities/routes.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L353-L353)

#### Main Flow

1. An authenticated user starts a merge from the entity detail screen. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-09: Entity merge expected into revision must be at least 1 [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453)
- BR-ENT-11: Entity merge expected revision must be at least 1 [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)
- BR-ENT-19: Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-ENT-23: Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)



### UC-ENT-11: Split entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-11 [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Goal: The system validates the request. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Actors: Any authenticated user [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Trigger: Any authenticated user starts "Split entity" on Entity detail [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Confidence: inferred [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)

#### Preconditions

- Requires workspace write. [entities/routes.py:390-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L390-L390)

#### Main Flow

1. Any authenticated user starts an entity split from the Entity detail screen. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response indicates success before returning the result to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the evidence memberships in the split request are unique and rejects the request with "Evidence membership IDs must be unique" if any membership is repeated. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-03: Evidence membership IDs must be unique [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)
- BR-ENT-05: Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-07: Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-13: Entity split expected revision must be at least 1 [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463)
- BR-ENT-21: Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-ENT-25: Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)



### UC-ENT-12: Suppress entity evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-12 [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
- Goal: Any authenticated user suppresses selected evidence memberships from an entity so that they no longer count toward it. [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
- Actors: Any authenticated user [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
- Trigger: Any authenticated user starts "Suppress entity evidence" on Entity detail [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
- Confidence: inferred [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)

#### Preconditions

- Requires workspace write. [entities/routes.py:427-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L427-L427)

#### Main Flow

1. Any authenticated user starts suppressing entity evidence from the Entity detail screen. [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
2. The system checks that the evidence memberships to suppress are unique, and rejects the request with the message "Evidence membership IDs must be unique" if any are repeated. [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)

#### Business Rules

- BR-ENT-04: Evidence membership IDs must be unique [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)
- BR-ENT-06: Entity suppression evidence ids may contain between 1 and 200 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)
- BR-ENT-08: Entity suppression evidence ids may contain between 1 and 200 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)
- BR-ENT-14: Entity suppression expected revision must be at least 1 [entities/schemas.py:482-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L482-L482)
- BR-ENT-22: Entity suppression reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483)
- BR-ENT-26: Entity suppression reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)



### UC-ENT-16: Refresh entities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-16 [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Goal: not stated [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Actors: Any authenticated user [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Trigger: Any authenticated user chooses "Refresh entities" on Entity gadget [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Confidence: inferred [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)

#### Preconditions

- Requires workspace observer read. [entities/routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L76-L76)

#### Main Flow

1. Any authenticated user opens Entity gadget and chooses "Refresh entities". [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity gadget [gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)



### UC-ENT-17: Load more review candidates

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-17 [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Goal: not stated [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Actors: Any authenticated user [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Trigger: Any authenticated user chooses "Load more review candidates" on Entity list [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Confidence: inferred [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)

#### Preconditions

- Requires workspace observer read. [entities/routes.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L94-L94)

#### Main Flow

1. Any authenticated user opens Entity list and chooses "Load more review candidates". [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [entities/routes.py:103-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L103-L105)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)



### UC-ENT-14: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-14 [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Goal: not stated [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Actors: Any authenticated user [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Trigger: Any authenticated user chooses "Review the canonical entity" on Entity documents tab [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Confidence: inferred [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

> Note: +5 more in the rule catalogue [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Preconditions

- Requires workspace observer read, workspace read. [entities/routes.py:186-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L186-L186) [entities/routes.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L271-L271)

#### Main Flow

1. Any authenticated user opens Entity documents tab and chooses "['Load more evidence', 'Review the canonical entity']". [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
2. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280)
3. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
4. The system checks a condition that the request must meet. [entities/routes.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L199-L200)
5. The system validates the request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Entity not found". [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280)
- If the condition is not met, the system shows "Entity not found". [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
- If the condition is not met, the system shows "Status batch exceeds100 versions". [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- If the condition is not met, the system shows "Source identity and generation must be supplied together". [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- If the condition is not met, the system shows "A valid source ID and positive generation are required". [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)

#### Business Rules

- BR-ENT-28: Rejected with "Entity not found" when the entity is None and the states are None [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)
- BR-ENT-30: Rejected with "Entity not found" when the page is missing (state: None) [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
- BR-ENT-32: Rejected with "Relationship not found" [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" when the multi-workspace feature flag check applies and the multi-workspace enabled value is not a bool [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-1564: Rejected with "An explicit &lt;label&gt; scope is required" when the caller's scope is not one of the allowed scope types [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1845: Rejected with "Status batch exceeds100 versions" when the number of version IDs exceeds 100 in the status state [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2256: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2480: Rejected with "Workspace owner required" when the operation is restricted to owners and the workspace scope's role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2907: Rejected with "A valid source ID and positive generation are required" when a source ID is provided and it is not a valid UUID, or the source generation is not an integer, or the source generation is zero or less [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2910: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and either is not an integer or is not greater than 0, for a request by an owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3135: Rejected with "A positive actor ID is required" when the acting user identifier is not an integer or is zero or negative [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-321: Limit must be at least 1 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-3235: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-3667: Document version id source generation must be unique [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97)
- BR-GEN-3670: Episode id must be unique [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
- BR-GEN-828: Rejected with "Source identity and generation must be supplied together" when exactly one of the source identifier and the source generation is missing [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-924: Rejected with "Admin workspace access is read-only" when admin read-only mode is on, the lock is held, and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)
- BR-GOA-07: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Open Questions

- +5 more in the rule catalogue [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)



### UC-ENT-15: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-15 [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Goal: not stated [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Actors: Any authenticated user [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Trigger: Any authenticated user chooses "Review the canonical entity" on Entity detail [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Confidence: inferred [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)

#### Preconditions

- Requires workspace read. [temporal/routes.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L111-L111)

#### Main Flow

1. Any authenticated user opens Entity detail and chooses "Review the canonical entity". [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Management](fn-tests--cap-3be06f84) [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)



## Screens

| Screen | Route |
|---|---|
| Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) | — |
| Entity review card  | — |
| Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41) | — |
| Entity gadget [gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145) | — |
| Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Workspace Knowledge Management](fn-rules--cap-3be06f84) [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-5 | Which business capability do the labels of cap-3be06f84 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-ENT-05 | `delete_entity` [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |
| UC-ENT-06 | `get_extraction_status` [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |
| UC-ENT-04 | `deleteEntityAlias` [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |
| UC-ENT-13 | `updateEntity` [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |
| UC-ENT-03 | `createEntity` [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |
| UC-ENT-02 | `assignEntityReview` [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |
| UC-ENT-10 | `resolveRelationshipReview` [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |
| UC-ENT-01 | `addEntityAlias` [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |
| UC-ENT-08 | `previewMergeEntity` [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |
| UC-ENT-09 | `previewSplitEntity` [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |
| UC-ENT-07 | `mergeEntity` [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |
| UC-ENT-11 | `splitEntity` [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |
| UC-ENT-12 | `suppressEntityEvidence` [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) |
| UC-ENT-16 | — [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |
| UC-ENT-17 | — [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |
| UC-ENT-14 | — [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) [knowledge/api.ts:466-466](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L466-L466) [knowledge/api.ts:450-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L450-L450) [knowledge/api.ts:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L532-L532) |
| UC-ENT-15 | — [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |
