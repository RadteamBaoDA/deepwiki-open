# Entity Knowledge Graph Curation

## What It Is For

Users can create, edit, alias, merge, split, and delete entities, and manage how those entities relate to one another. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) New entities are added with a validated name, description, and aliases, so the workspace can find them. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) Descriptions are limited to 500 characters, and an entity can carry at most 100 aliases. [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48) [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) Users can also attach an alternative name to an existing entity so it can be found under that name. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) The system checks workspace freshness and the merge request during this preview. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) Users can record a typed relationship between two entities when the details pass validation. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) They can delete a relationship with a validated audit reason, which removes it from the graph and records why. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) Relationship review candidates can be resolved from exact endpoint evidence on the entity review card. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) Evidence can be suppressed on an entity only after its IDs, expected revision, and reason pass validation. [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) Each evidence selection is capped at 100 items, and evidence IDs must be unique and number between 1 and 100 per request. [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36) [timeline/schemas.py:274-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L274-L274) External clients can also remove a canonical entity once its identifier is validated and the entity is confirmed to exist. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) They can retrieve the entity extraction results for a specific document version. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-ENT-06 | Delete an entity | command | External client [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |
| UC-ENT-07 | Delete a relationship | command | External client [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| UC-ENT-08 | Retrieve entity extractions for a document version | command | External client [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |
| UC-ENT-14 | Suppress entity evidence memberships | command | External client [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |
| UC-ENT-04 | Record a relationship between two entities | command | External client [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| UC-ENT-05 | Delete entity alias | command | Any authenticated user [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |
| UC-ENT-15 | Update entity | command | Any authenticated user [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |
| UC-ENT-03 | Create entity | command | Any authenticated user [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |
| UC-ENT-02 | Assign entity review evidence | command | Any authenticated user [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |
| UC-ENT-12 | Resolve relationship review candidate | command | Any authenticated user [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |
| UC-ENT-01 | Add entity alias | command | Any authenticated user [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |
| UC-ENT-10 | Preview merge entity | command | Any authenticated user [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |
| UC-ENT-11 | Preview entity split | command | Any authenticated user [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |
| UC-ENT-09 | Merge entity | command | Any authenticated user [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |
| UC-ENT-13 | Split entity | command | Any authenticated user [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |
| UC-ENT-20 | Refresh entities | query | Any authenticated user [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |
| UC-ENT-21 | list entity review | query | Any authenticated user [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |
| UC-ENT-16 | Review the canonical entity | query | Any authenticated user [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) |
| UC-ENT-19 | Review the canonical entity | query | Any authenticated user [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |
| UC-ENT-18 | Load more evidence | query | Any authenticated user [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |
| UC-ENT-17 | Load more relationships | query | Any authenticated user [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |

### UC-ENT-06: Delete an entity

#### Summary

- Id: UC-ENT-06 [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Goal: An external client removes a canonical entity from the knowledge graph after its identifier is validated and the entity is confirmed to exist. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Actors: External client [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Trigger: DELETE /api/v1/entities/{Entity} [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
- Confidence: confirmed [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)

#### Preconditions

- Requires workspace write. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)

#### Main Flow

1. The external client sends a request to delete the entity identified by its entity id. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
2. The system checks that the entity id matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks whether the entity exists. [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)

#### Alternative and Exception Flows

- If the entity does not exist, the system rejects the request with the message "Entity not found". [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-ENT-43: Rejected with "Entity not found" [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)



### UC-ENT-07: Delete a relationship

#### Summary

- Id: UC-ENT-07 [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Goal: An external client deletes a relationship between entities, with a validated audit reason, so that the relationship is removed from the knowledge graph. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Actors: External client [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Trigger: DELETE /api/v1/relationships/{relationship_id} [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Confidence: confirmed [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)

#### Preconditions

- Requires workspace write. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)

#### Main Flow

1. An external client requests deletion of a relationship identified by its relationship ID. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
2. The system validates that the relationship ID has the required format and that the reason is required, not blank, and between 1 and 300 characters long. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100)
3. The system checks whether the relationship exists. [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)

#### Alternative and Exception Flows

- If the relationship is not found, the request fails with the message "Relationship not found". [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)
- If Reason is invalid, the system shows "Owner action reason must contain 1 to 300 characters; reason cannot be blank". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-ENT-22: Owner action reason must contain 1 to 300 characters [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- BR-ENT-28: Reason must be between 1 and 300 characters long [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257)
- BR-ENT-40: Rejected with "Relationship not found" [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-27: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)



### UC-ENT-08: Retrieve entity extractions for a document version

#### Summary

- Id: UC-ENT-08 [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Goal: An external client obtains the entity extraction results for a specified document version. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Actors: External client [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Trigger: GET /api/v1/entities/extractions/{document_version_id} [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
- Confidence: confirmed [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)

#### Main Flow

1. The external client requests the entity extraction results for a specified document version. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
2. The system checks that the document version identifier is in the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)



### UC-ENT-14: Suppress entity evidence memberships

#### Summary

- Id: UC-ENT-14 [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)
- Goal: An external client suppresses selected evidence memberships on an entity only after the request passes validation of its IDs, expected revision, and reason. [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)
- Actors: External client [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)
- Trigger: POST /api/v1/entities/{Entity}/suppressions [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)
- Confidence: confirmed [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)

#### Preconditions

- Requires workspace write. [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)

#### Main Flow

1. The external client sends a request to suppress selected evidence memberships on an entity. [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)
2. The system checks that the entity ID has the required format, that between 1 and 200 evidence IDs are provided, that the expected revision is no larger than 9007199254740991, and that a reason is provided, is not blank, and is at most 300 characters. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)
3. The system checks that the expected revision is at least 1, that the reason is between 1 and 300 characters, and that no evidence membership ID is repeated. [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)

#### Alternative and Exception Flows

- If the same evidence membership ID appears more than once, the system rejects the request with the message "Evidence membership IDs must be unique". [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)
- If Reason is invalid, the system shows "Owner action reason must contain 1 to 300 characters; reason cannot be blank". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)

#### Business Rules

- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-ENT-06: Evidence membership IDs must be unique [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)
- BR-ENT-08: Evidence ids may contain between 1 and 100 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)
- BR-ENT-10: Evidence ids may contain between 1 and 100 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)
- BR-ENT-16: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:482-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L482-L482)
- BR-ENT-22: Owner action reason must contain 1 to 300 characters [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- BR-ENT-26: Reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483)
- BR-ENT-28: Reason must be between 1 and 300 characters long [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257)
- BR-ENT-32: Reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483)
- BR-GEN-183: Expected revision must be between 1 and 9007199254740991 [tasks/routes.py:183-183](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/routes.py#L183-L183) [dashboard/routes.py:348-348](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L348-L348)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-27: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422)



### UC-ENT-04: Record a relationship between two entities

#### Summary

- Id: UC-ENT-04 [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Goal: An external client records a typed relationship between two entities in the knowledge graph, provided the submitted details pass validation. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Actors: External client [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Trigger: POST /api/v1/relationships [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Confidence: confirmed [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)

#### Preconditions

- Requires workspace write. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)

#### Main Flow

1. The external client submits a request to record a new relationship between entities. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
2. The system checks the submitted values against the required rules, including identifier format, confidence limits, evidence count, reason length, and type format and length. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32)
3. The system checks the request fields against the relationship rules, confirming that the type, reason, confidence, and evidence values are within their allowed limits. [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36)

#### Alternative and Exception Flows

- If the relationship type does not match the registered provider, the system rejects the request with the message "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- If Reason is invalid, the system shows "Owner action reason must contain 1 to 300 characters; reason cannot be blank". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- If the confidence value is not a finite number between 0 and 1, the system rejects the request with the message "score must be finite and between 0 and 1". [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)

#### Business Rules

- BR-CONN-05: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-DAS2-07: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-ENT-02: Confidence has a value limit [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32)
- BR-ENT-04: Select evidence membership may contain at most 100 items [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36) [timeline/schemas.py:274-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L274-L274)
- BR-ENT-22: Owner action reason must contain 1 to 300 characters [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- BR-ENT-27: Reason must be between 1 and 300 characters long [relationships/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L37-L37)
- BR-ENT-28: Reason must be between 1 and 300 characters long [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257)
- BR-ENT-33: Reason must be between 1 and 300 characters long [relationships/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L37-L37)
- BR-ENT-36: Type must be between 1 and 64 characters long [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)
- BR-ENT-37: Type must be between 1 and 64 characters long [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)
- BR-ENT-38: Type must match the required format [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)
- BR-GEN-262: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3655: Account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Email address must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-MEM-02: Score must be finite and between 0 and 1 [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-MEM-27: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)



### UC-ENT-05: Delete entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-05 [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Goal: The system checks that the request does not break this rule: response.ok. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Actors: Any authenticated user [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Trigger: Any authenticated user starts "Delete entity alias" on Entity detail [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
- Confidence: inferred [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)

#### Main Flow

1. Any authenticated user starts deleting an entity alias from the Entity detail screen. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response was successful. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)



### UC-ENT-15: Update entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-15 [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Goal: The system checks that the request does not break this rule: Entity not found. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Actors: Any authenticated user [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Trigger: Any authenticated user starts "Update entity" on Entity detail [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
- Confidence: inferred [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)

#### Main Flow

1. Any authenticated user starts the update entity action from the Entity detail screen. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the expected revision is at least 1. [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84)
5. The system checks whether the entity exists and reports "Entity not found" if it does not. [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the entity is not found, the system responds with "Entity not found". [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Business Rules

- BR-ENT-14: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84)
- BR-ENT-39: Rejected with "Entity not found" when the entity to update is None and the state is None [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)



### UC-ENT-03: Create entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-03 [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Goal: Let an authenticated user add a new entity to the workspace knowledge graph with a validated name, description, and aliases. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Actors: Any authenticated user [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Trigger: Any authenticated user chooses "Create entity" on Entity list [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
- Confidence: inferred [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)

#### Main Flow

1. Any authenticated user chooses Create entity on the Entity list screen. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system collapses extra whitespace in the name and rejects the request if the name cannot be blank. [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)
4. The system checks the request limits: aliases may contain at most 100 items, description must be at most 20000 characters long, and name must be between 1 and 300 characters long. [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)
5. The system creates the entity, and if an alias already exists it returns 409 with the message Entity alias already exists. [entities/routes.py:172-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L172-L178)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "name cannot be blank". [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)

#### Business Rules

- BR-ENT-01: Aliases may contain at most 100 items [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50)
- BR-ENT-03: Description must be at most 500 characters long [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)
- BR-ENT-20: Rule name must be between 1 and 160 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47)
- BR-ENT-21: Rule name must be between 1 and 160 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47)
- BR-ENT-41: Rejected with "name cannot be blank" when the value is missing or empty [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Screens

- Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)



### UC-ENT-02: Assign entity review evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-02 [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Goal: Assign reviewed evidence to a target entity only when the request matches the current workspace revisions. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Actors: Any authenticated user [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Trigger: Any authenticated user chooses "Assign and confirm evidence" on Entity review card [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
- Confidence: inferred [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)

#### Main Flow

1. Any authenticated user chooses Assign and confirm evidence on the Entity review card to assign the entity review. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system validates the request. [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)
4. If the assignment conflicts with the current state, the system rejects it with a conflict response (409). [entities/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L127-L128)
5. If the candidate or target cannot be found, the system returns a not-found response (404). [entities/routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L129-L130)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-12: Expected owner generation must be at least 1 [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406)
- BR-ENT-17: Expected source generation must be at least 1 [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)
- BR-ENT-18: Expected target revision must be at least 1 [entities/schemas.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L408-L408)
- BR-ENT-24: Reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409)
- BR-ENT-30: Reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409)
- BR-ENT-34: Snapshot digest must match the required format [entities/schemas.py:404-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L404-L404)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Screens

- Entity review card [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)



### UC-ENT-12: Resolve relationship review candidate

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-12 [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Goal: An authenticated user resolves a relationship review candidate from exact endpoint evidence on the entity review card. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Actors: Any authenticated user [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Trigger: Any authenticated user chooses "Resolve from exact endpoint evidence" on Entity review card [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
- Confidence: inferred [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Main Flow

1. Any authenticated user chooses Resolve from exact endpoint evidence on the entity review card to resolve a relationship review. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
2. The system sends the relationship resolution request for the review candidate to the server. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks whether the server reported success for the response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Postconditions

- The system sends the relationship resolution request for the review candidate to the server. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity review card [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)



### UC-ENT-01: Add entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-01 [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Goal: An authenticated user attaches an alternative name to an existing entity so the entity can be found under that name. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Actors: Any authenticated user [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Trigger: Any authenticated user starts "Add entity alias" on Entity detail [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
- Confidence: inferred [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)

#### Main Flow

1. Any authenticated user starts adding an alias to an entity from the Entity detail screen. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: add alias: except ValueError -&gt; 422. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)



### UC-ENT-10: Preview merge entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-10 [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Goal: A signed-in user previews merging one entity into another from the Entity detail screen, with the system checking workspace freshness, the server response, and the merge request before the correction proceeds. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Actors: Any authenticated user [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Trigger: Any authenticated user starts "Preview merge entity" on Entity detail [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
- Confidence: inferred [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)

#### Main Flow

1. Any authenticated user starts a preview of merging an entity from the Entity detail screen. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the merge request: the expected entity revision and the expected target revision must each be at least 1, and the reason must be between 1 and 300 characters. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-11: Expected into revision must be at least 1 [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453)
- BR-ENT-13: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)
- BR-ENT-23: Reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-ENT-29: Reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)



### UC-ENT-11: Preview entity split

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-11 [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Goal: Let a workspace user check how an entity would be split before committing the change. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Actors: Any authenticated user [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Trigger: Any authenticated user starts "Preview entity split" on Entity detail [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
- Confidence: inferred [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)

#### Main Flow

1. Any authenticated user starts a preview of splitting an entity from the entity detail screen. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
2. After reading the response body, the system checks whether the workspace has changed since the request began. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. After parsing the response, the system checks again whether the workspace has changed since the request began. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the split request, requiring between 1 and 200 unique evidence memberships, an expected revision of at least 1, and a reason of 1 to 300 characters. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-05: Evidence membership IDs must be unique [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)
- BR-ENT-07: Evidence ids may contain between 1 and 100 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-09: Evidence ids may contain between 1 and 100 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-15: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463)
- BR-ENT-25: Reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-ENT-31: Reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)



### UC-ENT-09: Merge entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-09 [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Goal: An authenticated user combines two entities into one so that the knowledge graph keeps a single, correct record. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Actors: Any authenticated user [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Trigger: Any authenticated user starts "Merge entity" on Entity detail [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
- Confidence: inferred [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)

#### Main Flow

1. An authenticated user starts the merge entity action from the entity detail screen. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the server reported success for the merge response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the merge request: the expected revision and the expected target revision must each be at least 1, and the reason must be between 1 and 300 characters long. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-11: Expected into revision must be at least 1 [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453)
- BR-ENT-13: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)
- BR-ENT-23: Reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-ENT-29: Reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)



### UC-ENT-13: Split entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-13 [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Goal: Let any authenticated user move selected evidence memberships from an entity into a new entity from the entity detail screen. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Actors: Any authenticated user [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Trigger: Any authenticated user starts "Split entity" on Entity detail [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
- Confidence: inferred [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)

#### Preconditions

- Requires workspace write. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)

#### Main Flow

1. Any authenticated user starts the split entity action on the Entity detail screen. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks whether the response reports success. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the split request: it requires between 1 and 200 evidence memberships, each membership ID must be unique, the expected revision must be at least 1, and the reason must be between 1 and 300 characters. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-ENT-05: Evidence membership IDs must be unique [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)
- BR-ENT-07: Evidence ids may contain between 1 and 100 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-09: Evidence ids may contain between 1 and 100 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)
- BR-ENT-15: Expected revision must be between 1 and 9007199254740991 [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463)
- BR-ENT-25: Reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-ENT-31: Reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)



### UC-ENT-20: Refresh entities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-20 [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Goal: not stated [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Actors: Any authenticated user [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Trigger: Any authenticated user chooses "Refresh entities" on Entity gadget [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
- Confidence: inferred [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)

#### Preconditions

- Requires workspace observer read. [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)

#### Main Flow

1. Any authenticated user opens Entity gadget and chooses "Refresh entities". [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity gadget [gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)



### UC-ENT-21: list entity review

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-21 [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Goal: not stated [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Actors: Any authenticated user [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Trigger: Any authenticated user starts "list entity review" on the screen [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
- Confidence: inferred [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)

#### Preconditions

- Requires workspace observer read. [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)

#### Main Flow

1. Any authenticated user starts "list entity review" on the screen. [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: list review candidates maps ValueError to 422. [entities/routes.py:103-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L103-L105)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)



### UC-ENT-16: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-16 [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Goal: not stated [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Actors: Any authenticated user [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Trigger: Any authenticated user chooses "Review the canonical entity" on Entity documents tab [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
- Confidence: inferred [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

> Note: +4 more in the rule catalogue [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Preconditions

- Requires workspace observer read, workspace read. [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Main Flow

1. Any authenticated user opens Entity documents tab and chooses "['Load more evidence', 'Review the canonical entity']". [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
2. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
3. The system checks that the request does not break this rule: get neighbors: if result is None -&gt; 404. [entities/routes.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L199-L200)
4. The system validates the request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
5. The system checks that the request does not break this rule: Relationship not found. [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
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
- If the condition is not met, the system shows "An explicit &lt;label&gt; scope is required". [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)

#### Business Rules

- BR-ENT-42: Rejected with "Entity not found" when the page value is None [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
- BR-ENT-44: Rejected with "Relationship not found" when the rows are None [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145)
- BR-GEN-1087: Rejected with "The configured multi-workspace feature flag must be a boolean" [workspaces/admission.py:98-99](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L98-L99)
- BR-GEN-118: Cursor must be between 1 and 512 characters long [news/topics.py:332-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L332-L332) [news/routes.py:103-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L103-L103)
- BR-GEN-1541: Rejected with "An explicit &lt;label&gt; scope is required" when the request scope is not one of the allowed scopes [workspaces/admission.py:49-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L49-L50)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-1834: Rejected with "Status batch exceeds100 versions" when more than 100 version identifiers are supplied for the status check [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)
- BR-GEN-2244: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid workspace identifier, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2245: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not valid, or the role is not one of owner or member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-2246: Rejected with "A valid workspace ID is required" [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) [workspaces/schemas.py:83-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L83-L84)
- BR-GEN-2500: Rejected with "Workspace owner required" when owner-only access is required and the workspace scope role is not owner [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-2930: Rejected with "A valid source ID and positive generation are required" when a source identifier is provided but it is not a valid UUID, or the source generation is not a positive integer [workspaces/schemas.py:91-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L91-L96)
- BR-GEN-2935: Rejected with "A valid workspace owner is required" when the workspace owner user ID is set and is either not an integer or is less than or equal to zero, with state None or owner, for roles owner or workspace owner [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128)
- BR-GEN-3163: Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3164: Rejected with "A positive actor ID is required" when the acting user ID is not an integer or is 0 or less [workspaces/schemas.py:85-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L85-L86)
- BR-GEN-3166: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is 0 or less [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3167: Rejected with "A positive actor ID is required" when the user ID is not an integer or is 0 or less [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3168: Rejected with "A valid workspace owner is required" when the workspace owner user ID is not an integer or is 0 or less while the state is owner [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3268: The condition of this rule could not be worded in business terms. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)
- BR-GEN-333: Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-GEN-334: Items shown must be between 1 and 100 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GEN-3667: Document version id source generation must be unique [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97)
- BR-GEN-3670: Episode id must be unique [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)
- BR-GEN-824: Rejected with "Source identity and generation must be supplied together" when only one of the source identifier and the source generation is provided [workspaces/schemas.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L89-L90)
- BR-GEN-918: Rejected with "Admin workspace access is read-only" when the workspace is locked with admin read-only access and the scope is an admin workspace read context [workspaces/admission.py:96-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L96-L97)

#### Screens

- Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Open Questions

- +4 more in the rule catalogue [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)



### UC-ENT-19: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-19 [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Goal: not stated [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Actors: Any authenticated user [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Trigger: Any authenticated user chooses "Review the canonical entity" on Entity detail [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
- Confidence: inferred [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)

#### Preconditions

- Requires workspace read. [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)

#### Main Flow

1. Any authenticated user opens Entity detail and chooses "Review the canonical entity". [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: response.ok. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Screens

- Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)



### UC-ENT-18: Load more evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-18 [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Goal: not stated [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Actors: Any authenticated user [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Trigger: Any authenticated user chooses "Load more evidence" on Map gadget [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Confidence: inferred [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Preconditions

- Requires workspace read. [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Main Flow

1. Any authenticated user opens Map gadget and chooses "Load more evidence". [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
2. The system checks that the request does not break this rule: is stale(). [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks that the request does not break this rule: is stale(). [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
5. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invalid observation time window". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)

#### Business Rules

- BR-ENT-19: Items shown must be between 1 and 100 [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65)
- BR-ENT-35: Allowed sources may contain between 1 and 32 items [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)
- BR-ENT-45: Rejected with "invalid observation time window" when the start time is on or after the end time, or the time window between start and end exceeds the maximum allowed duration [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
- BR-GEN-1557: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-GEN-2726: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-GEN-335: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-603: Allowed sources may contain between 1 and 32 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-GEN-604: Allowed sources may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Screens

- Map gadget [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)



### UC-ENT-17: Load more relationships

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-ENT-17 [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Goal: not stated [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Actors: Any authenticated user [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Trigger: Any authenticated user chooses "Load more relationships" on Entity graph [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Confidence: inferred [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)

#### Preconditions

- Requires workspace read. [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)

#### Main Flow

1. Any authenticated user opens Entity graph and chooses "Load more relationships". [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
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

- Entity graph [knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528)

#### Test Scenarios

- [Test Scenarios: Entity Knowledge Graph Curation](fn-tests--cap-3be06f84) [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)



## Screens

| Screen | Route |
|---|---|
| Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) | — |
| Entity graph [knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528) | — |
| Entity review card  | — |
| Map gadget  | — |
| Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41) | — |
| Entity gadget [gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145) | — |
| Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62) | — |
| Watchlist gadget screen [gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Entity Knowledge Graph Curation](fn-rules--cap-3be06f84) [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32).

## Traceability

| Use case | Code |
|---|---|
| UC-ENT-06 | `delete_entity` [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |
| UC-ENT-07 | `delete_relationship` [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| UC-ENT-08 | `get_extraction_status` [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |
| UC-ENT-14 | `suppress_candidates` [entities/routes.py:421-422](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L421-L422) |
| UC-ENT-04 | `create_relationship` [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| UC-ENT-05 | `deleteEntityAlias` [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |
| UC-ENT-15 | `updateEntity` [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |
| UC-ENT-03 | `createEntity` [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |
| UC-ENT-02 | `assignEntityReview` [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |
| UC-ENT-12 | `resolveRelationshipReview` [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |
| UC-ENT-01 | `addEntityAlias` [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |
| UC-ENT-10 | `previewMergeEntity` [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |
| UC-ENT-11 | `previewSplitEntity` [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |
| UC-ENT-09 | `mergeEntity` [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |
| UC-ENT-13 | `splitEntity` [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |
| UC-ENT-20 | — [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |
| UC-ENT-21 | — [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |
| UC-ENT-16 | — [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) [knowledge/api.ts:466-466](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L466-L466) [knowledge/api.ts:450-450](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L450-L450) [knowledge/api.ts:532-532](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L532-L532) |
| UC-ENT-19 | — [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |
| UC-ENT-18 | — [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |
| UC-ENT-17 | — [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |
