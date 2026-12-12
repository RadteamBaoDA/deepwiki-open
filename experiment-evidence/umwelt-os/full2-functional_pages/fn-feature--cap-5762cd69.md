# Manage workspace knowledge documents and relationships

## What It Is For

This feature gives workspace owners a private library where they can store, find, and organize documents and notes. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) Signed-in users can see the documents they are allowed to access and refresh that list when they need the latest view. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) Snapshots can only be viewed for a valid workspace and a positive revision, and only a valid workspace owner can create them. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) An external client can record a relationship between two entities once the details pass validation. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) A relationship can also be removed, and each removal carries a bounded audit reason so that the change can be traced later. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) Relationship reasons must be between 1 and 300 characters. [relationships/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L37-L37) Owner action reasons follow the same length rule. [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120) Relationship confidence has an upper limit. [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) Each relationship can hold up to 100 pieces of supporting evidence. [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36) [timeline/schemas.py:274-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L274-L274) Users can load additional evidence and relationships in batches rather than all at once. [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) Language values must follow the required format so that content is consistently labeled. [documents/routes.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L258-L258) [providers/media_movie_sources.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movie_sources.py#L129-L129)

## Who Uses It

- browser.owner_principal
- owner_admin_viewer_role

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-REL-02 | Delete relationship | command | External client [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| UC-REL-03 | List stored documents for authenticated users | command | Any authenticated user [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |
| UC-REL-04 | GET /api/v1/documents/provider-snapshots | command | External client [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |
| UC-REL-05 | POST /api/v1/documents/provider-snapshots | command | External client [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |
| UC-REL-01 | Create a relationship between two entities | command | External client [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| UC-REL-08 | Refresh document list | query | Any authenticated user [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |
| UC-REL-09 | list gadget document projections | query | Any authenticated user [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |
| UC-REL-07 | Load more evidence | query | Any authenticated user [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |
| UC-REL-06 | Load more relationships | query | Any authenticated user [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |

### UC-REL-02: Delete relationship

#### Summary

- Id: UC-REL-02 [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Goal: An external client removes an existing relationship from the knowledge store with a bounded audit reason. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Actors: External client [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Trigger: DELETE /api/v1/relationships/{relationship_id} [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
- Confidence: confirmed [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)

#### Preconditions

- Requires workspace write. [relationships/routes.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L98-L98)

#### Main Flow

1. The external client sends a delete request for a relationship identified by its relationship identifier. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
2. The system validates that the relationship identifier has the required format and that the reason is present and between 1 and 300 characters long. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100)
3. The system checks whether a relationship with that identifier exists. [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)

#### Alternative and Exception Flows

- If no relationship matches the identifier, the request fails with the message "Relationship not found". [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)
- If Reason is invalid, the system shows "reason cannot be blank; Owner action reason must contain 1 to 300 characters". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)

#### Business Rules

- BR-AUT-36: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REL-04: Owner action reason must contain 1 to 300 characters [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- BR-REL-06: Reason must be between 1 and 300 characters long [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257)
- BR-REL-16: Rejected with "Relationship not found" [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)



### UC-REL-03: List stored documents for authenticated users

#### Summary

- Id: UC-REL-03 [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Goal: Let any signed-in user retrieve the documents they are permitted to see in Umwelt-OS. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Actors: Any authenticated user [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Trigger: GET /api/v1/documents [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)
- Confidence: confirmed [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

#### Main Flow

1. An authenticated user requests the list of documents. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)


> Coverage: the analysed code path for this use case is incomplete.


### UC-REL-04: GET /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-04 [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Goal: The system checks that the request does not break this rule: A valid workspace and positive revisions are required. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Actors: External client [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Trigger: GET /api/v1/documents/provider-snapshots [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
- Confidence: inferred [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)

#### Preconditions

- Requires workspace observer read. [documents/routes.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L169-L169)

#### Main Flow

1. External client calls GET /api/v1/documents/provider-snapshots. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
2. The system checks that the identifiers in the request match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system checks that the workspace identifier is valid and that the membership and configuration revisions are positive. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)



### UC-REL-05: POST /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-05 [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Goal: The system checks that the request does not break this rule: A valid workspace owner is required. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Actors: External client [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Trigger: POST /api/v1/documents/provider-snapshots [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
- Confidence: inferred [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)

#### Preconditions

- Requires workspace read. [documents/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L148-L148)

#### Main Flow

1. External client calls POST /api/v1/documents/provider-snapshots. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
2. The system checks that each submitted identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the submitted version identifiers are unique. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
4. The system checks that the request contains no repeated version identifiers. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683) [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
5. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
6. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)

#### Alternative and Exception Flows

- If the condition is not met, the system shows "version_ids must be unique". [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REL-12: Version_ids must be unique [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
- BR-REL-13: Version ids may contain between 1 and 100 items [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
- BR-REL-14: Version ids may contain between 1 and 100 items [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
- BR-REL-15: Rejected with "version_ids must be unique" when the number of values differs from the number of distinct values, meaning duplicates are present [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)



### UC-REL-01: Create a relationship between two entities

#### Summary

- Id: UC-REL-01 [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Goal: An external client records a validated relationship between two entities in the knowledge base. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Actors: External client [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Trigger: POST /api/v1/relationships [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
- Confidence: confirmed [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)

#### Preconditions

- Requires workspace write. [relationships/routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L68-L68)

#### Main Flow

1. The external client submits a request to create a relationship between two entities. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
2. The system checks the entered data (Id must match the required format; Confidence has a value limit; Evidence may contain at most 100 items; Reason must be at most 300 characters long; Reason must be at least 1 characters long; Type must be at most 64 characters long; Type must be at least 1 characters long; Type must match the required format; Source type does not match the registered provider; reason cannot be blank; Reason is required; Extraction membership values are invalid; score must be finite and between 0 and 1; type filter cannot be blank; Owner action reason must contain 1 to 300 characters). [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32)
3. The system checks that the request is well formed. [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36)

#### Alternative and Exception Flows

- If confidence is invalid, the system shows "score must be finite and between 0 and 1". [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- If Reason is invalid, the system shows "reason cannot be blank; Owner action reason must contain 1 to 300 characters". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- If Data Source type is invalid, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)

#### Business Rules

- BR-AUT-03: Score must be finite and between 0 and 1 [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)
- BR-AUT-36: Reason cannot be blank [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)
- BR-DAS2-06: Source type does not match the registered provider [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473)
- BR-GEN-254: Id must match the required format [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
- BR-GEN-3653: Share document account state must pass its custom check [auth/models.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L30-L30)
- BR-GEN-3669: Share document email must be unique [auth/models.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L48-L48)
- BR-GEN-3673: Share document id must be at least 1 [auth/models.py:29-29](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/models.py#L29-L29)
- BR-OWN-11: Owner must be at most 39 characters long [dashboard/live_map_routes.py:320-320](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/live_map_routes.py#L320-L320)
- BR-REL-01: Relationship confidence has a value limit [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32)
- BR-REL-02: Relationship evidence may contain at most 100 items [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36) [timeline/schemas.py:274-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L274-L274)
- BR-REL-04: Owner action reason must contain 1 to 300 characters [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120)
- BR-REL-05: Relationship reason must be between 1 and 300 characters long [relationships/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L37-L37)
- BR-REL-06: Reason must be between 1 and 300 characters long [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [timeline/schemas.py:257-257](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L257-L257)
- BR-REL-07: Relationship reason must be between 1 and 300 characters long [relationships/schemas.py:37-37](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L37-L37)
- BR-REL-09: Relationship type must be between 1 and 64 characters long [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)
- BR-REL-10: Relationship type must be between 1 and 64 characters long [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)
- BR-REL-11: Relationship type must match the required format [relationships/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L30-L30)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)



### UC-REL-08: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-08 [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Goal: not stated [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Actors: Any authenticated user [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Trigger: Any authenticated user chooses "Refresh document list" on Knowledge document list [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
- Confidence: inferred [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)

#### Main Flow

1. Any authenticated user opens Knowledge document list and chooses "Refresh document list". [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
2. The system calls GET /api/v1/documents. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
3. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Knowledge document list [knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)



### UC-REL-09: list gadget document projections

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-09 [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Goal: not stated [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Actors: Any authenticated user [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Trigger: Any authenticated user starts "list gadget document projections" on Text panel [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
- Confidence: inferred [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)

#### Preconditions

- Requires workspace observer read. [documents/routes.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L253-L253)

#### Main Flow

1. Any authenticated user starts "list gadget document projections" on Text panel. [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)

#### Business Rules

- BR-GEN-2254: Rejected with "A valid workspace and positive revisions are required" when the workspace identifier is not a valid UUID or either the membership revision or the configuration revision is not a positive integer [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)
- BR-GEN-2255: Rejected with "A valid workspace and membership role are required" when the workspace identifier is not a valid UUID or the role is neither owner nor member, with the state recorded as owner [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)
- BR-GEN-3134: Rejected with "Instance operator identity is required" when the acting user identifier is not an integer or is not 1 (roles: instance operator, instance_operator) [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
- BR-GEN-3136: Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:87-88](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L87-L88) [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34)
- BR-GEN-3137: Rejected with "A positive actor ID is required" when the user identifier is not an integer or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30)
- BR-GEN-3138: Rejected with "A valid workspace owner is required" when the workspace owner user identifier is not an integer or is zero or negative (state: owner; roles: owner, workspace owner) [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-390: Min_rating must be a finite number between 0 and 100 [dashboard/schemas.py:147-147](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L147-L147) [dashboard/gadget-editor-model.ts:334-334](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadget-editor-model.ts#L334-L334)
- BR-GEN-593: Source ids may contain at most 100 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-OTH-08: Policy gateway identity must match the required format [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294) [model_gateway/schemas.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L68-L68)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REL-03: Language must match the required format [documents/routes.py:258-258](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L258-L258) [providers/media_movie_sources.py:129-129](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movie_sources.py#L129-L129)
- BR-REL-08: Observation query source ids may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Screens

- Text panel [gadgets/text-panel.tsx:30-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/text-panel.tsx#L30-L95)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)



### UC-REL-07: Load more evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-07 [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Goal: not stated [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Actors: Any authenticated user [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Trigger: Any authenticated user chooses "Load more evidence" on Map gadget [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
- Confidence: inferred [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Preconditions

- Requires workspace read. [observations/routes.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L35-L35)

#### Main Flow

1. Any authenticated user opens Map gadget and chooses "Load more evidence". [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
5. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)
- If the condition is not met, the system shows "invalid observation time window". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)

#### Business Rules

- BR-GEN-2886: Rejected with "invalid observation time window" when the start time is at or after the end time, or the span from start time to end time is longer than the maximum allowed window [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
- BR-GEN-322: Timeline export kind or limit is invalid [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)
- BR-GEN-325: Observation query limit has a value limit [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65)
- BR-GEN-593: Source ids may contain at most 100 items [tools/mcp_schemas.py:295-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tools/mcp_schemas.py#L295-L295) [news/schemas.py:14-14](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L14-L14)
- BR-GEN-594: Observation query source ids may contain between 1 and 32 items [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
- BR-REL-08: Observation query source ids may contain between 1 and 32 items [dashboard/schemas.py:809-809](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L809-L809) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Screens

- Map gadget [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)



### UC-REL-06: Load more relationships

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

- Id: UC-REL-06 [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Goal: not stated [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Actors: Any authenticated user [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Trigger: Any authenticated user chooses "Load more relationships" on Entity graph [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
- Confidence: inferred [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)

#### Preconditions

- Requires workspace read. [relationships/routes.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L34-L34)

#### Main Flow

1. Any authenticated user opens Entity graph and chooses "Load more relationships". [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
2. The system checks a condition that the request must meet. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

- If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142)

#### Business Rules

- BR-GEN-321: Limit must be at least 1 [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646) [notifications/routes.py:38-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/notifications/routes.py#L38-L38)
- BR-GOA-23: Search Request limit must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) [dashboard/routes.py:646-646](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L646-L646)
- BR-OWN-105: Rejected when the response is not successful [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
- BR-OWN-61: The condition of this rule could not be worded in business terms. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248) [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)

#### Screens

- Entity graph [knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528)

#### Test Scenarios

- [Test Scenarios: Manage workspace knowledge documents and relationships](fn-tests--cap-5762cd69) [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)



## Screens

| Screen | Route |
|---|---|
| Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) | — |
| Entity graph [knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528) | — |
| Map gadget  | — |
| Knowledge document list [knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55) | — |
| Text panel [gadgets/text-panel.tsx:30-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/text-panel.tsx#L30-L95) | — |
| Watchlist gadget screen [gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370) | — |

## Rules

The business rules of this feature are listed in [Business Rules: Manage workspace knowledge documents and relationships](fn-rules--cap-5762cd69) [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-13 | Which business capability do the labels of cap-5762cd69 describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-REL-02 | `delete_relationship` [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| UC-REL-03 | `list_documents` [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |
| UC-REL-04 | `list_provider_snapshots` [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |
| UC-REL-05 | `read_provider_snapshots` [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |
| UC-REL-01 | `create_relationship` [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| UC-REL-08 | — [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |
| UC-REL-09 | — [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |
| UC-REL-07 | — [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |
| UC-REL-06 | — [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |
