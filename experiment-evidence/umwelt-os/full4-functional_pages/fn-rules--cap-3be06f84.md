# Business Rules: Knowledge Entity Management

## Rules

| Class | Rules |
|---|---|
| validation | 36 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ENT-01 | Entity aliases may contain at most 100 items [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) | validation | api |  |
| BR-ENT-02 | Entity description must be at most 20000 characters long [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48) | validation | api |  |
| BR-ENT-03 | Evidence membership IDs must be unique [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473) | validation | api |  |
| BR-ENT-04 | Evidence membership IDs must be unique [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491) | validation | api |  |
| BR-ENT-05 | Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) | validation | api |  |
| BR-ENT-06 | Entity suppression evidence ids may contain between 1 and 200 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) | validation | api |  |
| BR-ENT-07 | Entity split evidence ids may contain between 1 and 200 items [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) | validation | api |  |
| BR-ENT-08 | Entity suppression evidence ids may contain between 1 and 200 items [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) | validation | api |  |
| BR-ENT-09 | Entity merge expected into revision must be at least 1 [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) | validation | api |  |
| BR-ENT-10 | Entity review assignment expected owner generation must be at least 1 [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) | validation | api |  |
| BR-ENT-11 | Entity merge expected revision must be at least 1 [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452) | validation | api |  |
| BR-ENT-12 | Entity expected revision must be at least 1 [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84) | validation | api |  |
| BR-ENT-13 | Entity split expected revision must be at least 1 [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463) | validation | api |  |
| BR-ENT-14 | Entity suppression expected revision must be at least 1 [entities/schemas.py:482-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L482-L482) | validation | api |  |
| BR-ENT-15 | Entity review assignment expected source generation must be at least 1 [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405) | validation | api |  |
| BR-ENT-16 | Entity review assignment expected target revision must be at least 1 [entities/schemas.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L408-L408) | validation | api |  |
| BR-ENT-17 | Name must be between 1 and 300 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47) | validation | api |  |
| BR-ENT-18 | Name must be between 1 and 300 characters long [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47) | validation | api |  |
| BR-ENT-19 | Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454) | validation | api |  |
| BR-ENT-20 | Entity review assignment reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409) | validation | api |  |
| BR-ENT-21 | Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465) | validation | api |  |
| BR-ENT-22 | Entity suppression reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483) | validation | api |  |
| BR-ENT-23 | Entity merge reason must be between 1 and 300 characters long [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454) | validation | api |  |
| BR-ENT-24 | Entity review assignment reason must be between 1 and 300 characters long [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409) | validation | api |  |
| BR-ENT-25 | Entity split reason must be between 1 and 300 characters long [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465) | validation | api |  |
| BR-ENT-26 | Entity suppression reason must be between 1 and 300 characters long [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483) | validation | api |  |
| BR-ENT-27 | Entity review assignment snapshot digest must match the required format [entities/schemas.py:404-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L404-L404) | validation | api |  |
| BR-ENT-28 | Rejected with "Entity not found" when the entity is not found [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482) | validation | — |  |
| BR-ENT-29 | Rejected when the correction conflict reports the state "entity_missing" [entities/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L365-L366) [entities/routes.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L402-L403) | validation | — |  |
| BR-ENT-30 | Rejected with "Alias not found" when public.delete_alias returns a falsy result for the session, Entity, alias_id, reason, scope, and the multi workspace enabled setting [entities/routes.py:248-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L248-L256) | validation | — |  |
| BR-ENT-31 | Rejected with "name cannot be blank" when the name is blank after whitespace is collapsed [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59) [entities/schemas.py:97-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L97-L98) | validation | — |  |
| BR-ENT-32 | Rejected with "Entity not found" when no page is returned [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303) | validation | — |  |
| BR-ENT-33 | Rejected with "Entity not found" when the entity deletion does not succeed for the given entity [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503) | validation | — |  |
| BR-ENT-34 | Rejected with "Entity extraction status not found" when no entity extraction status is found for the requested document version [entities/routes.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L67-L68) | validation | — |  |
| BR-ENT-35 | Rejected with "Entity not found" when no entity is found for the requested entity ID [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233) [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128) | validation | — |  |
| BR-ENT-36 | Rejected with "Relationship not found" when the relationship is not found [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ENT-01 | `EntityCreate.aliases (max_length)` [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) |
| BR-ENT-02 | `EntityCreate.description (max_length)` [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48) |
| BR-ENT-03 | `EntitySplitRequest.evidence_ids (custom)` [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473) |
| BR-ENT-04 | `EntitySuppressionRequest.evidence_ids (custom)` [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491) |
| BR-ENT-05 | `EntitySplitRequest.evidence_ids (max_length)` [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) |
| BR-ENT-06 | `EntitySuppressionRequest.evidence_ids (max_length)` [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) |
| BR-ENT-07 | `EntitySplitRequest.evidence_ids (min_length)` [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) |
| BR-ENT-08 | `EntitySuppressionRequest.evidence_ids (min_length)` [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) |
| BR-ENT-09 | `EntityMergeRequest.expected_into_revision (min)` [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) |
| BR-ENT-10 | `EntityReviewAssignmentRequest.expected_owner_generation (min)` [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) |
| BR-ENT-11 | `EntityMergeRequest.expected_revision (min)` [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452) |
| BR-ENT-12 | `EntityPatch.expected_revision (min)` [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84) |
| BR-ENT-13 | `EntitySplitRequest.expected_revision (min)` [entities/schemas.py:463-463](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L463-L463) |
| BR-ENT-14 | `EntitySuppressionRequest.expected_revision (min)` [entities/schemas.py:482-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L482-L482) |
| BR-ENT-15 | `EntityReviewAssignmentRequest.expected_source_generation (min)` [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405) |
| BR-ENT-16 | `EntityReviewAssignmentRequest.expected_target_revision (min)` [entities/schemas.py:408-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L408-L408) |
| BR-ENT-17 | `EntityCreate.name (max_length)` [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47) |
| BR-ENT-18 | `EntityCreate.name (min_length)` [entities/schemas.py:47-47](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L47-L47) |
| BR-ENT-19 | `EntityMergeRequest.reason (max_length)` [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454) |
| BR-ENT-20 | `EntityReviewAssignmentRequest.reason (max_length)` [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409) |
| BR-ENT-21 | `EntitySplitRequest.reason (max_length)` [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465) |
| BR-ENT-22 | `EntitySuppressionRequest.reason (max_length)` [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483) |
| BR-ENT-23 | `EntityMergeRequest.reason (min_length)` [entities/schemas.py:454-454](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L454-L454) |
| BR-ENT-24 | `EntityReviewAssignmentRequest.reason (min_length)` [entities/schemas.py:409-409](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L409-L409) |
| BR-ENT-25 | `EntitySplitRequest.reason (min_length)` [entities/schemas.py:465-465](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L465-L465) |
| BR-ENT-26 | `EntitySuppressionRequest.reason (min_length)` [entities/schemas.py:483-483](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L483-L483) |
| BR-ENT-27 | `EntityReviewAssignmentRequest.snapshot_digest (pattern)` [entities/schemas.py:404-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L404-L404) |
| BR-ENT-28 | `guard:279`, `guard:481` [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482) |
| BR-ENT-29 | `guard:modules/knowledge/entities/routes.py:365`, `guard:modules/knowledge/entities/routes.py:402`, `guard:modules/knowledge/entities/routes.py:439`, `guard:modules/knowledge/entities/routes.py:507` [entities/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L365-L366) [entities/routes.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L402-L403) [entities/routes.py:439-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L439-L440) [entities/routes.py:507-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L507-L508) |
| BR-ENT-30 | `guard:modules/knowledge/entities/routes.py:248` [entities/routes.py:248-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L248-L256) |
| BR-ENT-31 | `EntityCreate.trim_name.blank`, `guard:modules/knowledge/entities/schemas.py:97` [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59) [entities/schemas.py:97-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L97-L98) |
| BR-ENT-32 | `guard:302` [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303) |
| BR-ENT-33 | `guard:496` [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503) |
| BR-ENT-34 | `guard:modules/knowledge/entities/routes.py:67` [entities/routes.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L67-L68) |
| BR-ENT-35 | `guard:modules/knowledge/entities/routes.py:232`, `guard:modules/knowledge/temporal/routes.py:127` [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233) [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128) |
| BR-ENT-36 | `list_evidence.rows_missing` [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145) |
